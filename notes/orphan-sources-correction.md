<!-- SNAPSHOT: 2026-12-20 -->
> **Research snapshot, 2026-12-20.** This file records what was found in a past
> pass. **It does not describe the page as it stands now.** Any claim here
> about what the page does or does not contain must be re-checked against
> `src/protocol-v2.html` before it is used or repeated. Three such claims
> were repeated from these files on 2026-12-23 and all three were wrong.

# The "three orphan sources" were a false alarm — my regex, not the page

Written 2026-12-20. **This file previously claimed Sources 28, 97 and 109 were
cited nowhere. That was wrong. All three are properly cited, and both page files
have zero orphans.**

## What actually happened

I ran a citation check with two blind spots, then called its output a defect in
the page.

**Blind spot 1 — multi-source anchors.** The page renders a panel's sources as a
single anchor whose text is `Source 1, 2, 14, 15, 31` — the word "Source",
singular, then a list. My pattern was `>Source (\d+)</a>`, which matches only
when exactly one number follows. **Every multi-source anchor on the page was
invisible to it.**

**Blind spot 2 — bare cite spans.** The pre-rendered limits table cites as
`<span class="cite">8, 28</span>` — numbers with no word in front. My pattern was
`class="cite">Sources? ([\d,\s]+)<`, which requires "Source" or "Sources" after
the class. **Every bare cite span was invisible to it too.**

Sources 28, 97 and 109 are cited in exactly those two places. So were many
others; those three only surfaced because nothing else happened to cite them.

## The corrected check, and its result

Count citations from the three places they actually live:

1. `<a class="src" …>Sources? N, N, N</a>` — take every number
2. `<span class="cite">(Sources?)? N, N</span>` — word optional
3. `src: "N, N"` in the calculator script

| File | Sources | Distinct cited | Beyond list | Orphans |
|---|---|---|---|---|
| `src/protocol.html` | 224 | 224 | none | **NONE** |
| `src/protocol-v2.html` | 236 | 236 | none | **NONE** |

**My original "orphans: NONE" was right. The correction was the error.**

## What I nearly did

I had an edit staged to add 28, 97, 109 and 146, 148 to four `src:` fields. It
would have **duplicated citations that already exist** and changed the page to
fix nothing. It was stopped by an assertion that fired for an unrelated reason —
a sentence I meant to edit appeared twice — not by my own checking. **The guard
caught it; my reasoning did not.**

## The standing rule this breaks, and the replacement

The thyme note said: *a count is not an audit; state what was matched and what
was subtracted.* **I did state both, and was still wrong, because I never checked
that the matcher matched.** So the rule needs a third clause:

**A checking pattern must be validated against known-present cases before its
output is believed.** Here that was one step: take any item whose sources are
known, confirm the pattern finds them. Turmeric's five would have failed
immediately.

**And: a check whose result contradicts an earlier clean result is suspect in
itself, not evidence that the earlier one was sloppy.** I treated "I found
orphans where I previously found none" as catching an old mistake. The opposite
reading — that the new check is broken — was at least as likely and cheaper to
test.

## The one real finding underneath

The investigation did turn up something true, which is **not** about orphans.

**The pre-rendered limits table and the calculator's `limitsTable()` cite
different sources for most items.** `render()` runs on load and replaces
`#limits` wholesale, so the pre-rendered citations are seen only with JavaScript
off.

| Item | pre-rendered only | script only |
|---|---|---|
| Black seed oil | **28** | — |
| Berberine | **97** | — |
| Thyme | **109** | 108 |
| Propolis | **146, 148** | **133** |

Elsewhere the script's list is a superset of the pre-rendered one, so nothing
disappears when JavaScript runs — those four are the cases where a source is
visible in one rendering and not the other. Black seed is the one with substance
behind it: the pre-rendered row says *"about 5 mL; the amount used in an 8-week
trial"* citing 28, a human study in 70 adults, while the script's version of the
same row rests on a rat study alone.

**Not acted on. This is a decision about which rendering is authoritative, and it
affects most items, not three.**
