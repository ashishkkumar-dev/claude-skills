import json, os, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import notes_repo as nr

HTML = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Postgres MVCC</title>
</head>
<body><h1>MVCC</h1></body>
</html>
"""


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def make_repo(tmp_path):
    repo = tmp_path / "notes"
    nr.init_repo(str(repo))
    git(repo, "config", "user.email", "t@example.com")
    git(repo, "config", "user.name", "t")
    return repo


def add_doc(repo, rel, text, commit=True):
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    if commit:
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "chore(test): add doc")
    return p


def test_html_tags_go_inside_head_and_round_trip():
    tags = {"type": "study", "status": "active", "area": "learning/postgres", "review": "2027-03-01"}
    out = nr.write_tags(HTML, "a.html", tags)
    head = out.split("</head>")[0]
    assert '<meta name="doc-type" content="study">' in head
    assert nr.read_tags(out, "a.html") == tags


def test_retag_html_replaces_old_tags_without_duplicates():
    once = nr.write_tags(HTML, "a.html", {"type": "scratch", "area": "x"})
    twice = nr.write_tags(once, "a.html", {"type": "study", "area": "learning/dns"})
    assert twice.count('name="doc-type"') == 1
    assert nr.read_tags(twice, "a.html")["type"] == "study"
    assert "<title>Postgres MVCC</title>" in twice


def test_html_without_head_gets_one():
    out = nr.write_tags("<html><body>x</body></html>", "a.html", {"type": "study"})
    assert "<head>" in out and nr.read_tags(out, "a.html") == {"type": "study"}


def test_markdown_front_matter_keeps_other_keys():
    md = "---\ntitle: DNS\n---\n# DNS\n"
    out = nr.write_tags(md, "a.md", {"type": "study", "area": "learning/dns"})
    assert out.startswith("---\ntitle: DNS\n")
    assert nr.read_tags(out, "a.md") == {"type": "study", "area": "learning/dns"}
    assert out.endswith("# DNS\n")


def test_markdown_without_front_matter_gets_one():
    out = nr.write_tags("# Plan\n", "a.md", {"type": "analysis"})
    assert out.startswith("---\ndoc-type: analysis\n---\n")


def test_tag_file_sets_review_from_type(tmp_path):
    repo = make_repo(tmp_path)
    add_doc(repo, "learning/postgres/mvcc.html", HTML, commit=False)
    tags = nr.tag_file(str(repo), "learning/postgres/mvcc.html", "study", "learning/postgres", today="2026-11-30")
    assert tags["review"] == "2027-02-28"  # 90 days
    assert tags["created"] == "2026-11-30"
    again = nr.tag_file(str(repo), "learning/postgres/mvcc.html", "study", "learning/postgres", today="2026-12-05")
    assert again["created"] == "2026-11-30"  # created is kept


def test_tag_file_rejects_path_outside_repo(tmp_path):
    repo = make_repo(tmp_path)
    try:
        nr.tag_file(str(repo), "../x.html", "study", "a")
        assert False
    except ValueError:
        pass


def test_catalog_lists_docs_and_skips_readme(tmp_path):
    repo = make_repo(tmp_path)
    add_doc(repo, "learning/dns/dns.html", HTML.replace("Postgres MVCC", "DNS | basics"), commit=False)
    rows = nr.build_catalog(str(repo))
    assert [r["path"] for r in rows] == ["learning/dns/dns.html"]
    md = (repo / "catalog.md").read_text()
    assert "DNS \\| basics" in md and "untagged" in md


def test_candidates_are_untagged_or_past_review_and_not_archived(tmp_path):
    repo = make_repo(tmp_path)
    add_doc(repo, "learning/a.html", HTML, commit=False)
    add_doc(repo, "learning/b.html", HTML, commit=False)
    add_doc(repo, "learning/c.html", HTML, commit=False)
    add_doc(repo, "_archive/learning/d.html", HTML, commit=False)
    nr.tag_file(str(repo), "learning/b.html", "study", "learning", review="2026-11-01")
    nr.tag_file(str(repo), "learning/c.html", "study", "learning", review="2027-06-01")
    got = {c["path"]: c["reason"] for c in nr.candidates(str(repo), today="2026-11-30")}
    assert got == {"learning/a.html": "untagged", "learning/b.html": "review date passed"}


def test_apply_moves_archives_and_deletes_only_chosen_docs(tmp_path):
    repo = make_repo(tmp_path)
    for n in ("keep", "arch", "del", "none"):
        add_doc(repo, "learning/%s.html" % n, HTML, commit=False)
        nr.tag_file(str(repo), "learning/%s.html" % n, "study", "learning", review="2026-11-01")
    git(repo, "add", "-A"); git(repo, "commit", "-qm", "study(learning): add")
    choices = tmp_path / "c.json"
    choices.write_text(json.dumps([
        {"path": "learning/keep.html", "choice": "keep"},
        {"path": "learning/arch.html", "choice": "archive"},
        {"path": "learning/del.html", "choice": "delete"},
        {"path": "learning/none.html", "choice": None},
    ]))
    done = nr.apply_choices(str(repo), nr.load_choices(str(choices)), today="2026-11-30")
    assert done["keep"] == ["learning/keep.html"]
    assert (repo / "_archive/learning/arch.html").exists() and not (repo / "learning/arch.html").exists()
    assert not (repo / "learning/del.html").exists()
    assert (repo / "learning/none.html").exists()
    kept = nr.read_tags((repo / "learning/keep.html").read_text(), "x.html")
    assert kept["review"] == "2027-02-28"
    archived = nr.read_tags((repo / "_archive/learning/arch.html").read_text(), "x.html")
    assert archived["status"] == "archived"


def test_load_choices_rejects_unknown_choice(tmp_path):
    p = tmp_path / "c.json"
    p.write_text(json.dumps({"learning/a.html": "burn"}))
    try:
        nr.load_choices(str(p))
        assert False
    except ValueError:
        pass


def test_init_makes_tree_without_a_script_copy(tmp_path):
    repo = make_repo(tmp_path)
    for d in ("flaneur", "job-search", "learning", "ideas", "_archive", ".git"):
        assert (repo / d).is_dir()
    assert not (repo / "tools").exists()  # the script runs from the skill, never from a copy
    assert (repo / "catalog.md").exists() and (repo / "README.md").exists()
    nr.init_repo(str(repo))  # second run is safe


def test_commit_message_format():
    assert nr.check_commit_msg("study(learning/postgres): add vacuum section")
    assert nr.check_commit_msg("archive(learning/dns): move 2 docs after review")
    assert not nr.check_commit_msg("update stuff")
    assert not nr.check_commit_msg("Study(postgres): add")
    assert not nr.check_commit_msg("study(postgres):add")


def test_doc_id_is_stable_and_safe():
    assert nr.doc_id("learning/Postgres/MVCC notes.html") == "learning__postgres__mvcc-notes-html"


def test_new_version_copied_over_a_doc_keeps_its_created_date(tmp_path):
    repo = make_repo(tmp_path)
    add_doc(repo, "learning/dns/dns.html", HTML, commit=False)
    nr.tag_file(str(repo), "learning/dns/dns.html", "study", "learning/dns", today="2026-09-01")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "study(learning/dns): add dns")
    add_doc(repo, "learning/dns/dns.html", HTML.replace("MVCC</h1>", "MVCC v2</h1>"), commit=False)  # no tags
    tags = nr.tag_file(str(repo), "learning/dns/dns.html", "study", "learning/dns", today="2026-11-30")
    assert tags["created"] == "2026-09-01"
    assert tags["updated"] == "2026-11-30" and tags["review"] == "2027-02-28"


def test_learning_notes_page_sources_are_not_docs(tmp_path):
    repo = make_repo(tmp_path)
    add_doc(repo, "learning/dns/dns.html", HTML, commit=False)
    add_doc(repo, "learning/dns/dns.body.html", "<title>DNS</title>\n<div></div>\n", commit=False)
    assert [r["path"] for r in nr.scan(str(repo))] == ["learning/dns/dns.html"]
    assert [c["path"] for c in nr.candidates(str(repo))] == ["learning/dns/dns.html"]


def test_tags_never_go_into_a_header_element():
    page = '<meta charset="utf-8">\n<title>T</title>\n<div class="wrap">\n<header class="panel">\n<h1>T</h1>\n</header>\n</div>\n'
    out = nr.write_tags(page, "p.html", {"type": "study"})
    assert out.index('name="doc-type"') < out.index("<title>")
    assert nr.read_tags(out, "p.html") == {"type": "study"}


def test_archive_and_delete_take_the_page_source_along(tmp_path):
    repo = make_repo(tmp_path)
    add_doc(repo, "learning/dns/a.html", HTML)
    add_doc(repo, "learning/dns/a.body.html", "<title>A</title>\n")
    add_doc(repo, "learning/dns/b.html", HTML)
    add_doc(repo, "learning/dns/b.body.html", "<title>B</title>\n")
    nr.apply_choices(str(repo), [{"path": "learning/dns/a.html", "choice": "archive"},
                                 {"path": "learning/dns/b.html", "choice": "delete"}], today="2026-12-01")
    assert (repo / "_archive/learning/dns/a.html").exists() and (repo / "_archive/learning/dns/a.body.html").exists()
    assert not (repo / "learning/dns/a.body.html").exists()
    assert not (repo / "learning/dns/b.html").exists() and not (repo / "learning/dns/b.body.html").exists()
