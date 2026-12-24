# Source 51 — Benencia & Courrèges 2000, eugenol vs herpes virus

**Open item 12, second card of the pass. Read 2026-12-23.**

**Citation.** Benencia F, Courrèges MC (2000). *In vitro and in vivo activity of
eugenol on human herpesvirus.* Phytotherapy Research 14(7):495–500.
PMID 11054837. `[abstract]` — abstract read at two independent hosts (the
publisher's record and the Universidad de Buenos Aires repository, which agree).
**Full text not reachable:** paywalled at the publisher; the UBA repository holds
the citation record only, stating the article is still to be added. PubMed itself
is not fetchable from here per the standing note.

## What the card says now

> "Eugenol slowed herpes virus in cell cultures and in mice."

Verified against the page 2026-12-23. That is the whole finding — no amount, no
size of effect, and **no route**. **[checked: 2026-12-23]**

## The route is the finding, and the card omits it

**The in-body test was an eye infection, treated by putting eugenol on the eye.**
The abstract's words are that topical application delayed the development of
herpesvirus-induced keratitis in the mouse model. Keratitis is inflammation of
the cornea.

So "in mice" is carrying a swallowed-sounding claim for a result that is
**topical, ocular, and about a virus that is not a gut organism**. This is the
same shape as sage's mouth-and-skin human evidence and pomegranate's rat thrush,
both of which the page states plainly on the card. **This card does not yet.**

**The per-target audit already had this** — it says the in-body result is topical
to the eye, not swallowed, and that the striking dish result is synergy with the
drug. **The audit was right and the card never caught up.** Reverse of the usual
direction, where the page is right and the notes are stale.

## What the abstract does give

- **In a dish, against both herpes types.** IC50 **25.6 µg/mL for HSV-1** and
  **16.2 µg/mL for HSV-2**; virucidal; no cytotoxicity at the concentrations
  tested, the maximum tested being 250 µg/mL.
- **Synergy with acyclovir.** Eugenol–acyclovir combinations inhibited replication
  synergistically in vitro. **An adjunct result, the same shape as garlic's and
  Ceylon cinnamon's *H. pylori* positives.** The abstract does not place acyclovir
  in the mouse experiment.

## What the paper withholds, listed per rule 10

For the mouse arm the abstract carries **no eugenol concentration, no application
frequency, no group sizes, no control treatment, no lesion scores, no days of
delay, no percentage and no survival figures.** The infection route is not spelled
out either, though keratitis means the eye.

**Rule 10's second limb therefore applies:** the card should print which of these
the paper withholds rather than stay silent.

## Rule 5 — the compound is not the herb

The material tested is **pure eugenol**, not clove bud and not the ¼ tsp of ground
clove the protocol uses. The card's wording already says eugenol, which is right.

## Two leads, neither carded

1. **A second mouse study, uncarded.** A review in Molecular Medicine Reports
   describes Bourne et al.: eugenol gave significantly fewer animals developing
   primary infection (p<0.05) and a significant fall in virus titre in those that
   did (p<0.005) — **but symptomatic infection in the infected animals was of
   comparable severity to controls.** `[secondary]` **Primary not opened, so not
   carded.** Worth a pass of its own; the negative half matters as much as the
   positive.
2. **A conflict between the audit and a source.** `per-target-audit.md` says pure
   eugenol exerted higher antiviral activity than the whole-bud extract. A
   publisher-hosted paper on *Eugenia caryophyllus* reports the opposite shape:
   the bud extract inhibited HSV-1(F), HSV-2(G), two HSV-1 isolates and four HSV-2
   isolates, while **only two HSV-1 isolates were inhibited by eugenol.**
   `[abstract]` Both could be true if eugenol is narrower but stronger where it
   works. **Unresolved — do not quote either version until the primaries are
   opened.**

## Not touched

**Clove's opening note is one of the three deliberate inferences** (eugenol grouped
with thymol and carvacrol, absorption untested in a living gut). Nothing here tests
that, so the note stands as written. A secondary review was found arguing eugenol
may not suit internal use because its antiviral action is partly virucidal — that
is a low-quality secondary source and an argument, not a test. `[secondary]`
**Left off; the inference is not to be upgraded.**

## A limitation of the new check, found here

`scripts-v2/check-thin-findings.py` scans a whole finding for figures. If this card
gains the dish IC50 numbers but the mouse arm stays figureless, the finding moves
to bucket A while **half of it is still thin**. The check cannot see that a finding
holds two studies. Worth tightening, or worth a rule that a finding carrying both a
dish and an animal result states figures for each.
