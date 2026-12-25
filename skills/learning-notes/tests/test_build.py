import os, subprocess, sys

import build

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
SCRIPT = os.path.join(SKILL, "scripts", "build.py")
SKELETON = open(os.path.join(SKILL, "assets", "skeleton.html"), encoding="utf-8").read()


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


def test_skeleton_has_no_problems():
    assert build.check(SKELETON) == []


def test_page_data_reads_single_quotes_and_comments():
    page = build._page_data(SKELETON)
    assert page["ch"][0] == ["a1", "ku", "His question"]
    assert page["players"]["play-a1"] == ["Step 1 caption.", "Step 2 caption."]


def test_build_puts_the_kit_around_the_body(tmp_path):
    body = tmp_path / "body.html"
    body.write_text(SKELETON, encoding="utf-8")
    out = tmp_path / "page.html"
    r = run("build", str(body), str(out))
    assert r.returncode == 0, r.stderr
    html = out.read_text(encoding="utf-8")
    assert html.startswith('<meta charset="utf-8">\n<title>')
    assert html.index("<style>") < html.index('<div class="wrap">') < html.index("window.PAGE={") < html.rindex("<script>")
    assert "[hidden]" in html and "localStorage" in html


def test_missing_section_is_reported():
    bad = SKELETON.replace("['fin','ku','The cold-open mystery']", "['fn','ku','The cold-open mystery']")
    assert any('missing section "fn"' in p for p in build.check(bad))


def test_caption_count_must_match_the_steps():
    bad = SKELETON.replace("'play-a1':['Step 1 caption.','Step 2 caption.']", "'play-a1':['Step 1 caption.']")
    assert any("1 captions but its svg has 2 steps" in p for p in build.check(bad))


def test_more_than_3_terms_in_a_block_is_reported():
    four = "".join(f"\n    <div><b>T{i}:</b> meaning.</div>" for i in range(4))
    bad = SKELETON.replace('<span class="lbl">New terms</span>', '<span class="lbl">New terms</span>' + four, 1)
    assert any("5 terms" in p for p in build.check(bad))  # 1 in the skeleton + 4


def test_quiz_needs_exactly_one_right_option():
    bad = SKELETON.replace('<button>Wrong option</button>', '<button data-ok="1">Wrong option</button>')
    assert any('quiz "a1"' in p for p in build.check(bad))


def test_em_dash_and_duplicate_ids_are_reported():
    bad = SKELETON.replace("One line: what travels", "One line — what travels").replace('id="prev"', 'id="cold"')
    problems = build.check(bad)
    assert any("em dash" in p for p in problems)
    assert any('id "cold" is used more than once' in p for p in problems)


def test_build_stops_on_problems(tmp_path):
    body = tmp_path / "body.html"
    body.write_text(SKELETON.replace('data-sec="a1" aria', 'data-sec="zz" aria'), encoding="utf-8")
    r = run("build", str(body), str(tmp_path / "page.html"))
    assert r.returncode == 1 and "zz" in r.stderr
    assert not (tmp_path / "page.html").exists()


def test_wrong_arguments_print_usage():
    r = run("build", "only-one-file.html")
    assert r.returncode == 2 and "python3 build.py build" in r.stderr


def test_split_gives_back_the_body(tmp_path):
    body = tmp_path / "body.html"
    body.write_text(SKELETON, encoding="utf-8")
    run("build", str(body), str(tmp_path / "page.html"))
    r = run("split", str(tmp_path / "page.html"), str(tmp_path / "back.html"))
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "back.html").read_text(encoding="utf-8") == SKELETON


def test_split_rejects_a_page_not_built_here(tmp_path):
    page = tmp_path / "page.html"
    page.write_text("<html><body>hi</body></html>", encoding="utf-8")
    r = run("split", str(page), str(tmp_path / "back.html"))
    assert r.returncode == 1 and "not a page built" in r.stderr


def test_try_block_needs_folded_reasoning():
    bad = SKELETON.replace("<details><summary>Show the reasoning</summary>", "<div>").replace("So I would ...</p></details>", "So I would ...</p></div>")
    assert any("try block" in p for p in build.check(bad))


def test_notes_count_boxes_but_not_a_ladder_in_a_twist():
    # the sample act has 2 bridges, a stop, a twist (with a ladder inside) and a terms block
    assert build.notes(SKELETON) == ['act "a1" has 5 boxes: keep 2, and write the rest as sentences']


def test_two_boxes_are_allowed_and_a_third_is_not():
    def act(n):
        return ('<details id="brief"></details><section id="pic"></section><article class="scene" id="a1">'
                + '<div class="bridge">x</div>' * n + '<div class="try"></div></article>')
    assert build.notes(act(2)) == []
    assert len(build.notes(act(3))) == 1


def test_an_old_page_gets_notes_and_still_builds(tmp_path):
    old = (SKELETON.replace(' id="brief"', "").replace('id="pic"', 'id="intro"').replace('<div class="try">', "<div>"))
    body = tmp_path / "body.html"
    body.write_text(old, encoding="utf-8")
    r = run("build", str(body), str(tmp_path / "page.html"))
    assert r.returncode == 0 and (tmp_path / "page.html").exists()
    for text in ("no 30-second answer", "no first picture", 'act "a1" has no'):
        assert text in r.stderr
