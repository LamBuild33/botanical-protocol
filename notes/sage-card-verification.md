<!-- SNAPSHOT: 2026-12-23 -->
> **Research snapshot, 2026-12-23.** Records a verification pass. Re-check any
> claim here about the page against `src/protocol-v2.html` before repeating it.

# Sage card — seven uncarded studies verified at source (2026-12-23)

The audit claimed **4 swallowed animal parasite studies** and **4+ human topical
bacteria studies** behind sage's chips, only one of each carded. All seven were
opened. **The reserve was much thinner than claimed. Three were added to the card;
four cannot carry a germ chip at all.**

## What went on the card

| Source | Study | Chip | Verification |
|---|---|---|---|
| **272** | Mokogwu 2024, malaria in mice | Parasites · Animal | `[primary]` |
| **273** | Amirmohammadi 2014, three gut parasites in mice | Parasites · Animal | `[abstract]`, publisher |
| **274** | Ghandehari 2025 meta-analysis, *S. mutans* | Bacteria · Human, in the mouth | `[primary]` |

**Source 274 is a counterweight, not a win, and it was added deliberately.** It
pools 26 randomised trials of herbal mouth rinses and finds **no significant effect
on plaque *S. mutans*** (SMD −0.30, 95% CI −1.25 to 0.65), though salivary *S.
mutans* did fall (immediate SMD −1.16, −2.03 to −0.29; long-term −0.76, −1.35 to
−0.17). No difference against chlorhexidine. **GRADE certainty low for all three,
inconsistency serious.** And it includes **the very trial that is Source 249** —
Beheshti-Rouy's 5% sage mouthwash in 70 girls is one of its six plaque studies. So
the page now shows its own best bacteria result alongside the pooled evidence that
qualifies it. The card states that this pools many herbs, not sage alone.

## What was struck

**The β-hematin poster.** The audit listed "Mice, malaria (*Plasmodium berghei*),
methanol leaf extract by mouth… 37.13%, 57.18% and 66.80%" with a ResearchGate
link. That link is **Akkawi et al., *Malaria Journal* 2012;11(Suppl 1):P3 — a
conference poster running a β-hematin test-tube assay.** No mice, no infection, no
route. Its method is dissolving a synthetic haem precipitate in sodium hydroxide and
reading absorbance at 405 nm.

**The figures belong to Mokogwu 2024, the next entry.** The ResearchGate page for
the poster displays the Mokogwu abstract alongside it — that is where they came
from. **This is the single clearest case for the rule against citing aggregator
landing pages**, now check A in `scripts-v2/check-notes.sh`.

Sage's swallowed animal parasite studies therefore number **three, not four**.

## What cannot carry a germ chip — and why

The page's chips encode what was measured in whom. **These measured no organism.**

| Study | Problem |
|---|---|
| Periodontitis gel, Cureus 2024;16(4):e58582, 14 patients | "Microbial measures: None." Bleeding, pocket depth, attachment level only. Authors note small sample, short follow-up, no placebo arm. |
| 15% sage throat spray (Hubbert), 286 randomised | Every endpoint a pain score. Called "acute viral pharyngitis" with no viral testing; group A strep positives **excluded**. Authors affiliated with Sidroga/PhytoLab, the maker. |
| Echinacea/sage spray (Schapowal), 154 patients | Symptom score; **combination** product; **non-inferiority** design, so "as effective" means not worse; sponsored by A. Vogel AG. Per-protocol n reported as 133 in one place, 143 in another. |
| Chamomile/sage/ginger mouthwashes, *Antibiotics* 2026;15(5):433, 175 patients | "Microbiological and immunological assessments were not conducted." Plaque and gingival indices only. **Worth keeping as a lead for ginger**, which is also on the page. |

**A fifth is unusable for a different reason.** Pak J Med Health Sci 2023;17(1):372–4
calls itself an "in-vivo preclinical experimental study" in its Methods and an
"in-vitro experiment" in its Conclusion; its two tables give different group means;
and its Discussion claims better efficacy than the standard rinse when its own
statistics show none (sage vs positive control p = 0.125). Sage did reduce colonies
(p = 0.041). **But a chip is a claim about subject and route, and this paper cannot
say whether it was done in people or in a dish.** Left off.

**A sixth could not be opened at all.** "The efficacy of *Salvia officinalis*
mouthwash extract on gingivitis and its acceptance by pediatric patients" (48
children, sage vs chlorhexidine 0.12% vs water) reports a real *S. mutans* count and
is **not in the audit**. Only a ResearchGate page was reachable. **Not carded, per
check A.** Worth another attempt at a primary.

## Corrections to the audit made in this pass

1. **The β-hematin poster struck** (above), and the parasite count corrected 4 → 3.
2. **The niosome claim removed.** The audit said "niosome-encapsulated sage extract
   was the most stable and effective preparation" for Amirmohammadi. **It does not
   appear in the publisher's abstract**, which describes a plain ethanol extract in
   distilled water. Mis-attributed until someone reads the full text.
3. **Amirmohammadi's per-parasite breakdown is not carded.** Sage beating wormwood on
   *H. nana* and *A. tetraptera*, and losing on *S. obvelata*, came from an
   academia.edu snippet **[aggregator]**. The publisher's abstract gives **one
   combined figure**. The
   head-to-head is interesting for the sage/wormwood question but **cannot be cited
   from an aggregator**.
4. **Three bacteria entries marked as unable to carry a germ chip** in the audit.

## A mistake made during this pass, and how it was caught

Updating the sources label from 271 to 274, I replaced **both** occurrences of
"Sources 271". Only one was the count label in the `<summary>`. The other was a
**real citation** — `<span class="cite">Sources 271</span>` in the tolerability
table's black seed oil row, pointing at the black seed systematic review. I
repointed it at the sage meta-analysis, which is nonsense.

**The orphan check caught it**: 274 listed, 273 cited, Source 271 orphaned, against a
recorded baseline of no orphans. Reverted; integrity now 274/274, no orphans.

**This is the trap the handoff already documents** — a count label and a citation can
be byte-identical. The lesson is narrower than "be careful": **when changing a
sources label, match the `<summary>` element, not the bare string.**

## Still open

- **The gingivitis trial in 48 children** — real colony count, aggregator-only. Retry.
- **Abouelsoued et al. 2020, sage against *Cryptosporidium parvum*** — a gut parasite
  directly relevant to this protocol, cited in the Trichinella paper's introduction,
  **absent from the audit entirely**. Not yet looked at.
- **Amirmohammadi full text** — would settle the per-parasite breakdown and the
  niosome question.
- **The card's opening note mentions "a throat spray"** among sage's human evidence,
  but no throat-spray finding is carded and both spray trials measured no germs.
  **Framing question for the user, not changed unasked.**
