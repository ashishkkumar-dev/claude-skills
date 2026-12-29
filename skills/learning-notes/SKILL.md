---
name: learning-notes
description: Build a story-first HTML learning page, or a series of pages, on a topic Ashish wants to learn, already knows, or explored with Claude, including how a system works end to end. Sorts his knowledge into the 4 quadrants, limits depth with a compass and parks rabbit holes. Use when he asks for notes, a learning page or a revision page on a topic. The output is an HTML artifact, not a Claude Doc. For a video, use video-notes-creator. For a research paper, use paper-explainer. For a repository or codebase, use open-source-repo-explorer. Make a PDF only when he asks for one.
---

# Learning notes

Build pages that teach one topic in about 15 minutes, at the depth of a senior expert, told as theatre: a mystery, acts, a finale that gives the answer a new meaning. Part 1 decides **what** goes in the page. Part 2 decides **how** it is told. Do part 1 first.

## Files of this skill

- `assets/skeleton.html`: **read it.** A page body with one of each component. Its markup and comments are the reference for classes and ids.
- `assets/style.css`, `assets/engine.js`: do not read. The "Kit" section gives what the skeleton does not show.
- `scripts/build.py`: only run it. `check` finds broken links in a body, `build` checks and joins the body with the kit, `split` gets the body back from a built page.

## Workflow

1. **Compass** (1.1). Ask Ashish only for what you cannot infer.
2. **Cast and real case** (1.2).
3. **Coverage map** (1.3).
4. **Shape:** one page or a series (2.5), then the device, beat set and mystery of each page (2.2).
5. **Show the plan in chat and wait.** One line for each page: the mystery, the acts, the depth levels. Add the coverage map and the parked list. A wrong cut costs a full rebuild.
6. **Gather and check facts.** Run real commands when you can. Label each value as measured or as an example. Write "Not verified" when you cannot check a fact.
7. **Write the body.** Copy the skeleton to a work folder, fill it, and delete the parts that you do not need.
8. **Audit:** words (1.4), methods (1.4a), expert questions (1.5).
9. **Build and test.** `python3 scripts/build.py build body.html page.html`. Fix every problem that it prints. Then do the "Checks before each publish".
10. **Publish** each page as an artifact. In a series, publish all pages, put the real links in the series nav, then publish again.
11. **Reply** with a short "Changed:" list, the gaps from the expert test, and the values that you did not verify. Do not repeat the page content in chat.

Keep each `body.html` in a durable place, never only in the scratchpad: in the notes repo as `~/Documents/notes/learning/<topic>/<page>.body.html`, next to the page. If there is no notes repo, use the working folder and tell him the path. A revision edits the body and builds again. If a body is lost, save the published page and run `build.py split page.html body.html`.

## Part 1: content

### 1.1 Compass and depth levels

The compass sits at the top of each page:

- **Goal:** why he learns this, in his words. Example: "make a contribution to Siphon".
- **Done when:** 2 or 3 things that he can do, not "understand". Example: "I can say why the slot lag grows when the producer is down."
- **Depth needed:** a level for each part. The level selects the depth questions of 1.3:

| Level | Depth questions |
|---|---|
| L0 | none: a name and one line |
| L1 | what it does; the decision point |
| L2 | L1, plus lookup, structure and cost, real numbers |
| L3 | L2, plus failure and concurrency, scale, why it was built this way |
| L4 | L3, plus the code |

**The change test.** Before you go below the compass level, ask: "Would it change anything in the goal, or one line of a merge request?" If not, park it (1.6).

### 1.2 The cast and the real case

- **The cast comes first.** List every part of the system before any step: does it belong to the system, how many exist, and who runs it, with real product names. Example (DNS): resolver, root servers, `.com` servers, the authoritative server.
- **One real case from start to end.** A real person does a real thing with real products. Example: Priya buys a domain on GoDaddy and points it to Vercel at `76.76.21.21`. Use the same names, IDs and numbers in every part.

### 1.3 Depth questions and coverage map

Ask these at each step, up to the compass level:

1. **Lookup:** how does the system find the next item? Name the key, the structure and the number of reads. Never hide a lookup in "it finds X".
2. **Decision point:** where does it choose between paths? Name what decides, and show each option.
3. **Structure and cost:** which data structure holds the data? Give its shape and the cost of one operation.
4. **Scale:** what changes when the input is 1000 times larger?
5. **Failure and concurrency:** what happens on a crash, a timeout, or 2 writers at the same time?
6. **Real numbers:** sizes, limits and defaults, each with its unit and its name.

Add the questions of the domain. The page must reach the expert standard in brackets. For another domain, write 3 or 4 of the same kind.

- **Software** (senior SDE): cost in I/O, memory and latency; configuration limits; how to observe it (a command, a view, a metric).
- **Physics** (senior researcher): assumptions and where they stop being true; the key derivation; order of magnitude; the experiment that proves it.
- **Robotics** (senior robotics engineer): sense → estimate → plan → act loop; latency budget; failure modes and safety; simulation vs the real robot.

**Coverage map (before the build).** Compare your list with 2 or 3 canonical sources (official docs, a standard textbook, a key paper). Give each item a place (page, act, block) or a row in the parked list.

### 1.4 The word audit

Every word in a diagram, a table and a code block is defined in the page, or known from the chat.

- Define a term once, at first use: the plain meaning, then the name, an example, and 1 line on where the flow uses it.
- At most 3 new terms in one block. This is a ceiling, not a method: split a denser section, or give the method terms their own part (1.4a).
- Write the name next to every number. Example: "OID 16390 = accounts".
- Every code or protocol block gets a **reading guide**: a table with one row for each line or field. Example: BEGIN, RELATION, UPDATE and COMMIT in a pgoutput dump.
- When a sentence can clash with something that he read before, add a **"Not the same thing"** box. Example: a slot's settings are fixed, but its position moves.

### 1.4a The method audit: show how, not only what

A **method term** names a process that takes inputs and makes an output: a signature, a key exchange, a hash, HMAC, HKDF, a chain check, an index lookup.

- **At its first real use, show the method:** inputs → steps → output, as a small diagram, with toy numbers that he can check by hand, plus 1 line on why it works. Example (ECDSA signature): d, z, k → R = k·G, r = x of R, s = (z + r·d) ÷ k mod n → (r, s). Then show the verification that rebuilds R.
- **No black boxes in a flow.** Each box shows its inputs, steps and output on the page, or links to the part that does. Fail: "derive c hs, s hs". Pass: "c hs = HKDF(hs, 'c hs traffic', hash 1-2)", with HKDF explained on the same page.
- **Same toy numbers** in the method part and in the flow.
- Below the compass level, still give inputs → output in 1 line, and park the steps (1.6). Never give only the name.

### 1.5 The expert-question test (after the build)

Write 10 questions that a senior interviewer would ask at the compass level. Find the part that answers each one. Add what is missing, or list it as a gap in the reply. Put the 10 questions in the "Director's notes" table.

When Ashish asks for a "deep review", start a separate agent that did not write the page. Give it the built page, the depth questions and the coverage map. Fix the gaps that it returns, or report them.

### 1.6 Parking rabbit holes

- A **rabbit-hole stop** box marks the place where curiosity pulls past the compass. It names the change test.
- The **parked table** at the end lists each topic with its hops (steps away from the goal) and a "come back when" trigger. Example: "Certificate chains · 2 · a client rejects your certificate".

## Part 2: delivery

### 2.1 The quadrants are stage devices

- **Known knowns:** the "Previously" recap and the anchors in the map.
- **Known unknowns:** his questions are the act titles.
- **Unknown knowns:** "You already know this" analogies, and wrong beliefs in "Guess first".
- **Unknown unknowns:** plot twists: "you didn't ask, but ..."

The knowledge map at the top shows all 4. "I get it" at the end of each act moves its chips to known knowns.

### 2.2 The arc of one page

1. **Cold open.** A real person, real names, one odd fact, and one question. Example: "The server needed 2 ms. Why did the rider wait 342 ms?" Add a "Jump to the answer" link for revision.
2. **Acts.** Each act opens with its answer in 2 or 3 sentences, then the beats. The acts do not answer the cold-open question.
3. **Finale.** "Guess first", a playable picture, the answer, then the **reframe**: the new meaning. Example: "Bytes are cheap. Round trips are expensive." Then Know it, Feel it, Do it (John Frame's 3 views), and one check.
4. **Curtain call.** The parked table, a 2-minute revision quiz with a score, and the Director's notes.

Pick one device for each page. Use its beats in every act of that page.

| Device | Use it for | Beats in each act |
|---|---|---|
| Journey | a flow: a request, a row, a packet that moves through a system | What happens · Numbers · What can go wrong |
| History | ideas that replaced each other | The demand · The fix · Real world · The crack |
| Casting | siblings that do the same kind of job | The job · HTTP alone (the default fails) · The hero · Its limit |

**A flow topic is a journey page.** Cut its 3 or 4 acts where the owner of the data, the medium or the time changes. Example: the backend writes the WAL → the walsender reads it later → Siphon sends it to NATS.

**Analogy map before every flow.** Each flow (a journey act, a protocol, a sequence diagram) starts with a simple everyday story, before any technical term:

- One story step for each step of the flow, with the same step numbers. A change in one changes the other.
- Each story step has 3 lines: the story; "In tech terms" (story word = tech term, with the toy value and the key that protects it, for example "mix 8 = client key share 8"); and what an outsider sees, when that matters.
- Use a step-through card (Previous and Next) or a player. Show what each side holds as the steps go on.
- Then give the technical flow.

Example: the café waiter story on the TLS page (paint mix = key share, ID card = certificate, stamp = CertificateVerify, wax seal = Finished).

### 2.2a The 30-second answer

`details.brief` is the whole topic as he would say it in an interview: first person, 80 to 130 words, in the order that he would speak, only terms that the page defines. Keep it folded, with the label "Spoiler", because it gives away the finale. In a series, each page has its own.

### 2.3 Kinetic diagrams

- Every flow, branch or hierarchy is a diagram. A table is only for values to look up, and it has a "Columns:" line.
- A diagram with steps gets a **play button** and one caption for each step.
- `viewBox="0 0 680 H"`, content inside x = 10 to 670, one colour for each kind of thing, a legend when colour carries meaning, its own `<marker id>`. No text crosses a box, an arrow or other text.

### 2.4 Attention tools

Ashish loses attention when a hard paragraph comes back again and again. So:

- **"Still unclear" ladder** on each hard part: Picture → Analogy → Worked example → Exact text. Each press gives a different form, never the same text again.
- **"Guess first"** before a reveal.
- **Intermission** after a hard act: a `section.interval` with 1 line on what he has now. Every act ends with a link back to the map.
- Short text: 1 or 2 lines when that is enough. Tag each act with its depth and minutes, and "Hard" when it is hard.
- ASD-STE100: max 20 words in an instruction, max 25 in a description, one idea per sentence, active voice. No em dashes. No Hindi phrases.

### 2.5 Size, series and umbrella topics

About 15 minutes for each page. Split a bigger topic into a series:

- Each page has its own mystery and its own finale. Pages 2 and later open with "Previously": 2 or 3 sentences.
- A plot twist can set up the next page. Say so in the twist.
- An optional series question is asked on the first page and answered only on the last.
- The series ends with **the whole journey**: one playable picture of the real case from start to end, at most 12 steps, 4 in each row.

**Umbrella topic** (many technologies under one name, for example communication protocols): page 0 is the map: the cast of all members, the relations between them, and a trade-offs table. Keep every member at L1. Then one page for each relation: stacked layers → journey; successors → history; siblings → casting.

## Kit

The skeleton shows the order of the parts, all ids and the usual markup. This is what it does not show:

- **Player:** optional attributes on the button: `data-attr="data-t"` (steps marked with another attribute than `data-w`), `data-ms="2200"` (time for each step). Steps start at 0. `PAGE.players` has one caption for each step.
- **Quiz:** ids `r1` to `r9` count in `#score`.
- **SVG classes:** boxes `bx` with `k-kk k-uk k-uu k-ac k-gr`, `note`; text `tt` (title), `tx` (detail), `zl` (zone label), `c-kk c-uu c-ac` (text colour); lines `ln`, `ln d` (dashed), arrow heads `ah`; a zone `zone`.
- **Whole journey:** a section with the id `journey`, before `#parked`.

## Checks before each publish

1. `build.py build` prints no problems.
2. Serve the folder on a local port and open the page in the browser pane (a `file://` page does not run). Confirm no console errors.
3. Press each player, ladder, quiz and "I get it". Confirm the map moves.
4. Look at each diagram in light and dark mode for clipped or overlapping text. Check a 375 px width for horizontal scroll.
5. The word audit, the method audit and the expert-question test are done. For the method audit, list every box of every flow diagram, and point to its inputs, steps and output on the page.

## Change rules

- Revise; do not rebuild. Change only the part that he names. Keep the same artifact.
- When he gives a diagram, a flow or a table, keep all of its content. Restyle it, but do not shorten, merge or rename its lines. Ask before you drop anything.
- Put new content in the section where it belongs, not at the end.
- When a new answer in chat corrects the page, fix the page in the same turn, or ask "Add this to the page?".
- When he says "show it here first", answer in chat only.
- When he retells the topic in his own words, give feedback: what worked, a table "You said | Correct", what is missing, and a short better version.
- Make a PDF only when he asks. Print the page to PDF; the ladders show their first rung, and the 30-second answer opens.
