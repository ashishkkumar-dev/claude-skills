# paper-explainer

Explains one research paper well enough that you can explain it, critique it, and rebuild its core idea. The answer is in chat: a TL;DR, a concept map in Mermaid, deep dives on the new ideas with toy examples and code, the evidence, a critical review, a rebuild plan and 5 check questions.

## The problem

Most of a paper is prior work. A reader spends the same time on every section and misses the 1 or 2 new ideas. Symbols and tensor shapes appear without definitions, and claims mix with the reader's guesses.

## How it works

- **Find the delta:** most of the effort goes to the new ideas.
- **Intuition first**, then the equation, then a toy example with real numbers, then code of at most 30 lines.
- **Tags** separate facts from guesses: [Paper §3.2], [Inference], [Background]. A detail that the paper does not give is "Not stated in the paper."
- **A critical review:** weak baselines, missing ablations, a single seed, unequal compute.

## Measured results

None yet. This skill has no scripts and no tests.

## Install

```
claude plugin marketplace add ashishkkumar-dev/claude-skills
claude plugin install paper-explainer@atease
```

Or copy this folder to `~/.claude/skills/`.

## Use

```
Explain this paper: https://arxiv.org/abs/1706.03762
```

## Limits

- It needs the paper: a PDF, a link that Claude can read, or the text. It does not guess a paper from its title.
- The answer is chat text, not an HTML page. For an HTML learning page on a topic, use learning-notes.
- The "Reader" section describes one reader. Edit it for another reader.
