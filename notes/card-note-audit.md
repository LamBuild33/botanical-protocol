<!-- SNAPSHOT: 2026-12-23 -->
> **Research snapshot, 2026-12-23.** Records one audit pass. Re-check any claim here
> about the page against `src/protocol-v2.html` before repeating it.

# Card opening notes checked against their findings (2026-12-23)

Run after the sage note was found promising throat-spray germ evidence that was never
carded and never could be. **That is failure mode D on the page rather than in the
notes:** a summary drifting from the list beneath it. This pass checked every other
card for the same thing.

## Scope — smaller than expected

| | Count |
|---|---|
| Cards with findings but **no opening note** \u2014 cannot drift | **27** |
| Cards with **both** a note and findings \u2014 checked one by one | **14** |
| Notes with no findings beneath (3 section intros, 2 prose-only cards) | 5 |

**Most cards carry no summary to go stale.** Sage was one of a minority. This bounds
the problem: the drift surface is 14 cards, not 43.

## Found and fixed: cranberry

The note read *"Its evidence is for the urinary tract, H. pylori and dental plaque,
not for gut parasites, and all three run through one mechanism: it stops bacteria
sticking rather than killing them."*

The card carries **six** findings. Two are respiratory and belong to none of those
three domains:
- **Viruses \u00b7 Human** (Source 102) \u2014 45 adults, cranberry beverage for 10 weeks:
  fewer cold and flu symptoms, **but got sick just as often**.
- **Viruses \u00b7 Lab** (Source 103) \u2014 extract inactivated flu viruses in a dish.

And "all three run through one mechanism \u2014 it stops bacteria sticking" cannot describe
a flu virus finding at all.

**Less serious than sage's.** Sage's note promised evidence that does not exist;
cranberry's omitted evidence that does. **Incomplete, not false.** What made it worth
fixing is that the omitted finding carries a **Human** chip \u2014 the strongest tier on the
page \u2014 while its own text says people got sick just as often. **The card's most
visually weighty chip was for a symptom-only result the note did not acknowledge.**
Exactly the pattern spelled out for the sage throat sprays.

**Fix, no source change, counts unchanged at 275:** "evidence" \u2192 "evidence against
germs", and one sentence naming the colds finding and saying it sits outside the
anti-adhesion story because what changed was how people felt, not whether a germ took
hold. **Same treatment as the sage throat spray: name it and say why it is outside the
story, rather than leaving it unmentioned.**

## Recorded, not fixed: a second drift surface

**Eucalyptus oil's note** says *"The Giardia evidence is thinner than for items already
here (pomegranate peel, fennel, Ceylon cinnamon)."*

Nothing is wrong with it today. But it is **a claim about three other cards**, so it
goes stale if any of their evidence changes \u2014 and **pomegranate peel and Ceylon cinnamon
are both in the *Cryptosporidium* cluster** (handoff open item 10). It is the only
cross-card comparison on the page. **If that cluster is worked, re-read this note.**

## Checked and correct

- **Black pepper, sunflower lecithin, olive/coconut oil** \u2014 each says "no study at any
  level against the five targets"; each carries **zero germ chips**. Black pepper was
  separately verified against the page the same day.
- **Mastic gum** \u2014 "the two independent human studies\u2026 found no effect at all" matches
  its three Human bacteria chips.
- **Colloidal silver** \u2014 "no human study shows a benefit" is right: its only Human chip
  is Safety.
- **Ajwain** \u2014 "No human parasite trials were found"; the card has no Human chip.
- **Onion and coconut extract** \u2014 "No human studies and no safety data were found";
  chips are Parasites/Animal only.
- **Activated charcoal, *L. plantarum*** \u2014 consistent.
- **Sage** \u2014 corrected earlier the same day; now consistent.

### Cayenne looked like drift and is not

Its note describes "one weakly reported animal parasite study, and one animal test
against bacteria that came back negative", and the card shows **no germ chips at all**.
But the note is **explaining the absence**, which is what a "researched, removed" note
is for. **The opposite of sage's problem**, where the note promised presence. Noted so
a later pass does not "fix" a correct note.

## A near-miss in this pass's own method

The first extraction reported **asafoetida, long pepper and ajwain with identical chip
patterns**. Wrong: asafoetida and long pepper are **prose-only**, so the extraction
window ran past their cards and picked up ajwain's chips.

**What caught it was this repo's own handoff** \u2014 open item 8 already records those two
cards as prose-only. The data contradicted the note; the note was right. Trusting the
extraction would have meant reporting three cards as having matching evidence.

**Bound each card by the next `<h3>`, not by a fixed character window.** A card with no
`<ul>` has no closing bracket to stop at.

## Rule added to the handoff

Rule 5 in the notes-hygiene section now covers the page as well as the notes: **a
card's `<p class="note">` is a summary of the `<li>` findings beneath it, so adding a
finding to a card means re-reading that card's note.** The check script cannot catch
this one \u2014 it is the failure mode that has to live as a habit.
