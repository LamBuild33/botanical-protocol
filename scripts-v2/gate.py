#!/usr/bin/env python3
"""Change gate: prove an edit touched only the part of the page it meant to.

Written 2026-12-24 after an appended source entry landed inside the baked
<!--pre:serving--> block and the next build copied it into every ingredient row.
Nothing noticed until the diff was read by eye.

The page splits into zones:
  baked:list / baked:summary / baked:limits / baked:serving
      calculator output that prerender.js regenerates and writes back into the
      SOURCE file on every build. Editing a card or a source must not change these.
  sources   the <ol> that follows <summary>Sources (N)</summary>
  cards     everything before that summary, with the baked zones removed
  tail      everything after the sources list

Usage
  gate.py snapshot              take a before picture
  gate.py check [zone ...]      list zones that changed; FAIL if any zone
                                changed that was not named
Exit 1 on an unexpected change.
"""
import hashlib, io, os, re, shutil, sys

FILES = ['src/protocol-v2.html', 'v2/index.html']
SNAP = '.gate-snapshot'
BAKED = ['list', 'summary', 'limits', 'serving']


def zones(path):
    s = io.open(path, encoding='utf-8').read()
    out, rest = {}, s
    for k in BAKED:
        m = re.search(r'<!--pre:%s-->([\s\S]*?)<!--/pre:%s-->' % (k, k), s)
        out['baked:' + k] = m.group(1) if m else '(absent)'
        if m:
            rest = rest.replace(m.group(0), '')
    m = re.search(r'<summary>Sources \(\d+\)</summary>', rest)
    if not m:
        out['cards'], out['sources'], out['tail'] = rest, '(absent)', ''
        return out
    olend = rest.index('</ol>', m.end())
    out['cards'] = rest[:m.start()]
    out['sources'] = rest[m.end():olend]
    out['tail'] = rest[olend:]
    return out


def digest(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()[:12]


def snapshot():
    if os.path.isdir(SNAP):
        shutil.rmtree(SNAP)
    os.makedirs(SNAP)
    for f in FILES:
        os.makedirs(os.path.join(SNAP, os.path.dirname(f)), exist_ok=True)
        shutil.copy2(f, os.path.join(SNAP, f))
    print('snapshot taken: ' + ', '.join(FILES))


def check(allowed):
    if not os.path.isdir(SNAP):
        print('FAIL  no snapshot — run: python3 scripts-v2/gate.py snapshot')
        return 1
    bad = 0
    for f in FILES:
        before, after = zones(os.path.join(SNAP, f)), zones(f)
        changed = [k for k in after
                   if digest(before.get(k, '')) != digest(after[k])]
        if not changed:
            print('OK    %s: no zone changed' % f)
            continue
        for k in changed:
            d = len(after[k]) - len(before.get(k, ''))
            tag = 'expected' if k in allowed else '** UNEXPECTED **'
            print('%-9s %s: zone %-15s %+d chars  %s'
                  % ('changed', f, k, d, tag))
            if k not in allowed:
                bad = 1
    if bad:
        print('\nFAIL  a zone changed that the edit did not name.')
        print('      If the baked zones changed, the edit landed inside a')
        print('      pre-rendered block. Recover with:')
        print('        git checkout -- ' + ' '.join(FILES))
    else:
        print('\nPASS  only the named zones changed: ' + (', '.join(allowed) or '(none)'))
    return bad


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'snapshot':
        snapshot()
    elif cmd == 'check':
        sys.exit(check(set(sys.argv[2:])))
    else:
        print(__doc__)
        sys.exit(2)
