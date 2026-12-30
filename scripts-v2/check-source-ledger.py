#!/usr/bin/env python3
"""check-source-ledger.py - the page and the ledger must agree on every source.

Written 2026-12-30, after the page beat the notes five times in a row. The page
has verify.sh, the gate, chip counts and citation checks. The notes had almost
nothing, so they drifted, and then somebody trusted them:

  * "paywalled, two attempts, treat as unavailable"  - opened first try (165)
  * "the paper does not state how it was given"      - its abstract states it (167)
  * "no publisher or index record was located"       - PMID 21107861 (204)
  * "three sources sit on aggregator domains"        - there were ten
  * turmeric 3.0 g/tsp doubted on mirror arithmetic  - USDA says 3 g, n=20

notes/source-ledger.tsv is where what-was-actually-opened gets recorded. This
script is the thing that stops it rotting.

WHAT IT ENFORCES
  1. every source on the page has exactly one ledger row, and vice versa
  2. the ledger's URL for a source is byte-identical to the page's
  3. 'opened' and 'how' hold only known values

Rule 2 is the load-bearing one. Repointing a link now REQUIRES updating the
ledger, and editing the ledger requires the page to match. Neither can drift
quietly, which is exactly how the aggregator count went from "three" to ten
without anybody noticing.

WHAT IT DOES NOT DO
  'unknown' is not a failure. 300 of the 316 rows are unknown, and that is the
  truth: nobody recorded what was opened. Filling them in from memory would
  invent verification history - the thing check-notes.sh already forbids. The
  coverage number is a TREND, printed and never failed on, so it can only be
  improved by actually opening documents.

Usage: python3 scripts-v2/check-source-ledger.py [page] [ledger]
Exit:  0 agree, 1 disagree.
"""
import re, sys, html, os

PAGE = sys.argv[1] if len(sys.argv) > 1 else 'src/protocol-v2.html'
LEDGER = sys.argv[2] if len(sys.argv) > 2 else 'notes/source-ledger.tsv'

OPENED = {'fulltext', 'summary', 'none', 'unknown'}
HOW = {'publisher', 'pubmed', 'repository', 'catalogue', 'index-record',
       'search-result', 'user', ''}


def page_sources(path):
    t = open(path, encoding='utf8').read()
    t = re.sub(r'data:image[^"]+', 'IMG', t)
    k = t.find('<summary>Sources (')
    if k == -1:
        return None
    o = t.index('<ol>', k)
    out = {}
    for n, e in enumerate(re.findall(r'<li>(.*?)</li>', t[o:t.index('</ol>', o)], re.S), 1):
        urls = re.findall(r'href="([^"]+)"', e)
        out[n] = urls[0] if urls else ''
    return out


def ledger_rows(path):
    rows = {}
    bad = []
    for ln, line in enumerate(open(path, encoding='utf8'), 1):
        line = line.rstrip('\n')
        if not line or line.startswith('#') or line.startswith('source\t'):
            continue
        f = line.split('\t')
        if len(f) != 6:
            bad.append((ln, f'{len(f)} fields, expected 6'))
            continue
        n, url, opened, date, how, note = f
        if not n.isdigit():
            bad.append((ln, f'source {n!r} is not a number'))
            continue
        if opened not in OPENED:
            bad.append((ln, f'opened {opened!r} not one of {sorted(OPENED)}'))
        if how not in HOW:
            bad.append((ln, f'how {how!r} not one of {sorted(HOW - {""})}'))
        if opened != 'unknown' and not date:
            bad.append((ln, f'source {n}: opened={opened} with no date'))
        rows[int(n)] = (url, opened, date, how, note)
    return rows, bad


def main():
    if not os.path.exists(LEDGER):
        print(f'FAIL  no ledger at {LEDGER}')
        return 1
    page = page_sources(PAGE)
    if page is None:
        print('FAIL  no sources list on the page')
        return 1
    rows, bad = ledger_rows(LEDGER)

    for ln, why in bad:
        print(f'  FAIL  {LEDGER}:{ln}  {why}')

    missing = sorted(set(page) - set(rows))
    extra = sorted(set(rows) - set(page))
    if missing:
        print(f'  FAIL  on the page but not in the ledger: {missing[:20]}')
    if extra:
        print(f'  FAIL  in the ledger but not on the page: {extra[:20]}')

    drift = [n for n in sorted(set(page) & set(rows)) if page[n] != rows[n][0]]
    for n in drift[:20]:
        print(f'  FAIL  Source {n} URL differs')
        print(f'        page  : {page[n]}')
        print(f'        ledger: {rows[n][0]}')

    counts = {}
    for _, opened, _, _, _ in rows.values():
        counts[opened] = counts.get(opened, 0) + 1
    known = sum(v for k, v in counts.items() if k != 'unknown')
    print(f'  sources: {len(page)}   ledger rows: {len(rows)}')
    print(f'  opened recorded for {known} of {len(rows)} '
          f'({", ".join(f"{k}={v}" for k, v in sorted(counts.items()))})')
    print('  "unknown" is not a failure - it is the honest state of a source nobody '
          'recorded. Improve it by opening documents, never from memory.')

    if bad or missing or extra or drift:
        print('\nFAIL  page and ledger disagree.')
        return 1
    print('\nPASS  page and ledger agree on every source.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
