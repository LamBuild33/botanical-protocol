<!-- SNAPSHOT: 2026-12-23 -->
> **Research snapshot, 2026-12-23.** Re-check any claim here about the page against
> `src/protocol-v2.html` before repeating it.

# Papaya seeds — resolving open item 3 (2026-12-23)

**Open item 3 was itself the error.** No sources added; two findings and two source
entries amended. Sources stay at 301.

## The alleged discrepancy does not exist

The item read:

> **Papaya seed discrepancy.** The page credits a **Kenyan** trial, 10 g/day for
> ~8 weeks. The trial found is **Nigerian** (Okeniyi, 60 children, 20 mL elixir,
> 7 days). One is wrong. Unresolved against Source 135.

There are **two** studies and the page carries both, correctly, as separate findings
with separate sources:

| | Source 134 | Source 135 |
|---|---|---|
| Okeniyi 2007, **Nigeria** | Kugo 2018, **Kenya** |
| 60 children, single dose | 3 schools, daily for 2 months |
| ~4 g dried seed in honey | 10 g ground seed in 300 mL porridge |
| stool clear 76.7% vs 16.7% at day 7 | *Ascaris* eggs −63.9% vs albendazole −78.8% |

**"20 mL elixir" and "4 g of seeds" are the same dose.** The elixir was 0.2 g dried
seed per mL, so 20 mL carries 4 g. The page states the seed weight, which is the more
useful figure for a protocol. Nothing was wrong.

Whoever wrote the item **merged two studies and then flagged the join as a
contradiction**. A fifth failure mode for the notes-hygiene list: not a stale claim,
not an unverified one, but two true records fused into one false one.

## One page claim verified that I expected to fail

> *"The 8 weeks was how long the study was funded, not a tested limit."*

The paper says exactly that: **"Due to funding limitations, trial follow-up was
stopped after two months."** Correct as written.

## Two real defects the item never mentioned

### 1. The Kenyan study is a cluster study, one school per arm

Allocation: **"The schools were assigned randomly to one of three treatment groups."**
Schools, not children. Children were then sampled within each school.

The authors flag it: their comparison **"was done between schools"**, intra-school
evaluation is needed **"to control for possible school differences"**, and they call
it **"a one site cluster study."**

The page had been presenting the albendazole arm as a clean head-to-head. It is not
one, and the limitation is the authors' own, not an inference of ours.

### 2. The arms began at very different worm loads

Baseline *Ascaris* geometric mean eggs per gram:

| Arm | epg (95% CI) |
|---|---|
| Papaya | 209.7 (98.7–445.7) |
| Albendazole | 129.5 (37.7–444.1) |
| Control | 42.0 (20.0–87.9) |

A 63.9% fall from 209.7 and a 78.8% fall from 129.5 are not the same measurement.
Both findings now say so.

Further internal problems, all now in the Source 135 entry: the paper calls the
groups alike at baseline while also reporting significantly higher *Ascaris*
prevalence in the plain-porridge group; arm sizes disagree between the text
(90/83/70) and Table 2's headers (90/70/83); the trial was registered retrospectively.

## An unsourced claim removed

The card ended:

> *"raw ground seed in a smoothie is a different preparation and may deliver more of
> the active compound rather than less."*

No source. The implicit reasoning is that the active compound is heat-sensitive, so
boiling would lose some — but as written it is a **directional claim with no citation
that happens to reassure the reader their own preparation is at least as good as the
studied one.** Same optimistic-inference pattern removed elsewhere this session.

Replaced with the fact and nothing more: the smoothie is a different preparation, and
**how that changes the amount delivered has not been tested.**

## Link note, not acted on

Source 134's URL is a `journals.sagepub.com` host carrying a `10.1089` DOI, which is
Mary Ann Liebert's prefix. The host may be wrong. **Not changed** — swapping a live
link for an unverified one is the worse risk. Instead the entry now carries **PMID
17472487, J Med Food 2007;10(1):194–196**, which identifies the paper whatever
happens to the link.

## Verification

Primary opened for Source 135 (PMC mirror). Source 134's design, dose and per-parasite
clearances confirmed across the publisher record and independent write-ups agreeing on
all figures. Checks after build: live pages identical to 9cb3119; 301 listed / 301
cited, unchanged; orphans unchanged (28, 97, 109); chips unchanged at ok 77, near 90,
none 74, as expected for amendments with no new findings; `<script>` byte-identical
(sha e3cb37a7); pre-render blocks 4 → 4.
