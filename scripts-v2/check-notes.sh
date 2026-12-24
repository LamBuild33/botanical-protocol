#!/usr/bin/env bash
# check-notes.sh - notes hygiene. Catches the four failure modes recorded in
# research-handoff.md after the 2026-12-23 session.
#
#   A  a citation stapled on after the claim, never opened
#   B  "the page does not have X" claims copied out of a stale snapshot
#   C  abstract-depth reading reported as source-depth
#   D  summaries drifting from the lists beneath them  (not machine-checkable)
#
# Checks A and B hard-fail. C is reported as a trend number only, because
# retrofitting verification markers to 283 existing citations would mean
# inventing verification history we do not have.
#
# Usage:  bash scripts-v2/check-notes.sh
# Exit:   0 clean, 1 failures found.

set -uo pipefail
cd "$(dirname "$0")/.."

FAIL=0
WINDOW=2          # lines a marker may sit ABOVE OR BELOW its URL / claim
STALE_DAYS=30

AGG='researchgate\.net|semanticscholar\.org|academia\.edu|worldwidescience\.org|scilit\.net|altmetric\.com'
# Only claims about what the PAGE contains. "never checked" is about research
# status, not page content, so it is deliberately not here.
ABSENCE='the page does not|not on the page|the page is silent|no germ card|zero times|page carries no|is not cited'

echo "== A. Aggregator pages cited as sources =="
echo "   (these display OTHER papers' abstracts - the 2026-12-23 malaria error)"
while IFS= read -r f; do
  awk -v W="$WINDOW" -v AGG="$AGG" -v F="$f" '
    { buf[NR] = $0 }
    END {
      for (n = 1; n <= NR; n++) {
        if (buf[n] !~ AGG) continue
        ok = 0
        for (i = n - W; i <= n + W; i++)
          if (i >= 1 && i <= NR && buf[i] ~ /\[(unverified|aggregator|secondary)\]/) ok = 1
        if (!ok) { printf "   FAIL %s:%d\n", F, n; bad++ }
      }
      exit (bad > 0)
    }
  ' "$f" || FAIL=1
done < <(find notes -name '*.md')
[ "$FAIL" -eq 0 ] && echo "   OK  every aggregator reference is marked"

echo
echo "== B. Absence claims without a check date =="
echo "   (a file may declare itself a dated snapshot; a line that states the"
echo "    rule rather than making a claim is marked [meta])"
B_FAIL=0
while IFS= read -r f; do
  # a file-level snapshot header exempts its absence claims; the header warns the reader
  if head -40 "$f" | grep -q 'SNAPSHOT:[[:space:]]*[0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}'; then
    continue
  fi
  awk -v W="$WINDOW" -v ABS="$ABSENCE" -v F="$f" '
    { buf[NR] = $0 }
    END {
      for (n = 1; n <= NR; n++) {
        if (tolower(buf[n]) !~ ABS) continue
        ok = 0
        for (i = n - W; i <= n + W; i++)
          if (i >= 1 && i <= NR && buf[i] ~ /\[checked: *[0-9]{4}-[0-9]{2}-[0-9]{2}\]|\[meta\]/) ok = 1
        if (!ok) { printf "   FAIL %s:%d\n", F, n; bad++ }
      }
      exit (bad > 0)
    }
  ' "$f" || B_FAIL=1
done < <(find notes -name '*.md')
[ "$B_FAIL" -eq 0 ] && echo "   OK  every absence claim is dated or in a declared snapshot"
[ "$B_FAIL" -ne 0 ] && FAIL=1

echo
echo "== B2. Check dates older than ${STALE_DAYS} days =="
TODAY=$(date -u +%s)
STALE=0
while IFS= read -r hit; do
  d=$(printf '%s' "$hit" | grep -o '[0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}' | head -1)
  [ -z "$d" ] && continue
  then_s=$(date -u -d "$d" +%s 2>/dev/null) || continue
  age=$(( (TODAY - then_s) / 86400 ))
  if [ "$age" -gt "$STALE_DAYS" ]; then
    echo "   STALE (${age}d) ${hit%%:*}: $d"
    STALE=$((STALE+1))
  fi
done < <(grep -rno '\[checked: *[0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}\]' notes/*.md 2>/dev/null)
[ "$STALE" -eq 0 ] && echo "   OK  no stale check dates"
echo "   (stale is a warning, not a failure - recheck before reusing the claim)"

echo
echo "== C. Verification-marker coverage (trend only, never fails) =="
TOTAL=$(grep -rho 'https\?://[^ )]*' notes/*.md 2>/dev/null | wc -l | tr -d ' ')
MARKED=$(grep -rhoE '\[(primary|abstract|secondary|unverified|aggregator)\]' notes/*.md 2>/dev/null | wc -l | tr -d ' ')
echo "   study URLs: ${TOTAL}   verification markers: ${MARKED}"
echo "   Mark new citations [primary] (opened the document), [abstract],"
echo "   [secondary] (read in another paper) or [unverified]. Do NOT backfill"
echo "   markers onto old citations - that invents verification history."

echo
echo "== D. Not machine-checkable =="
echo "   A conclusion must sit next to the evidence it rests on. The wormwood"
echo "   headline survived 12 lines from its own refutation. Re-read the list"
echo "   under any summary you change."

echo
if [ "$FAIL" -eq 0 ]; then echo "PASS  notes hygiene"; else echo "FAIL  notes hygiene"; fi
exit "$FAIL"
