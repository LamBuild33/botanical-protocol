# Audit-quality sweep — does any other item have the thyme defect?

Written 2026-12-20, prompted by `thyme-source-count-correction.md`. **Answer: no.
The defect class was the three items already found, and all three are closed.**

## Two tests run

**Test 1 — structural.** For all 23 items, flag any target with a non-zero Human
or Animal count in its tier table but **no subsection listing the studies**.
**20 flags across 15 items.**

**Test 2 — the one that actually matters.** Parse `src/protocol.html` and count
the page's own research cards per item per target by chip type, then compare with
each audit tier table. **This tests the thyme error directly, because thyme's real
problem was a count that no list stood behind.** **43 research cards parsed.**

## Test 1 over-flags, and the reason is worth recording

**Most flags are not defects. Two legitimate patterns produce them:**

1. **Organised by argument, not by target.** Garlic flagged on four targets —
   bacteria, fungi, viruses, biofilms — but its nulls are all discussed under
   *"The mechanism that explains the negatives."* **Cochrane's cold result, the
   cystic fibrosis *Pseudomonas* negative and the allicin bioavailability finding
   are the content**, gathered where they make sense rather than split across four
   headings. *S. boulardii* and turmeric are the same.
2. **The audit checked the page's cards instead of relisting them.** Pumpkin seeds
   has **zero URLs in 1,321 words** — because its section is
   **"### The animal cards, checked"**, working through sources the page already
   carries with its own links. Black seed oil likewise
   (**"### The other cards, checked"**). **Zero URLs is correct there, not thin.**

**So a missing heading is not evidence of missing work.** Recording this so the
test is not re-run as if it were.

## Test 2 — the counts check out

**Every audit tier table agrees with the page's cards wherever both exist**, and
**where the audit found more than the page cards, it says so explicitly.**

| Item | Page cards | Audit table | |
|---|---|---|---|
| Thyme (thymol) | Parasites 0/**2**/0, Bacteria 0/**1**/0 | A=2 swallowed; Bacteria A=1 swallowed | **match** |
| Peppermint oil | Parasites 0/**4**/1 | A=4 | **match** |
| Olive leaf | Parasites 0/**3**/1 | A=3 | **match** |
| Pomegranate peel | Parasites **1**/**4**/1 | H=1 unverifiable, A=4 oral | **match** |
| Pumpkin seeds | Parasites **1**/**3**/0 | H=1, A=3 (one negative) | **match** |
| Papaya seeds | Parasites **2**/**1**/0 | H=2 trials, A=rats | **match** |
| *L. plantarum* | Viruses **2**/0/0, Bacteria **2**/**1**/0 | H=2; H=2, A=mice | **match** |
| Ceylon cinnamon | Parasites 0/**4**/2 | **A=5 (4 on page + 1 new)** | **match, stated** |
| Fennel | Parasites 0/**1**/3 | **A=3 (2 swallowed, 1 injected)** | audit found more |
| Garlic | Parasites 0/**1**/0 | **H=1 positive + 1 null**, A=gerbils, hamsters | audit found more |

**No miscount anywhere.**

## So what thyme's error actually was

**Not a counting error.** The audit counted thyme's parasite cards correctly at
two, and its bacteria card correctly at one. **Three things went wrong, in
sequence:**

1. **The audit counted without naming.** The tier table said *"A=2, swallowed"* and
   **no study list stood beneath it.**
2. **A downstream file then misread that table.** `animal-gut-ranking.md` claimed
   thyme's animal gut evidence *"rests on Source 112 alone"* — **ignoring the two
   parasite cards the audit had itself counted.** Source 112 is the **Bacteria**
   card; the two parasite cards are separate. **I misread my own tally.**
3. **Attia 2015 was then "discovered"** as a new lead, when it was one of the two
   studies already counted and already carded by the page as Source 110.

**The lesson is narrower and more specific than "audits miss things": a count with
no names beneath it is a count you will later misread.** The three items where no
list exists are exactly the three that produced errors.

## The three, and their status

| Item | Count with no list | Status |
|---|---|---|
| **Thyme** | Parasites, 2 | **Closed 2026-12-20** — both named, Attia read in full |
| **Peppermint oil** | Parasites, 4 | **Closed 2026-12-19** — all four verified |
| **Olive leaf extract** | Parasites, 3 | **Closed 2026-12-19** — all three verified |

**All three closed. No fourth item has this defect.**

## One useful thing the card parse turned up

**The page carries six "researched, not added" or "researched, removed" cards** —
**Ajwain, Eucalyptus oil, Onion and coconut extract, Colloidal silver, Activated
charcoal, and Cranberry juice.** Each shows the evidence that led to the
exclusion.

**This is a credibility feature and should survive any trim.** A page that
publishes what it rejected, with the figures, is making a harder claim about its
own method than one that shows only what it kept. **Three of this project's own
findings came out of those cards** — including the thymol-overlap acknowledgement
on the ajwain card, which corrected a claim in these notes.

*Also noted: olive leaf's card does carry a Human chip — for **blood pressure**,
not a germ target.*

## Still open

- **Source 111 (Kara et al. 2023, *Cryptosporidium* in rats, oral)** — named and
  carded by the page, **primary still unread**, no figures on the card.
