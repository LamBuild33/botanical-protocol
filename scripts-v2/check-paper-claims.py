#!/usr/bin/env python3
"""check-paper-claims.py - the page must not speak for a paper it never opened.

Written 2026-12-30, after four findings were found asserting what a paper does
not contain when nobody had read that paper. Sources 165, 167, 192 and 204.

The slide is small and invisible once written. You try a paper, the fetch fails,
and the sentence you record describes THE PAPER rather than YOUR ACCESS. A week
later the two are indistinguishable: it reads as a fact about the study.

Source 167 showed the cost. The card said the paper did not state how the extract
was given; its abstract states 100 mg/kg daily, plainly, and had all along. A
reader was told no dose existed.

WHAT THIS DOES NOT FLAG, deliberately
-------------------------------------
Most "the full paper is paywalled" sentences on this page are CORRECT and must
stay. The honest forms are:

  "Only the summary could be read - the full paper is paywalled."   admission only
  "The summary gives no amount."                                    claim scoped
  "The paper does not say why."                                     paper was read

The fault is none of those. It is an admission of NOT READING sitting in the same
block as a claim about what THE PAPER omits. Both halves together, or no fault.

  "the full paper was not read, and nothing in it states how it was given"  <-- this

Checking the pair, rather than banning the phrasing, is what lets the page keep
saying the true thing while it stops saying the unsupported one.

Scope: every <span class="finding"> block and every entry in the sources list.

Usage: python3 scripts-v2/check-paper-claims.py [file]
Exit:  0 at or below baseline, 1 above it.
"""
import re, sys, html

# Unlike check-thin-findings.py's baseline, this one is NOT acceptable debt.
# A thin finding is thin; these are wrong. It opened at 2 (Sources 192 and 204)
# and reached 0 the same day, 2026-12-30, when both were reworded to describe
# the summary instead of the paper. KEEP IT AT 0.
BASELINE = 0

FILE = sys.argv[1] if len(sys.argv) > 1 else 'src/protocol-v2.html'

# An admission that the full text was not read.
ADMISSION = re.compile(r"""
      full\s+(?:paper|text)\s+(?:was\s+not\s+read|is\s+paywalled|could\s+not\s+be
        (?:\s+reached|\s+opened)|has\s+not\s+been\s+(?:read|seen))
    | (?:figures|tables)\s+have\s+not\s+been\s+(?:read|seen)
    | only\s+the\s+(?:summary|abstract)
    | abstract\s+only
    | comes\s+from\s+the\s+(?:search\s+)?summary
    | could\s+not\s+be\s+opened
    | not\s+held\s+by\s+Europe\s+PMC
    | was\s+not\s+read
""", re.X | re.I)

# A claim about what THE PAPER - not the summary - does not contain.
# "the summary gives no amount" is the honest form and must not match, so the
# subject is matched explicitly rather than by proximity.
PAPER_CLAIM = re.compile(r"""
      (?:the\s+)?(?:paper|study|article|authors)\s+(?:itself\s+)?
        (?:does\s+not|do\s+not|did\s+not|gives\s+no|give\s+no|states\s+no|
           publishes\s+no|reports\s+no|contains\s+no)
    | nothing\s+in\s+(?:it|the\s+paper|the\s+study)\s+(?:states|says|gives)
    | not\s+stated\s+(?:anywhere\s+)?in\s+the\s+(?:paper|study|article)
""", re.X | re.I)


def blocks(t):
    """Every finding, and every source-list entry, as (label, plain text)."""
    out = []
    for m in re.finditer(r'<span class="finding">(.*?)</span></li>', t, re.S):
        body = m.group(1)
        src = re.findall(r'Source (\d+)', body)
        out.append((f'finding citing Source {", ".join(src) or "?"}', body))
    k = t.find('<summary>Sources (')
    if k != -1:
        o = t.index('<ol>', k)
        entries = re.findall(r'<li>(.*?)</li>', t[o:t.index('</ol>', o)], re.S)
        for n, e in enumerate(entries, 1):
            out.append((f'source entry {n}', e))
    return [(lab, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', b))).strip())
            for lab, b in out]


def main():
    t = open(FILE, encoding='utf8').read()
    t = re.sub(r'data:image[^"]+', 'IMG', t)
    bad = []
    for label, text in blocks(t):
        adm = ADMISSION.search(text)
        clm = PAPER_CLAIM.search(text)
        if adm and clm:
            bad.append((label, adm.group(0).strip(), clm.group(0).strip(), text))

    for label, adm, clm, text in bad:
        print(f'  {label}')
        print(f'      admits  : "{adm}"')
        print(f'      yet says: "{clm}"')
        print(f'      -> {text[:200]}')
    if len(bad) > BASELINE:
        print(f'\nFAIL  {len(bad)} blocks speak for a paper they admit was not read, '
              f'above the baseline of {BASELINE}.')
        return 1
    print(f'\nPASS  {len(bad)} blocks speak for a paper they admit was not read, '
          f'at or below the baseline of {BASELINE}.')
    if bad:
        print('      These are defects, not debt. Rewrite the claim to describe the '
              'summary, then lower BASELINE.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
