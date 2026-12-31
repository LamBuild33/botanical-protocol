#!/usr/bin/env bash
# The whole battery, one command, the same every time.
#
# Written 2026-12-24. Before this, the battery was assembled by hand each turn and
# composed slightly differently each time; that is how a citation count that missed a
# whole form, and an entry-count that missed an unclosed tag, both passed.
#
#   scripts-v2/verify.sh            run every check
#   scripts-v2/verify.sh --quiet    only failures and the verdict
cd "$(dirname "$0")/.."
QUIET=0; [ "$1" = "--quiet" ] && QUIET=1
FAILED=0
say() { [ $QUIET -eq 1 ] || echo "$@"; }
run() {  # run <label> <command...>
  local label="$1"; shift
  local out rc
  out=$("$@" 2>&1); rc=$?
  if [ $rc -ne 0 ] || echo "$out" | grep -q '^FAIL'; then
    echo "FAIL  $label"; echo "$out" | sed 's/^/      /'; FAILED=1
  else
    say "PASS  $label"; [ $QUIET -eq 1 ] || echo "$out" | sed 's/^/      /'
  fi
}

say "=== page ==="
run "evidence chips unchanged (82 human / 92 animal / 74 lab)" bash -c '
  bad=0
  for f in src/protocol-v2.html v2/index.html; do
    o=$(grep -o "chip ok" $f|wc -l); n=$(grep -o "chip near" $f|wc -l); l=$(grep -o "chip none" $f|wc -l)
    echo "$f  human=$o animal=$n lab=$l"
    [ "$o" = "82" ] && [ "$n" = "92" ] && [ "$l" = "74" ] || { echo "FAIL  $f chip counts moved"; bad=1; }
  done
  exit $bad'
run "sources list: label matches, every entry closed" python3 scripts-v2/check-structure.py
run "every entry cited, all four citation forms" python3 scripts-v2/check-citations-complete.py
run "each citation names the entry its link points at" python3 scripts-v2/check-citation-targets.py
run "thin animal findings at or below baseline" python3 scripts-v2/check-thin-findings.py
run "no claim about a paper the page admits it never opened" python3 scripts-v2/check-paper-claims.py
run "no citation points at an index service" python3 scripts-v2/check-citation-hosts.py
run "no notes vocabulary visible to a reader" bash -c '
  c=$(grep -o "\[primary\]\|\[abstract\]\|\[aggregator\]\|\[secondary\]\|checked:" src/protocol-v2.html v2/index.html | wc -l)
  echo "leaks: $c"; [ "$c" = "0" ] || { echo "FAIL  notes vocabulary on the page"; exit 1; }'
run "source and built page agree" bash -c '
  a=$(grep -o "Sources ([0-9]*)" src/protocol-v2.html); b=$(grep -o "Sources ([0-9]*)" v2/index.html)
  echo "src: $a   built: $b"; [ "$a" = "$b" ] || { echo "FAIL  labels differ"; exit 1; }'

say ""; say "=== records ==="
run "version 1 untouched on origin/main" bash scripts-v2/check-live-pages.sh
run "notes hygiene" bash scripts-v2/check-notes.sh
run "page and source ledger agree" python3 scripts-v2/check-source-ledger.py

echo ""
if [ $FAILED -eq 0 ]; then echo "ALL CHECKS PASS"; else echo "SOMETHING FAILED — do not commit"; fi
exit $FAILED
