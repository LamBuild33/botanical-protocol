# Menthol absorption — chased 2026-12-24 to settle the peppermint note

**Why:** the note's sentence *"Menthol is absorbed quickly from the upper gut like
thymol and carvacrol"* cites Sources 308 and 309. **308 does not mention menthol in
either half** (read in full), and 309 is the IBS review used only for delivery form.
**The sentence had no source on the page.**

## What the evidence says

**Regulator, best single source.** EMA assessment report on *Mentha x piperita* L.,
folium and aetheroleum (revision 1, 2020): *"Menthol and other terpene constituents of
peppermint oil are fat soluble and rapidly absorbed at the proximal small intestinal
tract."* The major biliary metabolite is **menthol glucuronide, which undergoes
enterohepatic circulation**. EMA's own verdict: **"The studies on the pharmacokinetics
and bioavailability are few and contradictory."** `[primary — regulator]`

**Supporting, consistent across independent sources:**

- A phase I human study: menthol *"is rapidly absorbed from the small intestine when
  taken orally"*, tmax 1.7 h from a non-enteric-coated capsule, **about 65% excreted in
  urine as menthol glucuronide**. `[secondary]`
- A 2020 physiology review: glucuronidation is *"quick enough to maintain menthol at
  low (or undetectable) levels in venous blood"*. `[secondary]`
- A workplace-exposure assessment: **only menthol glucuronide could be measured in
  plasma or urine**, and oral absorption of menthol has been reported anywhere from
  **10% to 90%**. `[secondary]`
- An earlier EMA report notes **ileostomy studies suggesting part of the absorption
  happens in the distal small intestine** — so "upper gut" overstates it.

## What was wrong with the card

1. **Site.** Menthol is absorbed from the **small intestine**, with evidence that part
   happens further down. Thymol and carvacrol are absorbed in the **stomach and
   proximal small intestine**. **Lumping menthol with them put it higher in the gut
   than the evidence supports** — which matters, because the whole point of the note is
   where the oil is released.
2. **Source.** The claim was attached to a paper that does not discuss menthol.

**What was right:** the fate. Free menthol does not survive into the blood in
meaningful amounts; what circulates is the glucuronide. **Same pattern as thymol, for
the same reason.**

## New source to append at the end — 312

EMA assessment report on *Mentha x piperita* L., folium and aetheroleum (revision 1):
`https://www.ema.europa.eu/en/documents/herbal-report/assessment-report-mentha-x-piperita-l-folium-and-aetheroleum-revision-1_en.pdf`

**Source 308 should be dropped from the peppermint note's citation** — once the menthol
sentence is sourced properly, 308 supports nothing else in that note. It stays cited by
the clove and oregano notes, so it does not become uncited.

---

## APPLIED 2026-12-24

Peppermint note now reads: *"Menthol is fat-soluble and rapidly absorbed from the
small intestine — not as high up as thymol and carvacrol — and what circulates
afterwards is menthol glucuronide rather than menthol itself. Europe's medicines agency,
reviewing the evidence, calls the pharmacokinetic studies few and contradictory."*

Closing sentence widened: *"reach gut germs"* → *"reach germs anywhere in the body"*.
Citation `Sources 308, 309` → `Sources 309, 312`. Source 312 appended; label 311 → 312.

**Source 308 is still cited twice** (clove and oregano), so dropping it here orphaned
nothing.

### Trap hit on the first attempt — worth a rule

The first insert anchored on the **link of the last source entry** and placed the new
`<li>` after the next `</li>`. **It landed inside the `<!--pre:serving-->` baked block
instead of the sources list**, and `prerender.js` — which writes its baked output back
into `src/protocol-v2.html` — then re-emitted the stray `<li>` **once per serving item**.
Reverted with `git checkout` and redone.

**I cannot fully explain why that anchor resolved where it did**; on the reverted file
the same anchor string resolves correctly and appears exactly once. So the rule below is
written around what is certain, not around the cause.

**What is certain:** `scripts-v2/prerender.js` rewrites `src/protocol-v2.html` on every
build, baking `list`, `summary`, `limits` and `serving` into it. **Anything inserted into
a baked block gets multiplied by the next build.** A build on an unedited tree is clean
(verified), so the build itself is not the problem — placement is.
