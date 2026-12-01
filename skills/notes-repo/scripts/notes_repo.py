#!/usr/bin/env python3
"""Keep a git repo of study and analysis docs in order.

Subcommands:
  init <repo>                         make the folder tree, README, catalog and git repo
  tag <repo> <file> --type T --area A [--status S] [--review DATE]
                                      write the hidden doc-* tags into one doc
  catalog <repo>                      rebuild catalog.md and catalog.json from the tags
  candidates <repo> [--today DATE]    print docs to review (past review date, or untagged)
  apply <repo> <choices.json> [--today DATE]
                                      do the keep / archive / delete choices with git
  commit-msg "<message>"              check a commit message against the format

Nothing is archived or deleted unless a choice in choices.json says so.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys

TYPES = ("study", "analysis", "scratch")
STATUSES = ("active", "decided", "archived")
CHOICES = ("keep", "archive", "delete")
REVIEW_DAYS = {"study": 90, "analysis": 30, "scratch": 14}
DOC_EXT = (".html", ".htm", ".md")
SKIP_FILES = {"README.md", "catalog.md", "CHANGELOG.md"}
SOURCE_SUFFIX = ".body.html"   # page sources of the learning-notes skill: kept, but not docs
ARCHIVE = "_archive"
TAG_KEYS = ("type", "status", "area", "created", "updated", "review")
DEFAULT_TREE = ["flaneur", "job-search", "learning", "ideas", ARCHIVE]
COMMIT_TYPES = ("study", "analysis", "scratch", "archive", "delete", "review", "chore")
COMMIT_RE = re.compile(r"^(%s)\(([a-z0-9][a-z0-9/_-]*)\): \S.{0,70}$" % "|".join(COMMIT_TYPES))


# ---------- tags ----------

_META_RE = re.compile(r'[ \t]*<meta\s+name="doc-([a-z]+)"\s+content="([^"]*)"\s*/?>[ \t]*\n?', re.I)
_FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)


def is_html(path):
    return path.lower().endswith((".html", ".htm"))


def read_tags(text, path):
    if is_html(path):
        return {k.lower(): v for k, v in _META_RE.findall(text)}
    m = _FM_RE.match(text)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^doc-([a-z]+):\s*(.*)$", line)
        if mm:
            out[mm.group(1)] = mm.group(2).strip().strip('"')
    return out


def _esc(v):
    return str(v).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def write_tags(text, path, tags):
    ordered = [(k, tags[k]) for k in TAG_KEYS if tags.get(k)]
    if is_html(path):
        text = _META_RE.sub("", text)
        block = "".join('<meta name="doc-%s" content="%s">\n' % (k, _esc(v)) for k, v in ordered)
        m = re.search(r"<head(?:\s[^>]*)?>[ \t]*\n?", text, re.I)  # not <header>
        if m:
            return text[: m.end()] + ("" if text[m.end() - 1] == "\n" else "\n") + block + text[m.end():]
        m = re.search(r"<html[^>]*>[ \t]*\n?", text, re.I)
        if m:
            return text[: m.end()] + "\n<head>\n" + block + "</head>\n" + text[m.end():]
        m = re.match(r"<!doctype[^>]*>[ \t]*\n?", text, re.I)
        at = m.end() if m else 0
        return text[:at] + ("\n" if at and text[at - 1] != "\n" else "") + block + text[at:]
    lines = ["doc-%s: %s" % (k, v) for k, v in ordered]
    m = _FM_RE.match(text)
    if m:
        kept = [l for l in m.group(1).splitlines() if not re.match(r"^doc-[a-z]+:", l)]
        body = "\n".join(kept + lines)
        return "---\n" + body + "\n---\n" + text[m.end():]
    return "---\n" + "\n".join(lines) + "\n---\n" + text


def title_of(text, path):
    if is_html(path):
        m = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
        if m and m.group(1).strip():
            return re.sub(r"\s+", " ", m.group(1)).strip()
    else:
        body = _FM_RE.sub("", text, count=1)
        m = re.search(r"^#\s+(.+)$", body, re.M)
        if m:
            return m.group(1).strip()
    return os.path.splitext(os.path.basename(path))[0]


def add_days(day, n):
    return (dt.date.fromisoformat(day) + dt.timedelta(days=n)).isoformat()


def today_str(today=None):
    return today or dt.date.today().isoformat()


def _check_date(v):
    dt.date.fromisoformat(v)
    return v


def tag_file(repo, rel, type_, area, status="active", review=None, today=None):
    if type_ not in TYPES:
        raise ValueError("type must be one of %s" % ", ".join(TYPES))
    if status not in STATUSES:
        raise ValueError("status must be one of %s" % ", ".join(STATUSES))
    day = today_str(today)
    full = _inside(repo, rel)
    text = open(full, encoding="utf-8").read()
    tags = read_tags(text, full)
    if "created" not in tags:
        old = _committed_tags(repo, rel, full)
        if old.get("created"):
            tags["created"] = old["created"]
    tags.update(type=type_, status=status, area=area.strip("/"), updated=day)
    tags.setdefault("created", day)
    tags["review"] = _check_date(review) if review else add_days(day, REVIEW_DAYS[type_])
    open(full, "w", encoding="utf-8").write(write_tags(text, full, tags))
    return tags


def _committed_tags(repo, rel, full):
    """Tags of the last committed version of rel. A new version copied over a doc keeps its created date."""
    r = subprocess.run(["git", "-C", repo, "show", "HEAD:" + rel.replace(os.sep, "/")],
                       capture_output=True, text=True)
    return read_tags(r.stdout, full) if r.returncode == 0 else {}


# ---------- catalog ----------

def _inside(repo, rel):
    root = os.path.realpath(repo)
    full = os.path.realpath(os.path.join(root, rel))
    if full != root and not full.startswith(root + os.sep):
        raise ValueError("path is outside the repo: %s" % rel)
    return full


def doc_id(rel):
    return re.sub(r"[^a-z0-9_-]+", "-", rel.lower().replace("/", "__")).strip("-")


def scan(repo):
    rows = []
    for dirpath, dirnames, filenames in os.walk(repo):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for f in sorted(filenames):
            if (not f.lower().endswith(DOC_EXT) or f in SKIP_FILES or f == "review.html"
                    or f.lower().endswith(SOURCE_SUFFIX)):
                continue
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, repo).replace(os.sep, "/")
            text = open(full, encoding="utf-8", errors="replace").read()
            tags = read_tags(text, full)
            rows.append({
                "id": doc_id(rel), "path": rel, "title": title_of(text, full),
                "archived": rel.startswith(ARCHIVE + "/"),
                **{k: tags.get(k, "") for k in TAG_KEYS},
            })
    return rows


def build_catalog(repo):
    rows = scan(repo)
    rows.sort(key=lambda r: (r["archived"], r["area"] or "~", r["path"]))
    md = ["# Catalog", "", "Built by the notes-repo skill from the doc-* tags. Do not edit by hand.", "",
          "| Doc | Type | Status | Area | Review | Updated |", "|---|---|---|---|---|---|"]
    for r in rows:
        title = r["title"].replace("|", "\\|")
        md.append("| [%s](%s) | %s | %s | %s | %s | %s |" % (
            title, r["path"].replace(" ", "%20"), r["type"] or "untagged", r["status"] or "-",
            r["area"] or "-", r["review"] or "-", r["updated"] or "-"))
    open(os.path.join(repo, "catalog.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    open(os.path.join(repo, "catalog.json"), "w", encoding="utf-8").write(json.dumps(rows, indent=1) + "\n")
    return rows


def candidates(repo, today=None):
    day = today_str(today)
    out = []
    for r in scan(repo):
        if r["archived"]:
            continue
        if not r["type"]:
            reason = "untagged"
        elif r["review"] and r["review"] <= day:
            reason = "review date passed"
        else:
            continue
        out.append({k: r[k] for k in ("id", "path", "title", "type", "area", "review", "updated")} | {"reason": reason})
    return out


# ---------- apply choices ----------

def _git(repo, *args):
    subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True)


def _tracked(repo, rel):
    r = subprocess.run(["git", "-C", repo, "ls-files", "--error-unmatch", rel], capture_output=True, text=True)
    return r.returncode == 0


def load_choices(path):
    data = json.load(open(path, encoding="utf-8"))
    if isinstance(data, dict):
        data = [{"path": k, "choice": v} for k, v in data.items()]
    out = []
    for item in data:
        choice = item.get("choice")
        if choice in (None, ""):
            continue
        if choice not in CHOICES:
            raise ValueError("bad choice %r for %s" % (choice, item.get("path")))
        out.append({"path": item["path"], "choice": choice})
    return out


def _sources(repo, rel):
    """The page source next to a doc (learning-notes keeps <name>.body.html), if it exists."""
    base, ext = os.path.splitext(rel)
    src = base + SOURCE_SUFFIX
    return [src] if is_html(rel) and os.path.isfile(_inside(repo, src)) else []


def _move(repo, rel, dest_rel):
    dest = _inside(repo, dest_rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if _tracked(repo, rel):
        _git(repo, "mv", rel, dest_rel)
    else:
        os.rename(_inside(repo, rel), dest)


def apply_choices(repo, choices, today=None):
    day = today_str(today)
    done = {"keep": [], "archive": [], "delete": [], "skipped": []}
    for c in choices:
        rel, choice = c["path"], c["choice"]
        full = _inside(repo, rel)
        if rel.startswith(ARCHIVE + "/") or not os.path.isfile(full):
            done["skipped"].append(rel)
            continue
        text = open(full, encoding="utf-8").read()
        tags = read_tags(text, full)
        if choice == "keep":
            t = tags.get("type") or "study"
            tags.update(type=t, review=add_days(day, REVIEW_DAYS.get(t, 90)), updated=day)
            tags.setdefault("status", "active")
            tags.setdefault("created", day)
            open(full, "w", encoding="utf-8").write(write_tags(text, full, tags))
            done["keep"].append(rel)
        elif choice == "archive":
            tags.update(status="archived", updated=day)
            open(full, "w", encoding="utf-8").write(write_tags(text, full, tags))
            for r in [rel] + _sources(repo, rel):
                _move(repo, r, ARCHIVE + "/" + r)
            done["archive"].append(rel)
        else:
            for r in [rel] + _sources(repo, rel):
                if _tracked(repo, r):
                    _git(repo, "rm", "-q", r)
                else:
                    os.remove(_inside(repo, r))
            done["delete"].append(rel)
    build_catalog(repo)
    return done


# ---------- init ----------

README = """# notes

Study notes and analysis docs, kept in order by the notes-repo skill.

- One folder for each area. `_archive/` mirrors the same folders.
- Each doc has hidden `doc-*` tags: type (study, analysis, scratch), status, area, review date.
- `catalog.md` lists every doc. The skill builds it from the tags.
- Nothing is archived or deleted without an approved choice on the review page.
"""


def init_repo(repo, folders=None):
    os.makedirs(repo, exist_ok=True)
    for d in folders or DEFAULT_TREE:
        os.makedirs(os.path.join(repo, d), exist_ok=True)
        keep = os.path.join(repo, d, ".gitkeep")
        if not os.listdir(os.path.join(repo, d)):
            open(keep, "w").close()
    for name, body in (("README.md", README), (".gitignore", ".DS_Store\n*.swp\n")):
        p = os.path.join(repo, name)
        if not os.path.exists(p):
            open(p, "w", encoding="utf-8").write(body)
    build_catalog(repo)
    if not os.path.isdir(os.path.join(repo, ".git")):
        subprocess.run(["git", "-C", repo, "init", "-q", "-b", "main"], check=True)
    return repo


def check_commit_msg(msg):
    first = msg.strip().splitlines()[0] if msg.strip() else ""
    return bool(COMMIT_RE.match(first))


# ---------- cli ----------

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init"); s.add_argument("repo")
    s = sub.add_parser("tag"); s.add_argument("repo"); s.add_argument("file")
    s.add_argument("--type", required=True, choices=TYPES); s.add_argument("--area", required=True)
    s.add_argument("--status", default="active", choices=STATUSES); s.add_argument("--review"); s.add_argument("--today")
    s = sub.add_parser("catalog"); s.add_argument("repo")
    s = sub.add_parser("candidates"); s.add_argument("repo"); s.add_argument("--today")
    s = sub.add_parser("apply"); s.add_argument("repo"); s.add_argument("choices"); s.add_argument("--today")
    s = sub.add_parser("commit-msg"); s.add_argument("message")
    a = p.parse_args(argv)
    if a.cmd == "init":
        print(init_repo(a.repo))
    elif a.cmd == "tag":
        print(json.dumps(tag_file(a.repo, a.file, a.type, a.area, a.status, a.review, a.today)))
    elif a.cmd == "catalog":
        print("%d docs in catalog" % len(build_catalog(a.repo)))
    elif a.cmd == "candidates":
        print(json.dumps(candidates(a.repo, a.today), indent=1))
    elif a.cmd == "apply":
        print(json.dumps(apply_choices(a.repo, load_choices(a.choices), a.today), indent=1))
    elif a.cmd == "commit-msg":
        ok = check_commit_msg(a.message)
        print("ok" if ok else "bad: use <type>(<area>): <change>, type one of " + ", ".join(COMMIT_TYPES))
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
