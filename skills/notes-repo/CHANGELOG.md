# Changelog: notes-repo

## 0.1.2

- The script runs from the skill folder. `init` no longer copies it into the notes repo as `tools/notes_repo.py`, so a fix in the skill takes effect at once. A scheduled cloud run without the skill downloads the script from the public skills repo.
- Fix: tags went inside the page's `<header>` element, because the search for `<head>` also matched `<header>`. Every learning-notes page has a `<header>`.
- Fix: archive and delete now move or remove a page's `.body.html` source together with the page. Before, the source stayed behind.
- "Where to run git" now covers Claude Code (`~/Documents/notes`, push works directly) as well as claude.ai with the computer connected. Workflows C and D name the `ArtifactData` tool for the review page in Claude Code.
- Tested end to end on a clone of the notes repo and the real review page: push a learning-notes page, push a new version (the created date is kept), list it as due, stamp "archive" in the page database, apply, and clean up the row.

## 0.1.1

- Fix: a new version copied over a committed doc kept no tags, so `doc-created` became today and the history of the doc was lost. `tag` now takes the created date from the committed version.
- `*.body.html` files (learning-notes page sources) are not docs: the catalog and the night review skip them. Workflow B copies and commits the source with its page.
- A learning-notes series is one topic: each page is one study doc in the same topic folder.

## 0.1.0

First version. Workflows: set up the repo, push a doc, night archive review, process the review page. Script with init, tag, catalog, candidates, apply and commit-msg, and 14 unit tests.
