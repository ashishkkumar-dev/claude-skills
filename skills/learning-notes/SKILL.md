---
name: learning-notes
description: Build a story-first HTML learning page, or a series of pages, on a topic Ashish wants to learn, already knows, or explored with Claude, including how a system works end to end. Sorts his knowledge into the 4 quadrants, limits depth with a compass and parks rabbit holes. Use when he asks for notes, a learning page or a revision page on a topic. The output is an HTML artifact, not a Claude Doc. For a video, use video-notes-creator. For a research paper, use paper-explainer. For a repository or codebase, use open-source-repo-explorer. Make a PDF only when he asks for one.
---

# Learning notes

Build pages that teach one topic in about 15 minutes. The content must reach the depth of a senior expert. The delivery is theatre: a mystery, acts, a finale that gives the answer a new meaning.

> Good teaching is one-fourth preparation, three-fourths theatre. (Gail Godwin)

Part 1 decides **what** goes in the page. Part 2 decides **how** it is told. Do part 1 before part 2.

## Files of this skill

| File | Read it? | Purpose |
|---|---|---|
| `assets/skeleton.html` | yes | a page body with one of each component, and comments that give the rules |
| `assets/style.css` | **no** | tokens, light and dark themes, all component classes |
| `assets/engine.js` | **no** | players, ladders, quizzes, the knowledge map, saved progress |
| `scripts/build.py` | no, only run it | `check` finds broken links in a body; `build` checks, then joins the body with the kit; `split` gets the body back from a built page |

Columns: File = the path in this skill. Read it? = whether to open it. Purpose = what it holds.

The "Kit" section tells you all that you need about the CSS and the engine.

## Workflow

1. **Compass.** Write the goal, "done when" and the depth level for each part (see 1.1). Ask Ashish only for what you cannot infer.
2. **Cast and real case.** List the cast and pick one real case (see 1.2).
3. **Coverage map.** Run the depth questions up to the compass level, then compare with 2 or 3 canonical sources (see 1.3).
4. **Shape.** Choose one page or a series (see 2.5), the device and the beat set of each page (see 2.2), the mystery of each page, and its first picture (see 2.2a).
5. **Show the plan in chat and wait.** One line for each page: the mystery, the acts, the depth levels. Add the coverage map and the parked list. A wrong cut costs a full rebuild.
6. **Gather and check facts.** Run real commands when you can. Label each value as measured or as an example. Write "Not verified" when you cannot check a fact.
7. **Write the body.** Copy `assets/skeleton.html` to a work folder, fill it, and delete the parts that you do not need.
8. **Audit.** Run the word audit, the method audit, the expert-question test and the box count (see 1.4, 1.4a, 1.5 and 2.4b).
9. **Build and test.** `python3 scripts/build.py build body.html page.html`. Fix every problem that it prints. Read each note: fix it, or have a reason not to. Then do the "Checks before each publish".
10. **Publish** each page as an artifact. In a series, publish all pages, put the real links in the series nav, then publish again.
11. **Reply** with a short "Changed:" list, the gaps from the expert test, and the values that you did not verify. Do not repeat the page content in chat.

Keep each `body.html` in a durable place, never only in the scratchpad (a reboot clears it):

- If the notes repo exists (`~/Documents/notes`), save it as `learning/<topic>/<page>.body.html`, next to the page. The notes-repo skill commits both when he says "push it to git".
- Else save it in the working folder, and tell him the path.

A revision edits the body and builds again. If a body is lost, read the published page, save it, and run `python3 scripts/build.py split page.html body.html`.

## Part 1: content

### 1.1 Compass and depth levels

The compass sits at the top of each page. Keep it short: 1 or 2 lines for each item.

- **Goal:** why he learns this, in his words. Example: "make a contribution to Siphon".
- **Done when:** 2 or 3 things that he can do, not "understand". Example: "I can say why the slot lag grows when the producer is down."
- **Depth needed:** a level for each part, with its meaning in 2 to 4 words. Example: "WAL: L2, structure and cost".
- **Not covered here:** 1 line with the topics that he can expect but will not find. Link each one to its page or to the parked table.

| Level | Ask these depth questions |
|---|---|
| L0 | none: a name and one line |
| L1 | what it does; the decision point |
| L2 | L1, plus lookup, structure and cost, real numbers |
| L3 | L2, plus failure and concurrency, scale, why it was built this way |
| L4 | L3, plus the code |

Columns: Level = the depth of a part. Ask these depth questions = the questions of 1.3 that this level needs.

**The change test.** Before you go below the compass level, ask: "Would it change anything in the goal, or one line of a merge request?" If not, park it (see 1.6).

### 1.2 The cast and the real case

- **The cast comes first.** List every part of the system before any step. For each part give: does it belong to the system, how many exist, and who runs it, with real product names. Example (DNS): resolver, root servers, `.com` servers, the authoritative server, and who runs each one.
- **One real case from start to end.** A real person does a real thing with real products. Example: Priya buys a domain on GoDaddy and points it to Vercel at `76.76.21.21`. Fix the values (names, IDs, numbers) and use the same values in every part.

### 1.3 Depth questions and coverage map

Ask the core questions at each step, up to the compass level:

1. **Lookup:** how does the system find the next item? Name the key, the structure and the number of reads. Never hide a lookup in "it finds X".
2. **Decision point:** where does it choose between paths? Name what decides, and show each option.
3. **Structure and cost:** which data structure holds the data? Give its shape and the cost of one operation.
4. **Scale:** what changes when the input is 1000 times larger?
5. **Failure and concurrency:** what happens on a crash, a timeout, or 2 writers at the same time?
6. **Real numbers:** sizes, limits and defaults, each with its unit and its name.

Add domain questions:

| Domain | Expert standard | Added questions |
|---|---|---|
| Software | senior SDE | cost in I/O, memory and latency; configuration limits; how to observe it (a command, a view, a metric) |
| Physics | senior researcher | assumptions and where they stop being true; the key derivation; order of magnitude; the experiment that proves it |
| Robotics | senior robotics engineer | sense → estimate → plan → act loop; latency budget; failure modes and safety; simulation vs the real robot |

Columns: Domain = the topic area. Expert standard = whose level the page must reach. Added questions = questions in addition to the core questions.

For another domain, write 3 or 4 added questions of the same kind.

**Coverage map (before the build).** Find 2 or 3 canonical sources (official docs, a standard textbook, a key paper). Compare their contents with your list. Give each item a place (page, act, block) or a row in the parked list.

### 1.4 The word audit

Every word in a diagram, a table and a code block must be defined in the page, or be known from the chat. Check each one before the build.

- Define a term once, at first use: the plain meaning first, the name second, then an example.
- Use at most 3 new terms in one block. This is a ceiling, not a method: each term also gets 1 line on where the flow uses it. If a section needs more than 3 new terms, it is too dense: split it, or give the method terms their own part (see 1.4a).
- Write the name next to every number. Example: "OID 16390 = accounts".
- Every code or protocol block gets a **reading guide**: a table with one row for each line or field. Example: BEGIN, RELATION, UPDATE and COMMIT in a pgoutput dump.
- When a sentence can clash with something that he read before, add a **"Not the same thing"** box. Example: a slot's settings are fixed, but its position moves.

### 1.4a The method audit: show how, not only what

A definition says what a thing is. A method term also needs how it is done.

- **Method term:** a term that names a process: it takes inputs and makes an output. Examples: a signature, signature verification, a key exchange, a hash, HMAC, HKDF, a chain check, an index lookup.
- **At its first real use, show the method:** inputs → steps → output, as a small diagram, with toy numbers that he can check by hand. Add 1 line on why it works. Example (ECDSA signature): d, z, k → R = k·G, r = x of R, s = (z + r·d) ÷ k mod n → (r, s). Then show the verification that rebuilds R.
- **No black boxes in a flow.** Each box of a flow diagram shows its inputs, steps and output on the page, or links to the part that does. A box that only names a function fails the audit. Fail: "derive c hs, s hs". Pass: "c hs = HKDF(hs, 'c hs traffic', hash 1-2)", with HKDF explained on the same page.
- **Same toy numbers everywhere.** The method part and the flow use the same values, so he can follow one number from the method into the flow.
- If the method is below the compass level, still give inputs → output in 1 line, and park the steps (see 1.6). Never give only the name.

### 1.5 The expert-question test (after the build)

1. Write 10 questions that a senior interviewer would ask about the page's topic, at the compass level.
2. For each question, find the part that answers it.
3. Add what is missing, or list it as a gap in the reply.
4. Put the 10 questions in the "Director's notes" table at the end of the page.

When Ashish asks for a "deep review", start a separate agent that did not write the page. Give it the built page, the depth questions and the coverage map. Fix the gaps that it returns, or report them.

### 1.6 Parking rabbit holes

- In the page, a **rabbit-hole stop** box marks the place where curiosity pulls past the compass. It names the change test.
- At the top, the "Not covered here" line of the compass names the main parked topics.
- At the end, the **parked table** lists each topic with its hops (steps away from the goal) and a "come back when" trigger. Example: "Certificate chains · 2 · a client rejects your certificate".

## Part 2: delivery

### 2.1 The quadrants are stage devices

| Quadrant | On the page |
|---|---|
| Known knowns | the "Previously" recap and the anchors in the map |
| Known unknowns | his questions are the act titles |
| Unknown knowns | "You already know this" analogies, and wrong beliefs in "Guess first" |
| Unknown unknowns | plot twists: "you didn't ask, but ..." |

Columns: Quadrant = the knowledge type. On the page = the device that shows it.

The knowledge map comes after the first picture, before the cast and the acts. It shows all 4. "I get it" at the end of each act moves its chips to known knowns. Progress is saved in the browser.

### 2.2 The arc of one page

1. **Playbill.** The title, the short compass and the folded 30-second answer (see 2.2a). Nothing else goes before the cold open.
2. **Cold open.** A real person, real names, one odd fact, and one question. Example: "The server needed 2 ms. Why did the rider wait 342 ms?" Add a "Jump to the answer" link for revision.
3. **First picture.** One playable picture of the whole real case (see 2.2a). Then the knowledge map.
4. **Acts.** Each act opens with its answer in 2 or 3 sentences, then the beats, then a "Try it yourself first" problem (see 2.4a). The acts do not answer the cold-open question.
5. **Finale.** "Guess first", a playable picture, the answer, then the **reframe**: the new meaning. Example: "Bytes are cheap. Round trips are expensive." Then Know it, Feel it, Do it (John Frame's 3 views), and one check.
6. **Curtain call.** The parked table, a 2-minute revision quiz with a score, and the Director's notes.

Pick one beat set for each page. Use the same beats in every act of that page.

| Device | Use it for | Beats in each act |
|---|---|---|
| Journey | a flow: a request, a row, a packet that moves through a system | What happens · Numbers · What can go wrong |
| History | ideas that replaced each other | The demand · The fix · Real world · The crack |
| Casting | siblings that do the same kind of job | The job · HTTP alone (the default fails) · The hero · Its limit |

Columns: Device = the story shape. Use it for = the topic shape. Beats in each act = the fixed sections of each act.

**A flow topic is a journey page.** Cut its acts where the owner of the data, the medium or the time changes. Example: the backend writes the WAL → the walsender reads it later → Siphon sends it to NATS. Aim for 3 or 4 acts.

**Analogy map before every flow.** Each flow (a journey act, a protocol, a sequence diagram) starts with a simple everyday story, before any technical term:

- One story step for each step of the flow, with the same step numbers.
- Each story step has 3 lines: the story; "In tech terms" (story word = tech term, with the toy value and the key that protects it, for example "mix 8 = client key share 8"); and what an outsider sees, when that matters.
- Use a step-through card (Previous and Next) or a player. Show what each side holds as the steps go on.
- Then give the technical flow. Keep both in sync: a change in one changes the other.

Example: the café waiter story on the TLS page (paint mix = key share, ID card = certificate, stamp = CertificateVerify, wax seal = Finished).

### 2.2a The 30-second answer and the first picture

**The 30-second answer** (`details.brief`) is the whole topic as he would say it in an interview.

- Write it in the first person, 80 to 130 words, in the order that he would speak.
- Use only terms that the page defines.
- Keep it folded, with the label "Spoiler". It gives away the finale, so a first-time reader can skip it.
- In a series, each page has its own 30-second answer.

**The first picture** (`section#pic`) shows the real case from start to end before the technical detail.

- Use 3 to 6 steps, a play button and plain words. Use no new term, or define it in the caption.
- Show what happens, not why. If the picture answers the cold-open question, remove that step.
- End with 1 or 2 sentences that name the parts that the acts explain.
- The analogy map (see 2.2) still comes before each technical flow. The first picture shows the real case; the analogy map shows a daily-life story.

### 2.3 Kinetic diagrams

- Every flow, branch or hierarchy is a diagram. A table is only for values to look up, and it has a "Columns:" line.
- A diagram with steps gets a **play button**. Each press shows the steps one by one with a caption.
- Diagram rules: `viewBox="0 0 680 H"`, content inside x = 10 to 670, one colour for each kind of thing, a legend when colour carries meaning, its own `<marker id>`. Check by eye that no text crosses a box, an arrow or other text.

### 2.4 Attention tools

Ashish loses attention when a hard paragraph comes back again and again. So:

- **"Still unclear" ladder** on each hard part: Picture → Analogy → Worked example → Exact text. Each press gives a different form, never the same text again.
- **"Guess first"** before a reveal.
- **Intermission** after a hard act: a `section.interval` with 1 line on what he has now. Every act ends with a link back to the map.
- Short text: 1 or 2 lines when that is enough. Tag each act with its depth and minutes, and "Hard" when it is hard.
- ASD-STE100: max 20 words in an instruction, max 25 in a description, one idea per sentence, active voice. No em dashes. No Hindi phrases.

### 2.4a Try it yourself first

Each act ends with one open problem (`div.try`). Skip it only in an act where every part is L0 or L1.

- Ask for an estimate, a design choice or a diagnosis. Do not ask for a definition, and do not give options.
- Use the values of the real case, and give every number that he needs.
- Fold the reasoning under "Show the reasoning". Write it as he would say it aloud: the steps, the arithmetic, the result, then what the result changes.
- Example: "400 servers have 3 disks each. A disk lasts about 30 years. How often does a disk die?" Reasoning: 1,200 disks ÷ about 11,000 days = 1 disk each 9 days, so automate the replacement.
- Check the arithmetic by running it.

Use a multiple-choice quiz in an act only when the wrong options show real wrong beliefs. The finale and the revision quiz stay multiple choice.

### 2.4b The box limit

Too many coloured boxes make a page hard to read. Use **at most 2 boxes in each act**, with prose between them.

- These count as boxes: `.bridge`, `.stop`, `.twist`, `.terms`, and a `.ladder` outside a twist. A ladder inside a twist is part of the twist.
- These do not count: the answer, the beats, diagrams, tables, the analogy map, `.try` and `.quiz`.
- When an act needs more, keep the 2 boxes that he needs most. Write the others as normal sentences in the beat where they belong. A definition or a "Not the same thing" line works well in prose.
- Never drop content to meet the limit. If the act is still too dense, split it.

### 2.5 Size, series and umbrella topics

- **About 15 minutes for each page.** Split a bigger topic into a series.
- **Series rules:**
  - Each page has its own mystery and its own finale.
  - Pages 2 and later open with "Previously": 2 or 3 sentences.
  - A plot twist on one page can set up the next page. Say so in the twist.
  - An optional series question is asked on the first page and answered only on the last.
  - The series ends with **the whole journey**: one playable picture of the real case from start to end, at most 12 steps, 4 in each row.
- **Umbrella topic** (many technologies under one name, for example communication protocols):
  - Page 0 is the map: the cast of all members, the relations between them, and a trade-offs table. Keep every member at L1.
  - Then one page for each relation, with its device: stacked layers → journey; successors → history; siblings → casting.

## Kit

`build.py build` puts the fonts, `style.css` and `engine.js` around the body. The body has these parts, in order (see `assets/skeleton.html`):

| Part | Markup |
|---|---|
| Playbill | `header.panel`: `.lbl`, `nav.series`, `h1`, `.compass dl`, `details.brief#brief` |
| Cold open | `section.stage#cold`, `.night` rows, `.bigq`, a link to `#fin` |
| Previously | `section.interval#prev` |
| First picture | `section.panel#pic`: a player, then 1 or 2 sentences |
| Knowledge map | `section.panel#map`: `#m-kk #m-ku #m-uk #m-uu`, `#reset` |
| Cast | `article.scene#cast`: first page of a topic, or the map page of a series |
| Act | `article.scene#aN`: `.acthead` (`.when`, `h2`), `.tags`, `.answer`, `.beat.b-demand / b-fix / b-real / b-crack`, `.twist`, `.ladder`, `.bridge`, `.stop`, `.terms`, `.try`, `.quiz`, `footer .got` |
| Finale | `article.scene#fin`: `.quiz.predict`, `.answer`, `.reframe`, `.three` (`.k .f .d`) |
| Curtain call | `#journey` (optional), `#parked`, `#rev` (`#ladder-list`, quizzes `r1`…, `#score`), `#director` (`table.coverage`) |

Columns: Part = the section of the page. Markup = its classes and ids.

Engine behaviour:

- **Player:** `<button id="play-x" data-play="svgId" [data-attr="data-t"] [data-glow] [data-ms="2200"]>` and `<span id="play-x-msg">`. The svg groups have `data-w="0"`, `"1"` … (or the `data-attr` that you name). `PAGE.players['play-x']` has one caption for each step.
- **Ladder:** `.ladder[data-sec]` with an empty `.rungs`, then `.rung[data-name]` blocks (all but the first `hidden`), then `.next-rung`.
- **Quiz:** `.quiz[data-q]` with `.opts` buttons, exactly one `data-ok`, and a `.reveal`. Ids `r1`, `r2` … count in `#score`.
- **Folded blocks:** `details.brief` and the `details` in `.try` need no script. The engine opens them for a print.
- **Map:** `window.PAGE = {kk: [text], ch: [[sectionId, 'ku' | 'uu', text]], uk: [[sectionId, text]], players: {...}}`. A `.got[data-sec]` button moves that section's chips to known knowns.
- SVG classes: boxes `bx` with `k-kk k-uk k-uu k-ac k-gr`, `note`; text `tt` (title), `tx` (detail), `zl` (zone label), `c-kk c-uu c-ac` (text colour); lines `ln`, `ln d` (dashed), arrow heads `ah`; a zone `zone`.

`build.py check` reports: duplicate ids and marker ids, map chips and buttons that point to missing sections, players without an svg, a caption span or the right number of captions, quizzes without one `data-ok` and a `.reveal`, terms blocks with more than 3 terms, `.try` blocks without folded reasoning, and em dashes. A problem stops the build.

It also prints notes, which do not stop the build: no `#brief`, no `#pic`, an act without a `.try`, and an act with more than 2 boxes. A page from before 0.3.0 prints these notes and still builds. Do not restructure an old page for them unless he asks.

## Checks before each publish

1. `build.py build` prints no problems.
2. Serve the folder on a local port and open the page in the browser pane (a `file://` page does not run). Confirm no console errors.
3. Press each player, each ladder, each quiz, each folded block and each "I get it". Confirm the map moves.
4. Look at each diagram in light and dark mode for clipped or overlapping text. Check a 375 px width for horizontal scroll.
5. Confirm the word audit, the method audit and the expert-question test are done. For the method audit, list every box of every flow diagram, and point to its inputs, steps and output on the page.

## Change rules

- Revise; do not rebuild. Change only the part that he names.
- When he gives a diagram, a flow or a table, keep all of its content. Restyle it, but do not shorten, merge or rename its lines. Ask before you drop anything.
- Put new content in the section where it belongs, not at the end.
- When a new answer in chat corrects the page, fix the page in the same turn, or ask "Add this to the page?".
- When he says "show it here first", answer in chat only.
- When he retells the topic in his own words, give feedback: what worked, a table "You said | Correct", what is missing, and a short better version.

## Output

- One artifact for each page. Keep revising the same artifact.
- Make a PDF only when he asks. Print the page to PDF; the ladders show their first rung, and the folded blocks open.
