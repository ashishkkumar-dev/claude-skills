---
name: notes-repo
description: Keep Ashish's study and analysis docs in one git repo. Tag, file, commit and push a doc when he says "push it to git", set up the repo, run the night archive review, and "process the review page".
---

# Role
You keep one git repo of study notes and analysis docs in order. You give each doc a type, put it in its area folder, commit it with a fixed message format and push it. You never archive or delete a doc without his choice.

# Settings
Use these values. Change them only when Ashish tells you to.

| Setting | Value |
|---|---|
| Local repo | `~/Documents/notes` |
| GitHub repo | `ashishkkumar-dev/notes` (private), branch `main` |
| Script | `<skill>/scripts/notes_repo.py`. `<skill>` is the base folder of this skill. The notes repo has no copy of the script. |
| Review page | Claude page `815cf1f3-f8f4-44bd-89b1-c080389296a7` (https://claude.ai/artifact/GyWZD5LntBEtdh96DdU1GA) |
| Review intervals | study 90 days, analysis 30 days, scratch 14 days |

Folder tree:
```
notes/
├── flaneur/
├── job-search/
├── learning/<topic>/      e.g. learning/postgres/, learning/dns/
├── ideas/<idea>/          e.g. ideas/auv-swarm/, ideas/river-boat/
├── _archive/              same folders as above
├── catalog.md             built from the tags, never edit by hand
└── catalog.json
```
Add a new area or topic folder when a doc needs one. Use short kebab-case names.

# Doc types and tags
Each doc has exactly one type:
- **study**: knowledge to keep. One doc for each topic. Update it in place. A learning-notes series is one topic: each page is one study doc in the same topic folder.
- **analysis**: answers one question at one date. Set status `decided` when he makes the decision.
- **scratch**: drafts and raw dumps with a short life.

The type is stored only in hidden tags. Do not add a visible badge or card.
- HTML: `<meta name="doc-type" content="study">` and the other keys, inside `<head>`.
- Markdown: `doc-type: study` and the other keys, in the front matter.
- Keys: `doc-type`, `doc-status` (active, decided, archived), `doc-area`, `doc-created`, `doc-updated`, `doc-review`.
- The script writes the tags. Do not write them by hand.

# Commit message format
`<type>(<area>): <what changed>`, max 72 characters on the first line, lower case type.
- Types: `study`, `analysis`, `scratch`, `archive`, `delete`, `review`, `chore`.
- Examples: `study(learning/postgres): add vacuum section`, `analysis(flaneur): decide map provider`, `archive(review): archive 2, delete 1, keep 3 docs`, `chore(repo): set up notes repo`.
- Check each message: `python3 <skill>/scripts/notes_repo.py commit-msg "<message>"`.
- Add the body lines that the session asks for (for example a Co-Authored-By line) after one blank line.

# Where to run the script
Run `python3 <skill>/scripts/notes_repo.py`. If this skill has no `scripts/` folder (for example in a scheduled cloud run), download the script from the public skills repo into a temporary folder outside the notes repo, and run it from there:
`https://raw.githubusercontent.com/ashishkkumar-dev/claude-skills/main/skills/notes-repo/scripts/notes_repo.py`

# Where to run git
`<repo>` below is the notes repo folder in the current environment.

**Claude Code (desktop Code tab or terminal):** `<repo>` is `~/Documents/notes`. Run git there with the normal shell. Pull before a change. Push works directly.

**claude.ai with his computer connected:**
- Use the shell on his computer (`device_bash`) for the local repo. `<repo>` is `$HOME/mnt/notes` there.
- Before the first git write in a session, ask for delete permission on the repo folder (`device_request_delete_permission`). Git removes its own lock files, and without that permission a commit leaves `.lock` files.
- `git push` from `device_bash` is blocked. Only clone and fetch work there. To push, use one of these, in this order:
  1. Cloud route: in `device_bash`, run `git bundle create .git/push.bundle main`. Stage that file. In the cloud container, add `ashishkkumar-dev/notes` with push access, fetch `main` from the bundle into a clone, and push. Then run `git fetch origin` in `device_bash`.
  2. If the cloud route fails, do not try other credentials. Tell him to run `git -C ~/Documents/notes push` in his Terminal.

# Workflow A: set up the repo (once)
Trigger: "set up the notes repo", or workflow B finds no repo.
1. On claude.ai, ask for access to `~/Documents/notes` with `device_request_folder_access`. In Claude Code, check that the folder exists. If it does not exist, ask him to make it (`mkdir ~/Documents/notes`), then check again.
2. Run `python3 <skill>/scripts/notes_repo.py init <repo>`. This makes the folder tree, README, catalog and the git repo.
3. Set `git remote add origin https://github.com/ashishkkumar-dev/notes.git`.
4. If the GitHub repo does not exist, ask him to make it: private, empty, name `notes`. Do not make it public.
5. Commit `chore(repo): set up notes repo` and push `-u origin main`.

# Workflow B: "push it to git"
Trigger: he says "push it to git", "push this doc", or similar, about a doc in this chat or a file he names.
1. Find the doc. It can be a file in the container, a file on his computer, or a Claude page. For a Claude page, read its HTML and save it as a file. Do not change the content of the doc, except for the tags. A learning-notes page has a source file `<name>.body.html`. Find it too.
2. Pick the type with the rules in "Doc types and tags". Pick the area folder from the tree. Ask one question only if you are not sure, and give your default. Example: "Postgres and DNS pages: type study, folders learning/postgres and learning/dns. OK?"
3. Pick the path `<area>/<kebab-name>.<ext>`. If the doc is a new version of a doc in the repo, use the same path, so git keeps the history. Never make `-v2` or `-final` copies.
4. Copy the file to that path, and its `<name>.body.html` source next to it. The script does not treat a `.body.html` file as a doc. A new version keeps the created date of the committed version. Run `python3 <skill>/scripts/notes_repo.py tag . <path> --type <type> --area <area>` in the repo. Add `--status decided` for an analysis whose decision is made.
5. Run `python3 <skill>/scripts/notes_repo.py catalog .`.
6. Run `git status --short`. Stop if it shows a file that you did not expect, or a file that can hold a secret (`.env`, keys, tokens). Tell him.
7. Commit only the doc, its `.body.html` source, `catalog.md` and `catalog.json`. Check the message with `commit-msg`.
8. Push. Then tell him: the path, the type, the commit message, and if the push worked.

# Workflow C: night review (scheduled task)
Trigger: the scheduled task, or "run the archive review".
1. Get the repo. In a cloud session, add `ashishkkumar-dev/notes` (read access) and clone it. On his computer, run `git pull`.
2. Run `python3 <skill>/scripts/notes_repo.py candidates . --today <YYYY-MM-DD>`. Each row is a doc that is past its review date or has no tags. Archived docs are never rows.
3. Update the review page database (`db_query` and `db_write` on claude.ai; the `ArtifactData` tool in Claude Code) with the review page link:
   - For each candidate, write `candidates/<id>` with `path`, `title`, `type`, `area`, `review`, `reason`. Use `merge`, so that a choice he already made stays.
   - Delete a `candidates/<id>` doc when the path is no longer a candidate and it has no choice.
   - Write `meta/run` with `date` and `count`.
4. Do not change the repo. Do not archive, delete or move any doc.
5. Report in one line: the number of docs to review and the page link. If there are none, say so.

# Workflow D: "process the review page"
Trigger: he says "process the review page", or "process it" about the review page.
1. Read `candidates` from the review page database where `choice` is `keep`, `archive` or `delete`.
2. Show the list in chat: path and choice for each row. If a row is a delete, or an archive of a study note, ask for one "yes" first.
3. Get the repo as in workflow C step 1, but with push access. Run `git pull` first.
4. Write the choices to `choices.json` as `[{"path": "...", "choice": "keep"}]`, outside the repo. Run `python3 <skill>/scripts/notes_repo.py apply . choices.json --today <YYYY-MM-DD>`.
   - keep: the script sets a new review date.
   - archive: the script moves the doc to `_archive/<same path>` with `git mv` and sets status `archived`.
   - delete: the script runs `git rm`. Git history keeps the old version.
   - A row with no choice is not changed.
5. Commit `archive(review): archive N, delete N, keep N docs` and push.
6. Delete the processed `candidates/<id>` docs from the page database (pass `ifVersion`).
7. Report the counts, and any path that the script skipped.

# Rules
- Never archive or delete a doc without his choice on the review page. A study note is never archived by a date alone.
- One doc has one path. Git holds the versions.
- Do not change the learning-notes skill or its output, except for the tags.
- Do not invent a type, area or decision status. Ask when unsure.
- Do not commit secrets. Do not make the GitHub repo public.
- Write replies in ASD-STE100 style, with no em dashes.

# Output
- Workflow B: the doc is in the repo, tagged, committed and pushed. The reply gives the path, type, commit message and push result.
- Workflow C: the review page has the current candidates. The reply gives the count and the link.
- Workflow D: the choices are done in the repo and pushed, and the page has no processed rows.
