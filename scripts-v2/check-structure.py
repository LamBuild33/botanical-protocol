#!/usr/bin/env python3
"""Structural check on the sources list: every <li> closed, label matches count.

Written 2026-12-24 after Source 311 was appended without its closing </li>.
The existing checks counted <li> tags only, so an unclosed entry passed unnoticed:
browsers close it silently at the next <li>, so nothing looked wrong on screen.
"""
import io, re, sys

FILES = ['src/protocol-v2.html', 'v2/index.html']
bad = 0

for f in FILES:
    s = io.open(f, encoding='utf-8').read()
    m = re.search(r'<summary>Sources \((\d+)\)</summary>', s)
    if not m:
        print('FAIL  %s: no sources summary found' % f); bad += 1; continue
    label = int(m.group(1))
    block = s[m.end():s.index('</ol>', m.end())]
    opens = [x.start() for x in re.finditer(r'<li>', block)]
    closes = [x.start() for x in re.finditer(r'</li>', block)]

    unclosed = []
    for i, o in enumerate(opens):
        nxt = opens[i + 1] if i + 1 < len(opens) else len(block)
        if not any(o < c < nxt for c in closes):
            unclosed.append(i + 1)

    if unclosed:
        print('FAIL  %s: entries with no closing </li>: %s' % (f, unclosed)); bad += 1
    if label != len(opens):
        print('FAIL  %s: label says %d, list holds %d' % (f, label, len(opens))); bad += 1
    if not unclosed and label == len(opens):
        print('OK    %s: %d entries, all closed, label matches' % (f, label))

sys.exit(1 if bad else 0)
