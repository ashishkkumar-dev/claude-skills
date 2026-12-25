# learning-notes

Builds story-first HTML learning pages on a topic that you want to learn, already know, or explored with Claude. A big topic becomes a series of pages of about 15 minutes each. It replaces the flow-notes-html skill, which is removed: a flow topic, such as a request from client to disk, is a journey page. Get the old skill from the git history if you need to edit a page that it built.

## The problem

Deep notes were hard to read. The pages of the old flow-notes-html skill had the right depth, but:

- They explained steps before the parts. The DNS draft never said which servers belong to DNS or who runs them.
- Nothing stopped a rabbit hole. Learning the Postgres WAL for a Siphon contribution went down to how a query is processed, with no change to the goal.
- A hard paragraph that came back again and again lost the reader's attention.

## How it works

The skill has 2 parts.

1. **Content** (what goes in). A compass sets the goal, "done when" and a depth level from L0 to L4 for each part. The level decides which depth questions to ask. Anything deeper is parked with a "come back when" trigger. The cast and one real case come first. A word audit, reading guides under code, and a 10-question expert test close the gaps.
2. **Delivery** (how it is told). "Good teaching is one-fourth preparation, three-fourths theatre" (Gail Godwin). Each page holds a cold-open mystery until the finale, and the finale reframes the answer. For revision, a folded 30-second answer sits at the top. A first picture shows the whole case before the detail. Each act ends with an open "Try it yourself first" problem and has at most 2 callout boxes. The 4 knowledge quadrants become stage devices: your questions are the act titles, and your blind spots are plot twists. Diagrams play step by step. Each hard part has a "Still unclear" ladder: picture, analogy, worked example, exact text.

`scripts/build.py check` finds broken links between the page markup and its data, and prints notes on the page structure. `build` then puts the shared style and engine around the page body.

## Measured results

| Test | Pages | Result |
|---|---|---|
| DNS, method A vs method B | 2 | Method B (story first, tension held to the end) chosen |
| Authorization models | 1 | Found that an act released the cold-open tension too early; rule added |
| Postgres WAL to Siphon | 2 | Found undefined words in diagrams and code; word audit and reading guides added |
| Communication protocols (umbrella) | 4 | Series and umbrella rules worked; the word audit caught 4 undefined words |

Columns: Test = the topic. Pages = pages built. Result = what the test changed or confirmed.

These are reviews by one reader (the author), not a measured study. `build.py` builds the protocol pages byte for byte the same as the hand-built versions.

## Install

```
claude plugin marketplace add ashishkkumar-dev/claude-skills
claude plugin install learning-notes@atease
```

Or copy this folder to `~/.claude/skills/`.

## Use

```
Make learning notes on how DNS finds my website.
```

## Tests

```
python -m pytest skills/learning-notes/tests
```

## Limits

- Facts with numbers come from Claude's knowledge unless the page says "measured". Check them for important work.
- The checker finds broken links and counts. It does not judge depth or the story. The expert test and your review do that.
- A PDF is a print of the page. The players and ladders do not move on paper.
