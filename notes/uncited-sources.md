# The four uncited source entries — investigated 2026-12-24

> **STALE — THE CENTRAL CLAIM OF THIS FILE IS WRONG.**
> **28, 97 and 109 are cited.** See the correction appended at the end.

Found while checking that dropping Source 308 from the peppermint note had not orphaned
it. Counting **every** citation form — prose `Source N`, `<span class="cite">Sources N, N</span>`,
`<a class="src">Source N</a>` and the calculator's `src: "N, N"` fields (22 fields,
61 distinct sources, highest 239) — **four entries are cited nowhere**.

## 275 — a duplicate, already known

Same URL as **288**, which is cited. Recorded in the regression baseline so nobody
"fixes" it by renumbering. No action.

## 28, 97, 109 — real orphans, and they predate this work

Each has a **unique URL** and no twin in the list. Checked against every one of the 45
revisions of `src/protocol-v2.html`: **all three were uncited in the very first v2
commit** (`40491cd`, "create protocol-v2.html from the verified original"), and are
uncited in **version 1** as well. The citation renumbering of `7062829` did not orphan
them — they were already orphans before it.

| # | What it is | Kind |
|---|---|---|
| 28 | Fallah Huseini et al. (2013), *Phytotherapy Research*: 2.5 mL black seed oil twice daily for 8 weeks in 70 healthy adults | human dosing trial |
| 97 | Solaray Berberine 500 mg product label (via Swanson): 500 mg berberine HCl per capsule, 1 capsule per serving | product label |
| 109 | JECFA (WHO/FAO) thymol evaluation: no safety concern at current intake levels as a flavouring | safety limit |

**They are all dose and safety sources.** Entry 3 is JECFA *eugenol* and entry 222 is
EFSA on lead — both cited; 109 is a separate thymol evaluation, not a duplicate of either.

**The pattern:** these look like sources gathered for the amounts and cautions work and
never wired to a claim. **That is the open item 16 / dosage work**, so they are an asset
sitting unused rather than a defect to delete. **No action taken.**

## Markup defect found and fixed in the same pass

**Source 311 was appended on 2026-12-24 without its closing `</li>`** — my own error, in
the commit that added it. Browsers close `<li>` silently at the next `<li>`, so the page
looked right and the existing checks, which count `<li>` tags only, passed.
It surfaced only when Source 312 was appended after it and the open and close counts
diverged (312 vs 311).

Fixed, and `scripts-v2/check-structure.py` added: it verifies every entry closes before
the next one opens and that the label matches the count, on both files.
**Negative-control tested** against the broken commit — it reports
`entries with no closing </li>: [311]` and exits 1.

---

# CORRECTION, same day — 28, 97 and 109 ARE cited

**Only Source 275 is uncited**, and it is the known duplicate of 288.

## What I got wrong

I counted citations with a pattern that required the **word** "Source" before the
number. The page has a **fourth citation form that uses bare numbers**:

    <td>Black seed oil <span class="cite">8, 28</span></td>
    <td>Berberine ... <span class="cite">7, 97, 143, 144</span></td>
    <td>Thyme <span class="cite">26, 107, 109</span></td>

All three live in the **limits table** inside `<!--pre:limits-->`. My pattern matched
none of them, so three well-cited dose and safety sources were reported as orphans —
**and the history walk I ran to "confirm" it used the same broken pattern on all 45
revisions, so it reproduced the same error 45 times and I read that as corroboration.**

## The four citation forms, for any future count

| Form | Looks like | Where |
|---|---|---|
| cite span, bare numbers | `<span class="cite">8, 28</span>` | limits table, card notes |
| cite span, worded | `<span class="cite">Sources 262, 263</span>` | tolerability table |
| source link | `<a class="src">Source 166</a>` | findings |
| calculator field | `src: "1, 2"` | 22 fields, 61 sources |

**A citation count that does not cover all four is wrong.** Now enforced by
`scripts-v2/verify.sh`, which uses the full set and treats 275 as the only expected
orphan.

## What stands from the original investigation

Only this: **Source 311 was appended without its closing `</li>`** — my error — and it
is fixed, with `check-structure.py` added and negative-control tested.
