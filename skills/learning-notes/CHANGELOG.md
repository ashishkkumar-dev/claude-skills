# Changelog: learning-notes

## 0.1.0

First version. It replaces the flow-notes-html skill, which is removed: a flow topic is now a journey page.

- Part 1, content: a compass (goal, done when, depth levels L0 to L4) with the change test; the cast and one real case first; the 6 core depth questions and the domain questions, limited by the level; a coverage map against 2 or 3 canonical sources; a word audit with reading guides and "Not the same thing" boxes; a 10-question expert test shown as "Director's notes"; parked rabbit holes with a "come back when" trigger.
- Part 2, delivery: the 4 quadrants as stage devices; a cold-open mystery held to the finale, with a "Jump to the answer" link; a reframe and Know it, Feel it, Do it in the finale; 3 beat sets (journey, history, casting); playable diagrams; the "Still unclear" ladder; about 15 minutes for each page.
- Series and umbrella rules: "Previously" recaps, plot twists that set up the next page, a series question answered on the last page, and the whole journey at the end. An umbrella topic gets a map page, then one page for each relation.
- Kit: `assets/style.css`, `assets/engine.js` (players, ladders, quizzes, knowledge map with saved progress) and `assets/skeleton.html`. `scripts/build.py check` finds broken links between the body and `window.PAGE`; `build` checks, then joins the body with the kit.
- Tested on 9 pages before release: DNS (2 versions), authorization, Postgres to Siphon (2 pages) and communication protocols (4 pages).
