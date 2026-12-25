#!/usr/bin/env python3
"""Build and check a learning-notes page.

  python3 build.py build body.html out.html   check the body, then join it with the kit
  python3 build.py check body.html            check only
  python3 build.py split page.html body.html  get the body back from a built page

A problem stops the build. A note is advice and does not stop it.

The body starts with <title>, then the page markup, then a <script> that sets window.PAGE.
The kit is assets/style.css and assets/engine.js next to this script's folder.
"""
import json, pathlib, re, sys

KIT = pathlib.Path(__file__).resolve().parent.parent / "assets"
FONTS = ("https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700"
         "&family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@500;600;700&display=swap")

MAX_BOXES = 2  # callout boxes in one act


def _ids(body):
    return re.findall(r'\bid="([^"]+)"', body)


def _div_block(body, start):
    """Return the inner html of the <div> that opens at index start (div tags counted)."""
    open_end = body.index(">", start) + 1
    depth, i = 1, open_end
    for m in re.compile(r"<div\b|</div>").finditer(body, open_end):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return body[open_end:m.start()]
    return body[open_end:]


def _page_data(body):
    """Return window.PAGE as a dict. The block must be JSON-like (single quotes are allowed)."""
    m = re.search(r"window\.PAGE\s*=\s*(\{.*?\});?\s*</script>", body, re.S)
    if not m:
        return None
    src = re.sub(r"/\*.*?\*/", "", m.group(1), flags=re.S)
    src = re.sub(r"'((?:[^'\\]|\\.)*)'", lambda s: json.dumps(s.group(1).replace("\\'", "'")), src)
    src = re.sub(r"([{,]\s*)([A-Za-z_][\w-]*)\s*:", r'\1"\2":', src)
    src = re.sub(r",\s*([}\]])", r"\1", src)
    return json.loads(src)


def check(body):
    """Return a list of problems. An empty list means the page is ready to build."""
    out = []
    if "</title>" not in body:
        return ["no <title>: the body must start with <title>Name</title>"]
    all_ids = _ids(body)
    ids = set(all_ids)
    out += [f'id "{i}" is used more than once' for i in sorted(ids) if all_ids.count(i) > 1]
    if "\u2014" in body:
        out.append("em dash found: rewrite the sentence (ASD-STE100)")
    try:
        page = _page_data(body)
    except ValueError as e:
        return out + [f"window.PAGE is not valid: {e}"]
    if page is None:
        return out + ["no window.PAGE script"]
    for c in page.get("ch", []):
        if c[0] not in ids: out.append(f'map chip "{c[2]}" points to missing section "{c[0]}"')
        if c[1] not in ("ku", "uu"): out.append(f'map chip "{c[2]}" has kind "{c[1]}", expected ku or uu')
    for u in page.get("uk", []):
        if u[0] not in ids: out.append(f'unknown-known chip "{u[1]}" points to missing section "{u[0]}"')
    for sec in re.findall(r'class="got" data-sec="([^"]+)"', body):
        if sec not in ids: out.append(f'"I get it" button points to missing section "{sec}"')
    players = page.get("players", {})
    for m in re.finditer(r'<button id="([^"]+)" data-play="([^"]+)"([^>]*)>', body):
        btn, svg_id, rest = m.groups()
        a = re.search(r'data-attr="([^"]+)"', rest)
        attr = a.group(1) if a else "data-w"
        svg = re.search(rf'<svg[^>]*\bid="{re.escape(svg_id)}".*?</svg>', body, re.S)
        if not svg:
            out.append(f'player "{btn}" plays missing svg "{svg_id}"')
            continue
        steps = {int(n) for n in re.findall(rf'{attr}="(\d+)"', svg.group(0))}
        caps = players.get(btn)
        if caps is None:
            out.append(f'player "{btn}" has no captions in PAGE.players')
        elif steps and len(caps) != max(steps) + 1:
            out.append(f'player "{btn}" has {len(caps)} captions but its svg has {max(steps) + 1} steps')
        if f'id="{btn}-msg"' not in body:
            out.append(f'player "{btn}" has no caption span "{btn}-msg"')
    for m in re.finditer(r'<div class="quiz[^"]*" data-q="([^"]+)"', body):
        inner = _div_block(body, m.start())
        if inner.count("data-ok") != 1 or 'class="reveal"' not in inner:
            out.append(f'quiz "{m.group(1)}" needs exactly one data-ok option and a .reveal')
    for m in re.finditer(r'<div class="terms">', body):
        n = len(re.findall(r"<div><b>", _div_block(body, m.start())))
        if n > 3:
            out.append(f"a terms block has {n} terms: use at most 3, and start a second block")
    for m in re.finditer(r'<div class="ladder" data-sec="([^"]+)"', body):
        if m.group(1) not in ids: out.append(f'ladder points to missing section "{m.group(1)}"')
    for m in re.finditer(r'<div class="try"', body):
        inner = _div_block(body, m.start())
        if "<details" not in inner or "<summary" not in inner:
            out.append("a try block has no folded reasoning: add <details><summary>Show the reasoning</summary>")
    markers = re.findall(r'<marker id="([^"]+)"', body)
    out += [f'marker id "{k}" is used more than once' for k in sorted(set(markers)) if markers.count(k) > 1]
    return out


def notes(body):
    """Return advice that does not stop the build. Pages from before 0.3.0 can have these."""
    out = []
    ids = set(_ids(body))
    if "brief" not in ids: out.append('no 30-second answer (details.brief with id "brief")')
    if "pic" not in ids: out.append('no first picture (section with id "pic")')
    for act, inner in re.findall(r'<article class="scene" id="(a\d+)"[^>]*>(.*?)</article>', body, re.S):
        if '<div class="try"' not in inner:
            out.append(f'act "{act}" has no "Try it yourself first" problem')
        boxes = len(re.findall(r'<div class="(?:bridge|stop|twist|terms|ladder)"', inner))
        for m in re.finditer(r'<div class="twist"', inner):  # a ladder in a twist is part of the twist
            boxes -= _div_block(inner, m.start()).count('<div class="ladder"')
        if boxes > MAX_BOXES:
            out.append(f'act "{act}" has {boxes} boxes: keep {MAX_BOXES}, and write the rest as sentences')
    return out


def build(body):
    title_end = body.index("</title>") + len("</title>")
    head = ('<meta charset="utf-8">\n' + body[:title_end] + "\n"
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            f'<link rel="stylesheet" href="{FONTS}">\n'
            "<style>" + (KIT / "style.css").read_text(encoding="utf-8") + "</style>\n")
    return head + body[title_end:] + "\n<script>" + (KIT / "engine.js").read_text(encoding="utf-8") + "</script>\n"


def split(page):
    """Undo build(): return the body. Raise ValueError if the page was not built by this script."""
    start, style_end, script = page.find("<title>"), page.find("</style>\n"), page.rfind("\n<script>")
    if min(start, style_end, script) < 0 or not start < style_end < script:
        raise ValueError("not a page built by build.py")
    title = page[start:page.index("</title>", start) + len("</title>")]
    return title + page[style_end + len("</style>\n"):script]


def main(argv):
    if len(argv) < 2 or argv[0] not in ("build", "check", "split") or (argv[0] in ("build", "split") and len(argv) != 3):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    if argv[0] == "split":
        try:
            body = split(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
        except ValueError as e:
            print("problem:", e, file=sys.stderr)
            return 1
        pathlib.Path(argv[2]).write_text(body, encoding="utf-8")
        print(f"wrote {argv[2]} ({len(body)} bytes)")
        return 0
    body = pathlib.Path(argv[1]).read_text(encoding="utf-8")
    problems = check(body)
    for p in problems:
        print("problem:", p, file=sys.stderr)
    if problems:
        return 1
    for n in notes(body):
        print("note:", n, file=sys.stderr)
    if argv[0] == "check":
        print("ok: no problems")
        return 0
    out = build(body)
    pathlib.Path(argv[2]).write_text(out, encoding="utf-8")
    print(f"built {argv[2]} ({len(out)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
