# Changelog: notes-repo

## 0.1.1

- Fix: a new version copied over a committed doc kept no tags, so `doc-created` became today and the history of the doc was lost. `tag` now takes the created date from the committed version.
- `*.body.html` files (learning-notes page sources) are not docs: the catalog and the night review skip them. Workflow B copies and commits the source with its page.
- A learning-notes series is one topic: each page is one study doc in the same topic folder.

## 0.1.0

First version. Workflows: set up the repo, push a doc, night archive review, process the review page. Script with init, tag, catalog, candidates, apply and commit-msg, and 14 unit tests.
