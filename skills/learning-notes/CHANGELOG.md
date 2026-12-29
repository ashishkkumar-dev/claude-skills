# Changelog: learning-notes

## 0.4.1

- `SKILL.md` is 20% smaller (19.1 KB to 15.2 KB). No page rule is removed.
- "Kit" keeps only what `assets/skeleton.html` does not show. The markup table and the list of build checks are gone: the skeleton shows the markup, and `build.py` prints its own problems.
- Workflow steps point to their section and do not repeat it. Three lookup tables are now lists, and the "Columns:" lines are gone from `SKILL.md`. Pages still need them.
- The "Output" section is now part of "Change rules".
- No change to `build.py`, the engine, the style or the skeleton.

## 0.4.0

- Goes back to 0.2.0 and keeps only one part of 0.3.0: the folded 30-second answer at the top.
- Removed: the first picture, the "Try it yourself first" problems, the "Not covered here" line, the box limit, and the move of the knowledge map.
- "New terms" blocks have no box limit again. When a block needs more than 3 terms, add another block.
- `build.py` prints one note, for a missing 30-second answer.
- Reason: pages built with 0.3.0 had no "New terms" blocks, and a first-time reader could not follow them.

## 0.3.0

- 30-second answer: the whole topic in the first person, folded at the top with a "Spoiler" label, so the mystery still works.
- First picture: one playable picture of the real case, directly after the cold open and before the technical detail.
- "Try it yourself first": each act ends with an open problem and folded, spoken reasoning. A quiz in an act is now optional.
- Lighter start: a shorter compass with a "Not covered here" line. The knowledge map moves below the first picture.
- Box limit: at most 2 callout boxes in each act. The other content becomes prose; nothing is dropped.
- `build.py` reports a try block without folded reasoning as a problem. It prints notes for a missing 30-second answer, first picture or try problem, and for too many boxes. Notes do not stop a build, so older pages still build.
- A print opens the folded blocks.
- Reason: a comparison with the reliability lesson on engineering-atlas.in, which was easier to read and to revise from.

## 0.2.0

- New method audit (1.4a): a term that names a process (signature, key exchange, hash, HMAC, HKDF, chain check, lookup) shows inputs → steps → output with toy numbers at its first real use, plus 1 line on why it works. No black boxes in a flow: each box shows its inputs, steps and output, or links to the part that does.
- The 3-terms-per-block rule is a ceiling, not a method: each term also says where the flow uses it, and a denser section is split.
- Analogy map before every flow: a simple story with the same step numbers, each step mapped to its tech term ("In tech terms") and to what an outsider sees.
- Diagrams, flows and tables that Ashish gives keep all their content: restyle, never shorten.
- Workflow step 8 and the publish checks include the method audit.
- Reason: the auth series hid how certificates are signed, and the TLS flow named HKDF and HMAC steps without showing them.

## 0.1.1

- Description: says the output is an HTML artifact, not a Claude Doc, and drops the words "a learning doc", which also matched the built-in Docs skill. Sends videos to video-notes-creator, research papers to paper-explainer, and repositories to open-source-repo-explorer.
- Each `body.html` is saved in a durable place: next to its page in the notes repo (`learning/<topic>/<page>.body.html`), or in the working folder. Never only in the scratchpad.
- `build.py split` gets the body back from a built page. Tested on the 4 protocol pages: the round trip gives the same body, byte for byte.

## 0.1.0

First version. It replaces the flow-notes-html skill, which is removed: a flow topic is now a journey page.

- Part 1, content: a compass (goal, done when, depth levels L0 to L4) with the change test; the cast and one real case first; the 6 core depth questions and the domain questions, limited by the level; a coverage map against 2 or 3 canonical sources; a word audit with reading guides and "Not the same thing" boxes; a 10-question expert test shown as "Director's notes"; parked rabbit holes with a "come back when" trigger.
- Part 2, delivery: the 4 quadrants as stage devices; a cold-open mystery held to the finale, with a "Jump to the answer" link; a reframe and Know it, Feel it, Do it in the finale; 3 beat sets (journey, history, casting); playable diagrams; the "Still unclear" ladder; about 15 minutes for each page.
- Series and umbrella rules: "Previously" recaps, plot twists that set up the next page, a series question answered on the last page, and the whole journey at the end. An umbrella topic gets a map page, then one page for each relation.
- Kit: `assets/style.css`, `assets/engine.js` (players, ladders, quizzes, knowledge map with saved progress) and `assets/skeleton.html`. `scripts/build.py check` finds broken links between the body and `window.PAGE`; `build` checks, then joins the body with the kit.
- Tested on 9 pages before release: DNS (2 versions), authorization, Postgres to Siphon (2 pages) and communication protocols (4 pages).
