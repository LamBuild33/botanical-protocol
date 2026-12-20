#!/usr/bin/env bash
# Builds the v2 page (src/protocol-v2.html) into v2/index.html: large-text version only.
# Lives next to the original build, which is left untouched (scripts/build.sh -> index.html, large-text.html).
# Published address: .../botanical-protocol/v2/
# Needs Python 3, Node and Playwright (for the prerender step).
set -e
cd "$(dirname "$0")/.."
NODE_PATH=$(npm root -g) node scripts-v2/prerender.js
python3 scripts-v2/build_pages.py
# Large-text version = tabs version + extra CSS (same CSS file as the original)
python3 - <<'PY'
s=open('build/v2/tabs.html').read()
css=open('src/large-text.css').read()
s=s.replace('</style>','\n'+css+'\n</style>',1)
open('build/v2/large.html','w').write(s)
PY
wrap() { # turn a page fragment into a full stand-alone HTML file (same wrapper as the original build)
  { printf '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%%}[hidden]{display:none!important}</style>\n'
    sed -n '1,/<\/style>/p' "$1"; printf '</head>\n<body>\n'
    sed -n '/<\/style>/,$p' "$1" | tail -n +2; printf '\n</body>\n</html>\n'; } > "$2"
}
mkdir -p v2
wrap build/v2/large.html v2/index.html
echo "Built v2/index.html (large text)"
