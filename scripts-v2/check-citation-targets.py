#!/usr/bin/env python3
"""check-citation-targets.py - failure mode I: a citation names the wrong entry.

The existing citation check asks whether every number from 1 to N is cited and
whether any citation exceeds N. Both answers stay correct when the Sources list
is renumbered underneath the cards, because the numbers are all still there and
all still in range - only the mapping is wrong. On 2026-12-23, 18 citations
named an entry two places past the paper their own link pointed at, and no
check saw it.

This compares each citation's href with the href of the entry it names. A
citation whose link cannot be found in the list at all is skipped and counted,
not failed: many list entries carry no link (regulator documents, CFR
citations), so there is nothing to compare.

It also reports duplicate entries, which is what caused the drift: the same
paper entered twice renumbers everything after it, exactly as deleting an
entry would.

Usage: python3 scripts-v2/check-citation-targets.py [file]
Exit:  0 clean, 1 if any citation names an entry its link contradicts.
"""
import re, sys, html

FILE = sys.argv[1] if len(sys.argv) > 1 else 'src/protocol-v2.html'
# Sources deliberately listed twice. Citing either is correct; recorded so the
# check does not treat the known pair as a new fault.
KNOWN_DUPLICATES = [(159, 280), (275, 288)]

def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', x))).strip()

s = open(FILE, encoding='utf8').read()
i = s.index('Sources ('); j = s.index('<ol', i); k = j; d = 0
while True:
    nx = re.search(r'<(/?)ol\b', s[k:]); k += nx.end(); d += -1 if nx.group(1) else 1
    if d == 0: break
entries = re.findall(r'<li[^>]*>(.*?)</li>', s[j:k], re.S)
urls = [(re.findall(r'href="([^"]+)"', e) or [''])[0] for e in entries]
body = s[:j]

wrong, unverifiable, ok = [], 0, 0
for m in re.finditer(r'<a class="src" href="([^"]+)"[^>]*>Source (\d+)</a>', body):
    href, n = m.group(1), int(m.group(2))
    if n < 1 or n > len(entries):
        wrong.append((n, href, 'out of range', '')); continue
    if urls[n - 1] == href:
        ok += 1; continue
    where = [idx + 1 for idx, u in enumerate(urls) if u == href]
    if not where:
        unverifiable += 1; continue          # the entry carries no link
    wrong.append((n, href, where, text(body[max(0, m.start() - 240):m.start()])[-110:]))

dups = {}
for idx, u in enumerate(urls, 1):
    if u: dups.setdefault(u, []).append(idx)
dups = {u: v for u, v in dups.items() if len(v) > 1}

print(f"file: {FILE}")
print(f"  source entries ................... {len(entries)}")
print(f"  citations checked against links .. {ok + len(wrong)}")
print(f"  skipped, entry carries no link ... {unverifiable}")
print(f"  agree with their entry ........... {ok}")
print(f"  NAME THE WRONG ENTRY ............. {len(wrong)}")
if wrong:
    for n, href, where, ctx in wrong:
        print(f"   prints Source {n}, but its link is entry {where}")
        print(f"      ...{ctx}")

print(f"\n  duplicate entries (same paper listed twice): {len(dups)}")
for u, v in sorted(dups.items(), key=lambda kv: kv[1]):
    flag = "known" if tuple(v) in [tuple(x) for x in KNOWN_DUPLICATES] else "NEW - this renumbers later citations"
    print(f"   entries {v}  [{flag}]  {text(entries[v[0]-1])[:70]}")

if wrong:
    print("\nFAIL  a citation names an entry its own link contradicts.")
    sys.exit(1)
print("\nPASS  every verifiable citation names the entry its link points at.")
sys.exit(0)
