<!-- SNAPSHOT: 2026-12-20 -->
> **Research snapshot, 2026-12-20.** This file records what was found in a past
> pass. **It does not describe the page as it stands now.** Any claim here
> about what the page does or does not contain must be re-checked against
> `src/protocol-v2.html` before it is used or repeated. Three such claims
> were repeated from these files on 2026-12-23 and all three were wrong.

# Citation integrity check — are all research citations accounted for?

Written 2026-12-20. **Checked by parsing `src/protocol.html` directly, both
directions.** No change made to the page.

## Headline

**The citation system is sound. Nothing cites a source that does not exist, and
no citation points at the wrong paper.** One orphan entry, one cosmetic encoding
difference, and a style inconsistency. **That is the whole list.**

**This matters more than it sounds.** The handoff warned that the sources `<ol>`
is **numbered by position** — so a single inserted entry would silently shift
every number after it, and every citation past that point would quietly point at
the wrong paper. **That has not happened.**

---

## 1. The list itself

**218 entries** in the sources `<ol>` — **exactly the figure the handoff records.**

*Note for anyone re-running this: the page contains three `<ol>` elements. The
first two are `class="steplist"` instruction lists with 6 and 4 items. **The
sources list is the third.** A naive non-greedy regex matches the first and
reports 6 entries.*

## 2. Cited → listed: clean

| Check | Result |
|---|---|
| Distinct source numbers cited | **217** |
| Highest number cited | **218** |
| **Citations pointing to a non-existent entry** | **none** |
| Citations below 1 or above 218 | **none** |

**Every number used on the page resolves to a real entry.**

## 3. Listed → cited: one orphan

**Source 21 — "NIH (NIDDK), GI bleeding symptoms: black stools and other warning
signs."**

**Verified as a genuine orphan, not a lost marker.** Its URL
(`niddk.nih.gov/…/gastrointestinal-bleeding/symptoms-causes`) appears **once in
the sources list and zero times in the page body.** The nearby
"black stools, constipation" text belongs to a **different** entry — Doctors
Without Borders on activated charcoal, which has its own citation.

**Likely origin:** a bleeding-risk warning that was reworded or re-sourced. The
page does carry **"Garlic supplements may increase bleeding risk,"** and the
audit separately found **the ginger bleeding claim is stated more confidently
than the evidence supports.**

**Two honest options:** cite Source 21 where bleeding risk is warned about — where
an NIDDK warning-signs reference is genuinely useful to a reader — **or remove the
entry.** **Do not leave it listed and uncited**, because a sources list with
uncited entries invites the suspicion that it was padded.

## 4. Link integrity — the check that actually matters

**159 inline linked citations were compared against the URL of the numbered entry
they claim. 154 exact matches.** Five flagged; **four are benign and one is
cosmetic:**

| Source | Finding | Verdict |
|---|---|---|
| **208** | Card link `…&substance_nmbr=99`, entry `…&amp;substance_nmbr=99` | **Same URL.** HTML entity encoding only. **Not an error** |
| **27, 8, 12, 140** | Card links to `#sources` rather than the paper | **The house style, not a fault** — 24 citations use this pattern deliberately. Source 140 also appears elsewhere with its full URL |

**Zero citations point at the wrong paper.** **The positional numbering is
intact.**

## 5. Citation styles in use — 258 instances

| Style | Count |
|---|---|
| `<a class="src" href="EXTERNAL">Source N</a>` | **155** |
| `<a class="src" href="#sources">Source N</a>` | **24** |
| `<span class="cite">Source N</span>` *(unlinked)* | **33** |
| JS calculator `src: "n, n, n"` | **23** |
| JS `row(...)` trailing number strings | **23** |

**The inconsistency, such as it is:** a reader clicking "Source N" gets the paper
**155 times**, the sources list **24 times**, and **nothing at all 33 times**.
**All three resolve correctly** — it is a consistency question, not a correctness
one. **Worth a decision in the finalising pass; not worth a fix on its own.**

**Note the JS-side citations:** 46 of the 258 live inside the calculator and
comparison-table JavaScript, not the HTML. **Anyone renumbering sources must
update those too** — they will not show up in an HTML-only search, and they are
the likeliest place for a renumbering to go wrong.

---

## What this check did NOT cover

**Stated plainly, because "accounted for" could mean more than was tested:**

1. **Link liveness.** No entry's URL was fetched. **A dead or redirected link
   would not show up here.** *(218 fetches; not attempted.)*
2. **Whether each entry's description matches the paper at its URL.** This check
   is structural — numbers, links, orphans. **It does not verify that entry 110
   describes what PMC4708024 actually says.** *(Spot-checked for roughly 30
   sources across the item audits, where every figure examined held up.)*
3. **Whether each citation supports the claim it is attached to.** Checked only
   for the sources examined during the 23-item audit — where, notably, **every
   page figure verified proved accurate**, and the problems found were
   **omissions rather than errors.**

**So: all citations are accounted for structurally. Content-level verification is
complete for the items audited and not attempted for the rest.**

## Recommended, in order

1. **Resolve Source 21** — cite it at a bleeding warning, or remove it.
2. **Decide the citation-link style** — 33 unlinked citations are the ones a
   reader cannot follow.
3. **Leave Source 208 alone.** `&amp;` is correct HTML; the card is the one with
   the bare `&`, and changing it gains nothing.
