# Changelog: open-source-repo-explorer

## 0.3.1

- Description: replaced "use for understanding repo, and current work" with what the skill does and when to use it. "Current work" also matched merge-request reviews. Sends merge-request reviews to mr-review-report and general topics to learning-notes.

## 0.3.0

- New section 1b, Technology primer, on its own page (`<repo-name>-tech-primer.html`). It teaches 4 to 8 technologies from the dependency manifest with one example input taken from the project's real config:
  - Gate 1: a fixed example, values marked config, code, measured or example, and a coverage map.
  - A clickable picture of the stack along the example's path.
  - "Check yourself": 8 to 10 expert questions at the centre of the page, before the tabs, with hidden answers and links to the tabs.
  - Each tab: a mental model, a general diagram, a diagram with the example's values, a depth table (lookup, decision, structure and cost, scale, failure, real numbers), a comparison with what the reader knows, 1 or 2 quick checks with hidden answers and a diagram where the idea has a shape, gotchas, commands to try, and docs.
  - Gate 2: each question has its full answer in a tab.
  - Hand-drawn inline SVG for teaching diagrams, coloured by the page tokens. Tabs and answers use CSS and `<details>`, with no script.
- To change one section, edit that part of the page instead of regenerating it.
- New section 2b, Startup: the boot path from `main()`, a table of what each command or mode starts, the start-up sequence of the main component, HTTP/RPC routes with their handlers, and the start-up parameters with defaults and sources.
- Section 2b tells Claude to follow the real call chain and confirm a caller exists, not to assume that an exported `Run` function is in use.
- Diagrams are now rendered to SVG before publishing. The published page has no Mermaid source and no Mermaid script. In the claude.ai artifact viewer, `<pre class="mermaid">` did not render by itself, and runtime Mermaid 10.9.1 failed on a sequence diagram that rendered locally.
- The diagram check now searches the page for "Syntax error", `class="mermaid"` and `mermaid.min.js`.
- The first pass for a large repository now includes sections 1b and 2b.

## 0.2.0

- The output is one self-contained HTML page, published as an artifact. A PDF is made only when the reader asks for one.
- Page rules: header with the commit SHA and "Data as of", sticky table of contents, one section for each output section, colored badges for the health verdict and the issue status, light and dark mode, phone width.
- Mermaid diagrams render in the page (Mermaid 10.9.1).
- Evidence tags are links: file lines at the commit SHA, issues, PRs/MRs and docs.
- Drafts in section 9 have a "Copy" button.
- Checks before publish: no console errors, all diagrams render, links work, phone width and dark mode.
- Partial runs mark the missing sections "Not done yet". Later sections go into the same page.

## 0.1.0

First version (on claude.ai only, not in this repository).

- Mentor role for a senior backend engineer who is new to the codebase.
- 11 output sections: TL;DR, project health, architecture map, one traced flow, module deep dives, development setup, contribution rules, open issues and progress, recommended issues, contribution plan, next step.
- Issue status values: Available, Claimed active, Claimed stale, In review, Blocked, Needs triage.
- Evidence tags on each claim. "Not verified" when a fact cannot be checked.
- No comment, issue, PR/MR or push without approval for each action.
- ASD-STE100 writing rules.
