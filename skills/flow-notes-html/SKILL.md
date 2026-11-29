---
name: flow-notes-html
description: Revise an HTML study page that this skill built before (tabs, a flow stepper and a side tree). Use only when Ashish asks to change an existing flow-notes page. For new notes, including how a system works end to end, use learning-notes.
---

# Flow notes HTML

Build one self-contained HTML page that teaches a technical flow with one example, many diagrams and little text. The page is for learning and for fast revision. Its depth must match the notes of a top senior expert in the domain (see "Depth standard"): a senior SDE for software, a senior researcher for physics, a senior robotics engineer for robotics.

## Files of this skill

| File | Read it? | Purpose |
|---|---|---|
| `assets/skeleton.html` (6 KB) | yes | the page markup: overview, tabs, empty sections |
| `assets/data.example.js` (4 KB) | yes | the DATA block: overview, tree, steps, init |
| `assets/style.css` (15 KB) | **no** | colours and layout; never change it |
| `assets/engine.js` (15 KB) | **no** | stepper, blocks, tree highlight, reader, links, term index |
| `scripts/build_page.py` | no, only run it | joins the 4 files into one HTML page, or splits a page back |

Never open `style.css` or `engine.js`. The "Engine" section below tells you all that you need. If the files are not available, rebuild them from that section.

## When to use

- **New notes go to the learning-notes skill**, also for a flow end to end. It tells a flow as a journey page. This skill stays only to revise the pages that it built before. It is removed when those pages are rebuilt with learning-notes.
- He asks to change a page that this skill made. Then revise it; do not rebuild it.
- Do not make a PDF unless he asks for a PDF.

## Workflow

1. Settle the example input first: one concrete example that goes through the whole flow (for example, `UPDATE accounts SET balance = 500 WHERE id = 7`). Fix its values (names, IDs, numbers, positions) and use the same values in every part.
2. Split the flow into parts (tabs) with the rule in "Choosing the parts".
3. Make the coverage map (see "Depth standard", gate 1).
4. Show the plan in chat and wait for Ashish to confirm it: the example input, one line for each part (name, where it ends, which branches it holds), and the coverage map. A wrong cut or a missing concept costs a full rebuild.
5. Gather and check the facts. Run real commands when you can (for example, a local server). Label each value as measured or as an example. Write "Not verified" when you cannot check a fact.
6. Copy `assets/skeleton.html` to `page.html` and `assets/data.example.js` to `data.js` in a work folder. Fill the markup of `page.html` and the DATA of `data.js`.
7. Build: `python3 scripts/build_page.py build page.html data.js out.html`.
8. Test `out.html` (see "Checks"), and run the expert-question test (gate 2). Then publish it as an artifact. Keep `page.html` and `data.js` for the next change.
9. Reply with a short "Changed:" list and the gaps from gate 2, if any. Do not repeat the page content in chat.

**To revise a page in a new session:** get the built HTML, run `python3 scripts/build_page.py split built.html src/`, edit `src/page.html` and `src/data.js`, then build again. Do not read the whole built page.

## Choosing the parts

A part is one tab. Decide the parts with these rules, in this order:

1. List all the steps of the example, from start to end.
2. Mark each handoff point between two steps. A handoff point is a place where one of these changes:
   - the owner of the data (for example, backend process → WAL sender → client);
   - the medium (for example, network → RAM → disk);
   - the time (for example, the reply to the client → work that runs later in the background).
3. Cut the flow at the strongest handoff points.
4. Check the size of each segment:
   - fewer than 4 steps: merge it with the next or previous segment;
   - 4 to 12 steps: keep it as one part;
   - more than 12 steps: cut it again at the next handoff point.
5. Put each branch (another path for a condition, for example HOT update vs normal update) in the correct place:
   - a branch with 1 to 3 steps of its own: blocks in the step, or an edge-case card;
   - a branch with 4 or more steps and its own handoff point: its own part.
6. Put a lens part after all the flow parts. A lens part shows the same flow from a different angle, for example the code of one tool.
7. Keep the total at 2 to 5 parts.

Example (Postgres page): "Request to RAM" ends when the page is in shared_buffers. "Processing in RAM" ends when COMMIT returns. "WAL to ClickHouse" starts when the WAL sender reads the WAL later. "Siphon: the code" is a lens part.

## Depth standard

The happy path of one example is not enough. A senior expert also explains the choices, the structures, the scale and the failures. Use these gates.

### Core depth questions (ask them at every step)

1. **Lookup:** how does the system find the next item? Name the key, the structure that it searches and the number of reads. Never hide a lookup inside "it finds X". Example: "find the row for id = 7" must show the B-tree search, metapage → top page → leaf → (42,3).
2. **Decision point:** where does the system choose between paths? Name what decides the choice and show every option. Example: index scan vs seq scan, decided by the row estimate.
3. **Structure and cost:** which data structure or model holds the data here? Give its shape and the cost of one operation. Example: about 367 keys for each B-tree leaf page.
4. **Scale:** what changes when the input is 1000 times larger? Example: a GB-size index does not fit in shared_buffers.
5. **Failure and concurrency:** what happens on a crash, a timeout or two writers at the same time? Example: a crash before the WAL fsync.
6. **Real numbers:** give real sizes, limits and defaults, each with its unit and its name. Example: WAL segment 16 MB.

### Domain depth questions (add them to the core questions)

| Domain | Expert standard | Added questions |
|---|---|---|
| Software | senior SDE | cost in I/O, memory and latency; configuration limits; how to observe it (a command, a view, a metric) |
| Physics | senior researcher | assumptions and where they stop being true; derivation of the key equation; order of magnitude; the experiment that proves it |
| Robotics | senior robotics engineer | sense → estimate → plan → act loop; latency budget; failure modes and safety; simulation vs the real robot |

Columns: Domain = the topic area; Expert standard = whose level the page must reach; Added questions = what to ask in addition to the core questions.

For a domain that is not in the table, write 3 or 4 added questions of the same kind. Show them in the coverage map.

### Gate 1: coverage map (before the build)

1. Run the core questions and the domain questions over each step of the plan.
2. Find 2 or 3 canonical sources (the official docs, a standard textbook, a key paper). Compare their tables of contents with the list.
3. Write the coverage map. Each item is a concept, a decision point or an edge case. Mark it with its place (part and step, block, drawer or edge case), or with "out of scope, because ...".
4. Show the map with the part plan. Ashish approves it or adds items.

### Placement of depth

- The main step stays short: the diagram and at most 3 points.
- The depth goes into blocks, drawers and edge-case cards.

### Gate 2: expert-question test (after the build)

1. Write 10 questions that a senior interviewer or a thesis examiner would ask about the topic. Example: "When does Postgres choose a seq scan instead of an index scan?"
2. For each question, find the step, block or edge case that answers it.
3. Add the missing content, or list the question as a gap in the reply.

### Gate 3: independent review (only when Ashish asks for a "deep review")

Start a separate agent that did not write the page. Give it only the built page, the depth questions and the coverage map. It returns a list of gaps. Fix the gaps or report them.

## Page structure

1. **Top section, "The whole path in one picture".**
   - One block diagram: one row for each part, at most 4 boxes in a row. Each box has a short name and one key fact, for example "Search the index: accounts_pkey → (42,3)". A click on a box opens its step.
   - "The steps in words": one short line for each step, each with a link to its step. Keep each line brief. Name the key field or value, not the theory.
   - One last line for work that happens later or in the background.
2. **Tabs, one for each part.** Each tab has these sections, in this order:
   1. Concept: a structure diagram and at most 3 new terms.
   2. The flow: a clickable stepper. The flow diagram is on the left and the step card on the right.
   3. Edge cases: cards in the form "If: <case>" + 1 or 2 sentences + a "Go to step N" button.
   4. "See it yourself": commands with their real output as comments.
   5. Sources and term index. The term index is built automatically.
3. **Side panel: a context tree** (for example, a folder tree, the services or the files). It highlights, in pink (`--hl`), the items of the current section or step. Each step and each block lists its items in `files`.
4. **Full-screen reader.** A click on a step card opens it full screen, with the tree beside it.

## The step card

- Fixed parts: title, one-line `sub` (the input), `result` (the output), then `facts` such as Reads, Changes, Result, Where.
- Body: the diagram first, with the real values of the example. Then at most 3 short points.
- At most 3 new terms in a step: `[id, "Plain meaning (name)", "definition", "Example: ..."]`.
- A heavy step uses `subs` (blocks). Each block has a title, its own `files`, its own html and its own terms. The engine shows pills and Previous/Next block buttons.
- A deep topic that needs many diagrams goes in a drawer. Use a drawer only when blocks are not enough. A drawer is a hidden `<div>` under the flow section with 3 to 5 parts. A button in the step body shows it. It has pills for the parts, Previous and Next part buttons, a Close button, and `data-files` on each part for the tree highlight. Add its small script to `data.js`.

## Content rules

- Use a diagram for every flow, branch or hierarchy. Replace a list of 3 or more steps with a diagram when you can.
- Use a table only for values to look up. Each table has a "Columns:" line that explains each column.
- Put the example input before the steps.
- Write the name next to every number, for example "OID 16390 = accounts" or "file 24576 (accounts)". A diagram and its text name the same items.
- Define each term once, at first use, with an example. Write the plain meaning first and the name second. Use at most 3 new terms in one block. Never use a term that the page or the chat has not defined.
- Keep the text short: 1 or 2 lines when that is enough. Do not add byte-level dumps or long tables unless Ashish asks. Remove text when a diagram says the same thing.
- Write in ASD-STE100: max 20 words in an instruction, max 25 in a description, one idea per sentence, active voice. Do not use em dashes.
- When a new answer in chat corrects the page, fix the page in the same turn, or ask "Add this to the page?".

## Change rules

- Revise; do not rebuild. Change only the part that he names, and keep the rest.
- Put new content in the section where it belongs, not at the end of the page.
- When he says "show it here first" or "don't update the HTML", answer in chat only. Edit the page after he confirms.
- When he retells the flow in his own words, give feedback in this form: what worked, a table "You said | Correct", what is missing, and a short better version. Do not edit the page unless he asks.

## Diagram rules (SVG in the page)

- Use `viewBox="0 0 680 H"` and `width` from CSS. Keep content inside x = 10 to 670.
- Use the page classes: `violet`, `green`, `warm`, `gray`, `hlbox` for boxes; `tt` (title), `tx` (detail), `lbl` (caption in capitals); `ln` for lines and arrows. Give each SVG its own `<marker id>`.
- Use one colour for each kind of thing, and add a one-line legend when the colours carry meaning.
- Check by eye that no text crosses a box edge, an arrow or another text. Shorten the text or widen the box.
- In a JS template literal (step body), do not use backticks or `${`.

## Engine (assets/engine.js)

The engine gives these functions; `data.js` feeds them and calls them in `initPage()`:

- `OVERVIEW` → `drawOverview()`: the top diagram (snake layout, 4 boxes for each row) and the step list.
- `TREE` → `buildTree()`; `highlight(files, label)`; `SECTION_FILES` for sections without a stepper; `watchSections()` follows the scroll.
- `makeStepper(sectionId, STEPS)`: needs the ids `flow-<id>`, `<id>-kick`, `<id>-title`, `<id>-facts`, `<id>-body`, `<id>-terms`, `<id>-prev`, `<id>-next` in that section. It supports `subs` (blocks).
- Tabs: `tabN` buttons and `panelN` panels. `selectTab(n)` moves the tree into the active tab.
- Links: `data-goto="step:<sectionId>:<n>[:<block>]"` or `data-goto="sec:<sectionId>"`. They work from any tab.
- Reader: a click on `.flow .panel` opens it full screen; Esc closes it.
- Term index: `<ul class="index" data-index-for="panelN">` collects the section terms and the step terms of that tab.

The engine runs `initPage()` from `data.js` at the end. `initPage()` calls `buildTree()`, `drawOverview()`, one `makeStepper()` for each flow section, `buildTermIndexes()` and `watchSections()`.

## Checks before each publish

1. Run `node --check data.js`.
2. Open the page in Playwright. Confirm no page errors or console errors.
3. Click through the overview links, each stepper, the blocks, the reader and each tab.
4. Take a screenshot of each changed step or section, and look at it for clipped or overlapping text.
5. Confirm that wide code or tables do not push the side panel out of place (`min-width: 0` on grid children).
6. Confirm that gate 2 is done: each of the 10 expert questions has an answer in the page, or it is in the reply as a gap.

## Output

- Publish the page as an artifact, and keep revising the same artifact.
- Make a PDF only when Ashish asks for one.
