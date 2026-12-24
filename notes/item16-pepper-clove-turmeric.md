# Item 16, first three: black pepper, clove, turmeric — researched 2026-12-24

## The premise was wrong: the chain is already built for two of the three

Item 16 assumed these spices were unanchored because the conversion from study dose to
spoonful was missing. **Grepped the page: the calculator already does that arithmetic
for turmeric and clove**, weight-by-weight, and the limits table shows the result as
"changes with your weight".

    tMax = (3   * W) / (3.0 * 0.05 * 1000)      turmeric
    cMax = (2.5 * W) / (2.1 * 0.15 * 1000)      clove
    sMax =  6       / (0.7 * 0.03 * 0.96 * 1000) sage

Decoded: **regulator limit x body weight, divided by (grams per teaspoon x compound
fraction x 1000)**. Exactly the cassia model, already generalised. **What is missing is
not the chain. It is that the chain is invisible and two of its constants are not
sourced.**

## The gram constants are sound

USDA FoodData Central is already **Source 26** on the page ("grams per teaspoon of
ground spices"), cited on the thyme row. Its figures match the calculator exactly:

| Spice | USDA, 1 tsp | Calculator uses |
|---|---|---|
| turmeric, ground | 3 g | 3.0 ✓ |
| cloves, ground | 2.1 g | 2.1 ✓ |
| black pepper, ground | **2.3 g** | *no calculation exists* |

**The primary could not be opened from here.** `fdc.nal.usda.gov` is a JavaScript
application and `api.nal.usda.gov` refused the request, so these are from several
independent mirrors that each cite USDA FDC (black pepper is FDC ID 170931). The
figures agree across all of them, and the two the page already uses match. **Flagged
rather than asserted: nobody has opened the USDA record itself.**

## The compound percentages do NOT match the page's own sources

| | Calculator assumes | Page's cited source says |
|---|---|---|
| curcumin in turmeric | **5%** | **3.14% average** (Source 2, Tayyem 2006) |
| eugenol in clove | **15%** | **9.4–14.7 g/100 g** (Source 25, Cortés-Rojas 2014) |

Both assumptions sit **above** the cited evidence. That is defensible and deliberate —
the page states "Maximums assume the strongest spice, so they stay safe whatever the
strength of your jar" — **but neither 5% nor 15% appears in any source entry.** A reader
who does the arithmetic from Source 2 gets a different answer from the one the page
shows, with nothing explaining the gap.

## What is actually in the cup, using the page's own cited figures

**Turmeric, 1 tsp = 3.0 g**
- at the cited 3.14%: **94 mg curcumin**  (the calculator's conservative 5%: 150 mg)
- EFSA ADI 3 mg/kg/day (Source 1) = 180 mg at 60 kg
- so 1 tsp is about **52% of the ADI at 60 kg** on the cited average, 83% on the
  conservative assumption. At 50 kg the conservative assumption reaches **100%**.

**Clove, ¼ tsp = 0.525 g**
- at the cited 9.4–14.7%: **49–77 mg eugenol**  (calculator's 15%: 79 mg)
- JECFA ADI 2.5 mg/kg/day (Source 3) = 150 mg at 60 kg
- so ¼ tsp is about **33–51% of the ADI at 60 kg**.

## Black pepper — the real gap, and the one with a problem in it

No calculation exists. Every ingredient for one is already cited:

- **2.3 g** per ½ tsp (USDA, Source 26 covers it)
- **piperine 40.09 mg/g average, range 29.57–54.23** (Source 254); Source 23 gives
  2–7% independently, which brackets the same figure
- → **½ tsp holds about 46 mg of piperine** (range 34–62 mg)

**The limit, read from the primary.** Source 6 is BfR's risk-assessment overview. Opened
it. It assesses **isolated (concentrated) piperine in food supplements** and recommends
**"Not to exceed intake of 2 mg of isolated Piperine per day as bolus dose via food
supplements"** — derived from a LOAEL of 10 mg/kg bw/day (spermatogenesis in rats,
reproductive and embryotoxic effects in mice), divided by 3 for LOAEL-to-NOAEL and by
100 for species and individual variation, times 70 kg. It also says **"it seems
advisable for pregnant women to abstain from the use of food supplements containing
isolated piperine."**

**So ½ tsp of black pepper carries roughly 23 times the amount BfR recommends as a
daily maximum — for isolated piperine in a supplement.**

**That comparison is not straightforward and must not be presented as if it were.**
BfR's figure is explicitly for **isolated piperine taken as a bolus in a supplement**.
The protocol's piperine arrives inside ground pepper, with food. BfR's assessment does
not cover that case, and ordinary culinary pepper use has never been assessed this way.
**The honest output states the amount and states what BfR's figure does and does not
cover — it does not call ½ tsp unsafe, and it does not wave the gap away either.**

### A smaller defect in Source 6's entry

The entry reads *"EFSA rat NOAEL 5 mg/kg/day."* The BfR document says EFSA considered a
NOAEL of **5 mg/kg bw/day** for piperine as a flavouring and **does not name the
species** for that value. The rat (and mouse) attribution belongs to the **LOAEL of
10 mg/kg**, not the NOAEL. **The word "rat" in that entry is not supported by the
document it links to.**

## Nothing proposed for the page yet

Findings only. Three decisions belong to the user:
1. whether to show what is in the cup alongside the existing maximum, and in which words
2. whether to source or change the unsourced 5% and 15% assumptions
3. how to present black pepper's 23x gap without either alarming or dismissing

---

## APPLIED 2026-12-24

**The user's ruling:** *"23x in black pepper is an inference and not fact here."*
Correct, and the page now says so in those terms. **The page never states the
multiple.** It states the two measured numbers and labels the comparison as the page's
own.

**Turmeric row** — added: a teaspoon is about 3 g, holding roughly 94 mg of curcumin at
the 3.14% measured in pure turmeric powder, and the maximum assumes a stronger 5% "so
it holds whatever your jar turns out to contain". Cite `1, 2, 31, 239` → `1, 2, 26, 31, 239`.

**Clove row** — added: a quarter teaspoon is about 0.5 g, holding roughly 49 to 77 mg of
eugenol at the measured 9.4 to 14.7%, with the same note that the maximum assumes 15%.
Cite `3, 25` → `3, 25, 26`.

**Black pepper row** — added the amount as fact (about 1.2 g, roughly 46 mg of
piperine), BfR's 2 mg advice with the scope it was set for (concentrated piperine
swallowed on its own as a supplement) and its pregnancy advice, then: *"Nobody has
assessed piperine eaten inside ground pepper this way, so setting your half teaspoon
against that figure is a comparison this page is drawing, not a finding from any
study."* Cite `6, 239` → `6, 23, 26, 239, 254`.

**Source 6 entry rewritten.** "EFSA rat NOAEL 5 mg/kg/day" dropped the unsupported
"rat" and gained the number that was actually usable: the full derivation and the 2 mg
recommendation, read from the primary.

**The unsourced 5% and 15% were kept, not changed.** Lowering them to the cited
averages would *raise* both maximums, which is a safety-relevant change and not one to
make unilaterally. They are now described on the page as deliberate over-estimates,
which is the honest fix and leaves every number a reader relies on untouched.

### The gate earned its keep on the first real edit

It failed the first run: zone `tail` changed `+888` chars, unnamed. **Not a defect —
the calculator's JavaScript sits after the sources `</ol>`, so it falls in `tail`, and
my zone naming was wrong.** Diffed the zone to confirm: exactly the three `row()` lines
and nothing else.

**Worth knowing for every future limits-table edit:** the table is generated by
`row()` / `row3()` calls in the **tail** zone and baked into **baked:limits**. So the
correct gate call is

    python3 scripts-v2/gate.py check tail sources baked:limits

An edit to the limits table that reports `cards` has misunderstood where it is editing.
