<!-- SNAPSHOT: 2026-12-18 -->
> **Research snapshot, 2026-12-18.** This file records what was found in a past
> pass. **It does not describe the page as it stands now.** Any claim here
> about what the page does or does not contain must be re-checked against
> `src/protocol-v2.html` before it is used or repeated. Three such claims
> were repeated from these files on 2026-12-23 and all three were wrong.
> (Dated by content, not by git: corrections applied on 2026-12-23/24 touched
> this file without making its research current.)

# Research handoff — deep audit of items against the five targets

Written 2026-12-18. Read this first if you are picking up the research work.

The goal: go through each item and record, in depth, what was actually tested
against parasites, bacteria, fungi, viruses and biofilms — animal and human
studies separately, lab work marked as lab. Then come back to the user to
settle which items stay on the page.

## Next step, as the user set it on 2026-12-18

Continue the per-target procedure below to get more depth on the items already
on the page — what each was actually tested against for parasites, bacteria,
fungi, viruses and biofilms. Work the suggested order, one item at a time, and
report each item's findings before starting the next. The finalizing of which
items stay on the repo page happens back in the original chat, not here, so do
not add, remove or reorder items on the page during this research pass.

## Rules the user set (follow these)

- Follow the existing protocol. Do not offer medical solutions.
- A new product is **verified, then discussed for approval, then added**. Never
  add first.
- Research thoroughly. Animal studies count as meaningful evidence.
- Show safety from human evidence where it exists.
- Plain language, bite-sized, spell out any jargon.
- One task at a time. Do not prepare several at once.
- Claude Code runs with opusplan. This chat interface runs as Sonnet 5.
- Python modules go in a notebook cell that writes the file, never as a `.py`
  download.

## The procedure

For one item at a time:

1. Search each target separately: parasites, bacteria, fungi, viruses,
   biofilms. A combined query returns shallow results for all five.
2. For every study found, record: the species tested (human, mouse, rat, goat,
   pig, lab dish), whether it worked, the dose, and the route (swallowed,
   injected, on the skin).
3. Mark negative results too. A failed animal study counts.
4. Check the plant species name matches. Related species do not transfer. For
   example, evidence for *Artemisia annua* is not evidence for *A. absinthium*.
5. An isolated compound is not the whole herb. Say so when that is the finding.
6. Check safety separately, and prefer official limits (EMA, EFSA, FDA) over
   review articles.
7. Produce a list of studies, not a bare count.

**Time frame: all years, no cutoff.** These plants have few studies, so a
cutoff drops useful ones, and older animal work still counts. Start with the
last 5–10 years and follow their reference lists back.

**PubMed note:** direct `eutils` API calls are blocked in the chat session
(URL allowlist). So a real database count is not available there — use web
search and say plainly that the result is a search-based list, not a count.
Do not state a count as if it came from the database.

## Evidence tiers (the page's own wording)

| Chip | Means |
|---|---|
| `chip ok` → "Human" | A human study exists |
| `chip near` → "Animal" | Animal study only |
| `chip none` → "Lab" or "No human study" | Dish or test-tube only |

Current page totals: 59 Human, 67 Animal, 57 Lab.

## Item audit status

23 items are on the draft. The page already carries evidence chips for each,
from the earlier pass. The deep per-target audit described above has been done
for wormwood only.

In the cup: turmeric, black pepper, cayenne, ginger, clove, Ceylon cinnamon,
sage, thyme, fennel, sunflower lecithin, oil, black seed oil, olive leaf
extract, peppermint oil, garlic.
Right after the drink: berberine, oregano oil, propolis, papaya seeds,
pomegranate peel.
With lunch: S. boulardii, L. plantarum, pumpkin seeds.

Suggested order for the deep audit, weakest evidence first, since those are the
items most likely to come off the page: fennel, sage, cayenne, black pepper,
sunflower lecithin, Ceylon cinnamon, clove, peppermint oil, olive leaf extract,
thyme, then the rest.

## Wormwood — audit complete, decision pending

*Artemisia absinthium* (common wormwood). Not on the page and never was.
Earlier session notes say it was skipped for safety; that reason is not
recorded anywhere in the page source.

| Target | Animal | Human | Tier |
|---|---|---|---|
| Parasites | 8, mixed | 0 | 2 at best |
| Bacteria | 0 confirmed | 0 | 3 (lab only) |
| Fungi | 0 confirmed | 0 | 3 (lab only) |
| Viruses | 0 | 0 | 3 (lab only) |
| Biofilms | 0 | 0 | none |

Parasite studies found:

- Mice, dwarf tapeworm: egg counts and worm burden down at 400 and 800 mg/kg.
  Positive. https://pubmed.ncbi.nlm.nih.gov/28606189/
- Mice, malaria (*P. berghei*): 200 mg/kg for 4 days cut parasites 94%. The
  authors could not detect artemisinin in the plant.
  https://pubmed.ncbi.nlm.nih.gov/20480374/
- Mice, cutaneous leishmaniasis: essential oil in nanoparticles, injected into
  the lesion, cut infection about 50%. Injected, not swallowed.
  https://doi.org/10.3390/medicines4020038
- Rats, Trichinella worm: methanol extract. Seen in a review only, not verified.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7570121/
- Mice, Cryptosporidium: wormwood plus turmeric in nanoparticles, not wormwood
  alone. https://journals.ekb.eg/article_373539_a86e7180231bacb9745e8c1bc5f368d8.pdf
- Goats, gut worms: 600 mg/kg gave about 1.6% egg reduction at day 15, against
  91% for albendazole. Negative.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12665296/
- Lambs, Haemonchus: treated and untreated egg counts did not differ, although
  it killed the eggs in the dish. Negative.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7070545
- Pigs, gut parasites with garlic: authors say the minimum effective dose is
  still to be established. Result not read.
  https://hal.inrae.fr/hal-04566646/document

Bacteria, fungi and viruses, lab only:

- Bacteria: essential oil clear zones only 9–11 mm against *S. aureus*,
  Listeria and *E. coli*; lowest effective concentrations 7.3 and 10.4 mg/mL,
  which is high. https://agris.fao.org/search/en/records/65de16797c7033e84be9bd1d
- Bacteria and fungi: herb ethanol extract stopped bacteria at 0.25–4 mg/mL and
  Candida species at 0.5–1 mg/mL.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8324356
- Fungi: isolated arborescin stopped *Candida glabrata* at 83 µg/mL. A single
  compound, not the herb.
  https://doaj.org/article/e1f3307cbf784b7e8f0c369705152940
- Viruses: crude leaf extract, best activity against influenza A/Sydney/5/97 in
  an enzyme-blocking test, not live virus in cells or animals.
  https://revistaschilenas.uchile.cl/handle/2250/181923
- One review mentions a significant antibacterial effect from topical
  application in rats. Not verified, so not counted.
  https://www.mdpi.com/2413-4155/7/4/186
- Biofilm: nothing found for *A. absinthium*. Biofilm findings in the
  literature are for other *Artemisia* species.

Human trials exist but are not about germs: Crohn's disease, 40 patients,
1.5 g/day of a herbal blend for 10 weeks. Shows people have taken it for weeks.
Side-effect results not yet read. https://pubmed.ncbi.nlm.nih.gov/17240130/

Safety:

- **CORRECTED 2026-12-23 — this figure is superseded.** It read "EU limit for
  wormwood herb: 3 mg thujone per person per day", citing the link below, which
  **says 6 mg**. 3 mg was wormwood's pre-2012 case-by-case limit; the current
  monograph says "The daily exposure has to be below 6.0 mg." See
  `notes/thujone-limit-verification.md`.
  https://www.ema.europa.eu/en/documents/scientific-guideline/public-statement-use-herbal-medicinal-products-containing-thujone-revision-1_en.pdf
- Stricter per-weight figure in one review: 10 µg/kg body weight per day, with a
  safety factor of 500. About 0.7 mg/day at 70 kg (that is our arithmetic, not
  the source's). https://pmc.ncbi.nlm.nih.gov/articles/PMC1475830/table/T3
- Thujone's main acute toxic sign is convulsions. Reviewers note human
  dose-effect data is missing. https://pubmed.ncbi.nlm.nih.gov/23201408/
- EU use: adults only, temporary appetite loss or mild stomach upset, see a
  doctor past 2 weeks. https://www.ema.europa.eu/ro/medicines/herbal/absinthii-herba
- Sage is already on the page and supplies thujone, so the two share one daily
  thujone budget.

**Recommendation given to the user:** a "researched, not added" card, not a
protocol item. The user has not yet said yes or no. Do not add it either way
without their word.

### The user's own tincture

They have a wormwood tincture, cane sugar alcohol 56–76%, 395 mg per 0.45 mL
serving (assumed to be dried-herb equivalent — not yet confirmed).

Estimated thujone per serving, from oil yield 0.35–1.3% of herb and thujone
0–90% of the oil:

| Thujone share of oil | Low yield (1.4 mg oil) | High yield (5.1 mg oil) |
|---|---|---|
| 20% | 0.3 mg | 1.0 mg |
| 50% | 0.7 mg | 2.6 mg |
| 90% | 1.2 mg | 4.6 mg |

Typical case lands at 0.3–2.6 mg per serving, so one serving can use most of
the weight-based limit and a few servings can pass the EU cap. No dose was
given, and none should be without a lab test of the product. Sources:
https://www.fao.org/4/x5043E/x5043E0j.htm and
https://www.sigmaaldrich.com/AT/en/tech-docs/paper/248280 and
https://ojs.openagrar.de/index.php/JKA/article/view/11046/10062

## Decisions already locked

Removed from the protocol, kept as note cards, restorable from
`notes/parked/`: colloidal silver, activated charcoal, cranberry juice.

Declined, no note added: bentonite clay, NAC, a caraway note, swapping in
ajwain.

Daily structure stays as it is. No 2-weeks-on, 2-weeks-off cycling.

Note cards already on the page: ajwain, eucalyptus oil, onion and coconut,
colloidal silver, activated charcoal, cranberry juice.

## Repo mechanics

- All edits go on branch `new-additions`, pushed. Base commit on main is
  9cb3119. Branch HEAD before this handoff was 1e44079.
- `main` is untouched. The live GitHub Pages site still shows the old version.
  Do not merge or publish without the user's explicit approval.
- After a merge, the two Claude artifacts need republishing: tabs
  FxoxDM2hi34RgQvnJuQZwf and large text W2EPUe9pQ1b8DfUCyWCyLS.
- Build with `bash scripts/build.sh`. It runs prerender.js (Playwright bakes JS
  output into `<!--pre:...-->` markers), then build_pages.py, then wraps the
  result into index.html and large-text.html.
- Every string in the JS appears twice in the source: once in the JS and once
  in the baked output. Always rebuild after an edit.
- The Sources `<ol>` is numbered by position. Append new sources at the end and
  keep `<summary>Sources (N)` in step. Currently 218.
- Parked items keep their original source numbers.
- Restore a parked item with
  `git apply -R --3way notes/parked/<item>-removal.patch`, then rebuild. The
  cranberry patch applies cleanly; silver and charcoal leave conflicts to fix
  by hand, as `notes/parked/README.md` explains.

### Research card format

```html
<li><span class="topic">Parasites</span><span class="chip near">Animal</span><span class="finding">Plain-language finding. <a class="src" href="URL" target="_blank" rel="noopener">Source N</a></span></li>
```

Germ topics, with how many cards use each now: Parasites 55, Bacteria 21,
Viruses 16, Biofilm 13, Fungi 9. Other topics also in use, so do not assume the
list is only these five: Blood sugar, Safety, Inflammation, Liver, Joint pain,
Cholesterol, Blood pressure, Menopause, Endotoxin, Period pain, Nausea, Memory,
Hormones, Cough, Colds, Benefit.

Verified against `src/protocol.html` on 2026-12-18: 23 items in the ITEMS array
(line 1354), chips 59 `ok` / 67 `near` / 57 `none`, Sources (218).

All 23 item ids as the ITEMS array spells them, for grep: turmeric, pepper,
cayenne, ginger, clove, cinnamon, sage, thyme, fennel, lecithin, coconut,
blackseed, olive, peppermint, garlic, berberine, oregano, propolis, papaya,
pomegranate, sboulardii, plantarum, pumpkin.

## Open questions for the user

- Add the wormwood note card, yes or no?
- Did "without thyme" mean without **sage**? Thyme carries no thujone; sage
  does. If sage comes off, wormwood would have the thujone budget to itself.
- Their body weight, to fix the weight-based thujone cap exactly.
- Build the core and optional lists from the evidence tiers?
- Store availability is still unverified for peppermint oil, olive leaf
  extract, fennel and Ceylon cinnamon.
- Fixes noted in the Claude Docs verification report are not done:
  https://claude.ai/artifact/XCwMvao83m9v5UbLC8Adu7
- The berberine product mismatch was left as is, by the user's choice.
