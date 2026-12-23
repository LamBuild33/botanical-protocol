#!/usr/bin/env bash
# Guard: the two live GitHub Pages files on main must stay as published.
# PUBLISHED is the commit whose index.html / large-text.html are live.
# Compares TWO COMMITS, never the working tree -- the working branch
# legitimately carries an unpublished rebuild of these files.
set -u
PUBLISHED=9cb3119
cd "$(dirname "$0")/.."
git fetch -q origin 2>/dev/null || true
OUT=$(git diff --stat "$PUBLISHED" origin/main -- index.html large-text.html)
if [ -z "$OUT" ]; then
  echo "OK  live pages on origin/main are identical to the published state ($PUBLISHED)"
  exit 0
fi
echo "STOP  live pages on origin/main have CHANGED since $PUBLISHED:"
echo "$OUT"
exit 1
