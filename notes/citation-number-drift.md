# 18 card citations print the wrong source number — found 2026-12-23

**Found while opening Source 49 for open item 12.** The garlic Biofilm caution cites
**Source 285**, but entry 285 in the list is a pomegranate paper. Pulling that thread
exposed a systematic defect.

**Status: pre-existing and live.** Identical at `b7fd90d` (before this session's page
work) and on `origin/main`, which is what readers see. Absent at the v2 fork point
`40491cd`. **Not introduced by the thyme or clove edits** — those changed finding text
only, never a source number. **[checked: 2026-12-23]**

## The defect

**The hyperlinks are right. The printed numbers are wrong.** Of 19 citations in the
274–291 range, **16 link to the entry two places earlier than the number they print**,
one is correct, and two are wrong by a wider margin.

A reader who clicks gets the right paper. A reader who reads the number and looks it
up in the Sources list — and **every check and every future session that works by
number** — gets a different paper.

## Root cause: two papers were listed twice

| Entries | The same paper, listed twice |
|---|---|
| **159 and 280** | Garlic compared with pomegranate in mice with *Cryptosporidium* |
| **275 and 288** | *Nigella sativa* and *Zingiber officinale* versus nitazoxanide |

The Sources `<ol>` is numbered by position. **Each duplicate inserted mid-list pushed
every later entry down by one**, so citations written before the insertion now name a
number two too high. Traced in the history: at `428b1e9` entry 274 was the Ghandehari
meta-analysis and the sage card cited 274 correctly; at `1dca10f` a new entry was
placed at 274, pushing Ghandehari to 275 while the card still said 274; the ginger
pass at `a50e8b5` repeated it, making the offset two.

**The repo's standing rule is "append new sources at the end; never delete one",
because deletion renumbers.** *Inserting* renumbers in exactly the same way, and the
rule does not say so. **That is the hole.**

## Why nothing caught it

The citation-integrity check asks two questions: is every number from 1 to N cited,
and does any citation exceed N. **Both answers stay correct under this defect** — the
numbers are all present and in range, only the mapping is wrong. Nothing compared a
citation's own link against the entry it names.

## The 18 corrections

Fifteen are −2. Three are not, and they are the ones a blanket −2 would have got wrong:

| Prints | Should print | Why |
|---|---|---|
| 274 | **291** | sage's Ghandehari meta-analysis, pushed to the end |
| 275 | **290** | sage's Abouelsoued, pushed to the end |
| 277 | **288** | ginger's counterweight — the duplicated *Nigella* paper |
| 290 | **288** | black seed's 1.25 g/kg result — the same duplicated paper |
| 276, 278–289, 291 | **−2** | the plain offset |

**Cinnamon's Source 290 is correct and must not be touched.** Its link and its number
both resolve to entry 290.

## Consequences of fixing it

- **Source 275 becomes uncited**, because it is the duplicate of 288 and nothing will
  name it. That is the duplicate's fault, not the fix's. **Leave both entries in
  place** — removing one would renumber everything after it, which is the forbidden
  operation and the cause of this defect.
- No other source loses its citation. Checked.
- **The limits table, the output panels and the calculator cite nothing in 274–291**,
  so the fix touches research-card anchors only. Checked.

## Proposed, not done

1. **Change the 18 printed numbers.** Touch no `href`, no list entry, no finding text.
2. **A new check** that compares every citation's link with the link of the entry it
   names. That is the test that finds this class of defect; a count never will.
3. **A new failure mode and rule** for the hygiene table: inserting a source mid-list
   renumbers every later citation exactly as deleting one does, so a new source is
   appended at the end and an existing paper is cited by its existing number rather
   than entered again.
