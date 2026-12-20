# Three orphan sources my integrity check missed

Found 2026-12-20, while verifying the mastic gum card.

## What I reported before

`notes/citation-integrity-check.md` recorded **218 entries, 1 orphan (Source 21),
no misdirected citations**, and after commit `851b6c9` I reported **"Orphans:
NONE — the last orphan is closed."**

**That was wrong.** Three sources are cited nowhere, and were orphaned before any
v2 edit.

## The three

| # | Entry | What it is |
|---|---|---|
| **28** | Fallah Huseini et al. (2013), *Phytotherapy Research* | 2.5 mL black seed oil twice daily, 8 weeks, 70 healthy adults |
| **97** | Solaray Berberine 500 mg product label | 500 mg berberine HCl from Indian barberry root per capsule |
| **109** | JECFA (WHO/FAO) thymol evaluation | no safety concern at current intake levels as a flavouring |

**Verified orphaned by exhaustive search:** every `Source N` anchor, every
`class="cite">Sources …` span, every `src: "…"` field in the calculator
JavaScript, and every occurrence of the word "Source" followed by digits anywhere
in the file. None of the three appears in any of them.

**Present in `src/protocol.html` as well as `src/protocol-v2.html`**, with the
same three numbers, so removing cayenne and *L. plantarum* did not cause this.

## Why my earlier check missed them

The earlier check must have counted something as a citation that is not one —
most likely the sources list's own `<li>` positions, which would make every
entry look cited by construction. **A check that cannot fail does not verify
anything.** The check that found these counts citations only from the three
places citations actually live, then subtracts.

## This is the fifth error of the same class

The others: the invented comparator rule, the garlic "failure", the LGG pitch
against my own notes, the four thyme source-count errors, and the mastic
recommendation itself. **All five were caught by checking a claim against its
underlying data rather than against my own earlier summary of it.**

Standing note already recorded for thyme applies here too, restated for
citations: **a count is not an audit. State what was matched and what was
subtracted, or the number means nothing.**

## Not fixed — this is a decision, not a defect to patch

Each orphan has two possible resolutions and they are not equivalent:

- **Cite it** where it belongs. Source 28 is a human safety study for black seed
  oil at a stated dose and duration, which the black seed material could use.
  Source 109 is an official body on thymol, which Rule 6 prefers over reviews.
  Source 97 is a product label, which the page uses for shopping amounts.
- **Remove it**, which **renumbers every later citation**, including the 59
  source numbers that live inside the calculator JavaScript.

**Citing is almost certainly right for all three** — they are the kinds of source
the page wants, they are simply unattached. But where each line goes is a page
edit, so it waits for a decision.
