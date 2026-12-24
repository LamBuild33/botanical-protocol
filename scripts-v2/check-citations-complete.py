#!/usr/bin/env python3
"""Every source entry is cited, and every citation points inside the list.

Counts ALL FOUR citation forms. Written 2026-12-24 after a count that required the
word "Source" reported three well-cited dose sources as orphans:

  <span class="cite">8, 28</span>          bare numbers   (limits table, card notes)
  <span class="cite">Sources 262, 263</span>  worded       (tolerability table)
  <a class="src">Source 166</a>            source link    (findings)
  src: "1, 2"                              calculator field

EXPECTED_UNCITED holds entries that are deliberately not cited.
"""
import io, re, sys

FILES = ['src/protocol-v2.html', 'v2/index.html']
EXPECTED_UNCITED = {275}          # duplicate of 288, which is cited
bad = 0

for f in FILES:
    s = io.open(f, encoding='utf-8').read()
    m = re.search(r'<summary>Sources \((\d+)\)</summary>', s)
    olend = s.index('</ol>', m.end())
    n = len(re.findall(r'<li>', s[m.end():olend]))
    body = s[:m.start()] + s[olend:]

    cited = set()
    for mm in re.finditer(r'<span class="cite">(.*?)</span>', body, re.S):
        cited.update(int(x) for x in re.findall(r'\d+', mm.group(1)))
    for mm in re.finditer(r'<a class="src"[^>]*>\s*Sources?\s*([\d,\s]+)</a>', body):
        cited.update(int(x) for x in re.findall(r'\d+', mm.group(1)))
    for mm in re.finditer(r'Sources?\s+([\d,\s]+)', body):
        cited.update(int(x) for x in re.findall(r'\d+', mm.group(1)))
    for mm in re.finditer(r'src:\s*"([^"]*)"', s):
        cited.update(int(x) for x in re.findall(r'\d+', mm.group(1)))

    # the pattern must be able to see a citation at all
    if not cited:
        print('FAIL  %s: no citations matched — the pattern is broken' % f)
        bad = 1
        continue

    uncited = sorted(set(range(1, n + 1)) - cited - EXPECTED_UNCITED)
    beyond = sorted(c for c in cited if c > n)

    if uncited:
        print('FAIL  %s: entries cited nowhere: %s' % (f, uncited)); bad = 1
    if beyond:
        print('FAIL  %s: citations past the end of the list: %s' % (f, beyond)); bad = 1
    if not uncited and not beyond:
        print('OK    %s: %d entries, all cited (expected orphans: %s)'
              % (f, n, sorted(EXPECTED_UNCITED)))

sys.exit(1 if bad else 0)
