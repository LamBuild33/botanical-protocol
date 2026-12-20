# v2 — the settled lineup and what v2 is

Recorded 2026-12-20. **The user's decisions, after going through the groupings
item by item.**

## What v2 is

**A separate, updated version standing alongside the original — not a
replacement.** `src/protocol-v2.html`, built by copying `src/protocol.html` at its
current verified state so the calculator, styling and all 224 sources carry over
rather than being rebuilt.

**The original stays live and untouched. `main` remains at 9cb3119.**

## Structure

**The routine mirrors the original.** Grouping by evidence would break the one
thing the routine section is for — telling someone what to take, in what order,
with or without food. **The user's reasoning, and it is right: the two sections
answer different questions and deserve different orders.**

**The research section groups by evidence.** That is where a reader has come to
check the claims, so that is where the grouping earns its keep. **The research
intro must state what the groups mean**, or the order reads as arbitrary.

## The groups, corrected

Going through them item by item overturned two of my own labels. **The audit's own
tier tables contradicted them.**

| Group | Items |
|---|---|
| **Human evidence, swallowed, in the gut** | *S. boulardii*, berberine, papaya seeds, pumpkin seeds |
| **Animal evidence, swallowed, in the gut** | garlic, pomegranate peel, fennel, sage, thyme, clove, olive leaf, ginger, black seed oil |
| **Evidence by another route** | propolis, Ceylon cinnamon, oregano oil, peppermint oil |
| **There for absorption, not germs** | black pepper, sunflower lecithin, the oil |
| **Human evidence, but not against germs** | turmeric |

**Two corrections worth keeping:**

**"Thin" was wrong for four of five.** Propolis has **human evidence on all five
targets**; Ceylon cinnamon has human bacteria and fungi evidence; oregano is
**under-chipped by the page's own audit**; peppermint has a verified oral gut
result at P < 0.001. **They are route-limited, not evidence-poor** — skin, mouth,
injection, rumen. Only cayenne was genuinely thin.

**"Kept for non-germ human evidence" was not a coherent group.** Ginger and black
seed both have animal gut evidence and move up. Garlic has human data on all five
targets and the strongest animal gut result on the page. **Turmeric ends up alone:
one human germ test that was negative, a blood-stage malaria result, and second
place in the one gut study it shares with ginger. The headline ingredient has the
thinnest germ case of the four.**

## Removed

- ***L. plantarum*** — for the strain the page recommends (299v) the randomised
  evidence is **null** and the positive evidence observational; its best results
  are from a **different strain in combination**. **Not replaced.** *S. boulardii*
  stands alone.
- **Cayenne** — **zero human evidence on any of the five targets**, one weakly
  reported swallowed parasite study, **one in-vivo antibacterial negative**, and
  animal-only blood-sugar work. The thinnest item on the page.

## Added

- **Cranberry** — moves from "researched, removed" back into the lineup. Largest
  human base of any candidate: UTI across 50 trials and 8,857 people, *H. pylori*
  suppression in a 522-person double-blind RCT, randomised dental-plaque trials.
  **One mechanism — anti-adhesion, not killing — behind all three.** Supports a
  Biofilm chip as well as Bacteria.
- **Mastic gum** — **92.2% against 63.3% eradication in 360 patients**, with both
  caveats printed: a second non-significant pilot, and **both trials added it to
  antibiotics**, so nothing shows it works alone.

## Notes, not in the lineup

***L. reuteri*** joins the existing six "researched, not added" cards. **Its case
is genuine — the largest single-strain human base against *H. pylori*, with a
documented drop in bacterial load — and the reason for leaving it out must be
stated plainly: the page already aims five other items at *H. pylori*.** Good
evidence, wrong gap. **Needs its own verification before a card is written.**

**LGG was considered and rejected.** Its meta-analyses are positive across 15 RCTs
and ~3,800 children, **but the effect is about one day less diarrhoea in children
already ill**, the ESPGHAN grade is **low certainty / weak recommendation**, the
tested course is **5–7 days during illness** rather than a standing daily capsule,
and **the largest single trial — 816 children — found no benefit.** *Recorded
plainly: I recommended LGG on "breadth across targets" while that 816-child
negative was already in my own notes. The user rejected it on the corrected
evidence.*

## Carried over from the work already done

Every page edit already made and verified comes with the copy: the seven dose and
preparation disclosures, the turmeric lead sourcing note and caution with sources
219–222, Baumgartner as 224 with its diagnostic-not-therapeutic limit, the
pomegranate Bacteria card and Mayyas as 223, the Source 61 correction crediting
ginger and restoring "dichloromethane" to the title, the GI-bleeding line closing
the Source 21 orphan, and consistent italics across the research findings.

## Open

- **Each removal touches five zones** — static HTML, `pre:limits`, `pre:list`,
  `pre:serving` and the calculator JavaScript — and the pre-rendered copies must
  match what the script regenerates or they diverge on first interaction.
- **Cranberry and mastic gum need dose, duration and caution rows**, not just
  research cards.
- **Whether turmeric keeps weight-based dosing** should be decided rather than
  inherited: it is the dose where the lead question bites.
- **Group labels are the user's call.** Proposed above are plain descriptions
  rather than verdicts.
- **The ingredient photo will be replaced, and cayenne will not be in the new
  one.** *(User, 2026-12-20.)* Until then its **alt text correctly still names
  cayenne**, because alt text describes the image rather than the protocol. **When
  the photo is swapped, the alt text must be rewritten to match it** — and checked
  against the lineup at that time, since *L. plantarum* and anything else removed
  will also need to come out of it. **Easy to miss: the alt text is the only place
  a removed item can linger without showing up in a source or chip count.**
- **Removals keep their cards.** *(User confirmed 2026-12-20.)* The
  "researched, removed" pattern is the house style for anything taken out, so it
  can be put back. It also happens to be what protects the positional source
  numbering, so the two reasons agree.
