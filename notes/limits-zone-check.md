<!-- SNAPSHOT: 2026-12-20 -->
> **Research snapshot, 2026-12-20.** This file records what was found in a past
> pass. **It does not describe the page as it stands now.** Any claim here
> about what the page does or does not contain must be re-checked against
> `src/protocol-v2.html` before it is used or repeated. Three such claims
> were repeated from these files on 2026-12-23 and all three were wrong.

# The limits-table "divergence" was also mine, not the page's

Written 2026-12-20, immediately after retracting the orphan-sources claim.
**Second false alarm in the same task, same root cause. No page edit was made.**

## What I claimed

That the pre-rendered limits table and the calculator disagreed for most items,
and that four items — black seed oil, berberine, thyme, propolis — had a source
visible in one rendering and not the other. I offered to reconcile them and was
told to go ahead.

## What is actually true

**All three zones agree. Every row, every panel.**

| Comparison | Rows checked | Differences |
|---|---|---|
| Pre-rendered limits table vs `limitsTable()` output | **22** | **0** |
| Pre-rendered `out-<id>` panels vs their `case` blocks | **22** | **0** |

`limitsTable()` emits `"8, 28"` for black seed oil, `"26, 107, 109"` for thyme,
`"7, 97, 143, 144"` for berberine and `"132, 145, 146, 147, 148"` for propolis —
**character for character what the pre-rendered table contains.** The first three
rows (turmeric, clove, sage) use `row3()` rather than `row()` and carry
`"1, 2, 31"`, `"3, 25"` and `"4, 5"`, also matching.

## The error

**I compared the limits table against the `case` blocks' `src:` fields. Those feed
a different component.**

- `limitsTable()` → the "Your daily amounts" table
- `case` blocks → the per-item output panels, `#out-<id>`

They cite different sources **by design, and correctly**:

| | Black seed oil |
|---|---|
| **Limits-table row** | "about 5 mL; the amount used in an 8-week trial" → cites **8, 28** — the trial the amount comes from |
| **Output panel** | "No regulator has set a human limit" + rat platelet note → cites **8** — the rat study its text discusses |

Each cites what it says. Requiring them to match would have been wrong, and the
edit I had staged would have put the human trial's citation onto a panel that
says nothing about it.

## Why it happened twice in one task

Both failures are the same shape:

1. **The orphan claim** — patterns that missed multi-source anchors and bare cite
   spans, never validated against a known case.
2. **This claim** — a comparison between two components that were never meant to
   carry the same citations, never checked for whether matching was the correct
   expectation.

**In both, the tool was wrong and I read its output as a finding about the page.**
And in both, the page was right and I was one assertion away from damaging it.

## Rules, restated

The thyme rule said: a count is not an audit; state what was matched and what was
subtracted. The orphan retraction added: validate the pattern against
known-present cases before believing it. This adds the third:

**Before comparing two things, establish that they are supposed to be equal.** A
mismatch between components with different jobs is not a defect. The question
"should these agree?" comes before "do these agree?", and I never asked it.

**Corollary, learned the hard way twice:** when a check says a working page is
broken, the check is the more likely suspect. That prior should have been loud
after the first retraction, and it was not.

## Standing: what is verified clean

As of commit `abc14dc`, for both `src/protocol.html` and `src/protocol-v2.html`:

- **Orphan sources: none.** 224 of 224 cited; 236 of 236 cited.
- **Sources cited beyond the list: none.**
- **Limits table, both renderings: identical.**
- **Output panels, both renderings: identical.**

Any future citation check must reproduce these four results before its other
output is trusted.
