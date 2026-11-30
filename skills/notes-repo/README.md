# notes-repo

Keeps study notes and analysis docs in one git repo. Claude gives each doc a type (study, analysis or scratch), files it in its area folder, commits it with a fixed message format and pushes it. A night job lists docs that are past their review date on a review page. Nothing is archived or deleted until you choose it on that page.

## The problem

Many study and analysis docs pile up across parallel projects. There is no version control, so copies such as `v2_final.html` appear, old docs stay in the way, and nobody knows which doc is current.

## How it works

```
"push it to git" ──► pick type and area ──► write hidden doc-* tags
                 ──► update catalog.md ──► commit <type>(<area>): <change> ──► push

night job ──► candidates (past review date, or untagged) ──► review page rows
you stamp keep / archive / delete ──► "process the review page"
          ──► git mv to _archive/, git rm, or new review date ──► commit and push
```

- The type is stored in hidden tags: `<meta name="doc-type" ...>` in HTML, `doc-type:` front matter in Markdown.
- `scripts/notes_repo.py` does the tag, catalog, candidates and apply steps. `init` copies the script into the notes repo as `tools/notes_repo.py`, so any session with the repo can run it.

## Measured results

| Measure | Result |
|---|---|
| Unit tests | 14 pass (tags, catalog, candidates, apply, commit format) |

Not measured yet: time saved for each doc, and how many docs the review removes.

## Install

```
claude plugin marketplace add ashishkkumar-dev/claude-skills
claude plugin install notes-repo@atease
```

Or copy this folder to `~/.claude/skills/`.

## Use

```
push it to git
run the archive review
process the review page
```

## Tests

```
python -m pytest skills/notes-repo/tests
```

## Limits

- The settings in `SKILL.md` (repo path, GitHub repo, review page) are for one person. Change them for your own setup.
- Push needs git credentials on the machine that runs git. If there are none, you run `git push` yourself.
- The review page is a Claude page with a database. It is not in git.
- Tags are found with a simple pattern. A `<meta name="doc-...">` tag that is split over several lines is not read.
