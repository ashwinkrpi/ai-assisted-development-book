#!/bin/sh
# The full repository check, run locally before pushing and in CI.
# Checks chapter code blocks and excerpts against examples/, runs the script unit tests,
# builds the Starlight site, and validates paths, heading anchors, external loads,
# robots/sitemap/canonical URLs, CSP inline-script hashes, and Pagefind search.
set -eu
cd "$(dirname "$0")/.."
python3 scripts/check_examples.py
for t in scripts/test_*.py; do
    [ -e "$t" ] && python3 "$t"
done
if [ -f package.json ]; then
    ASTRO_TELEMETRY_DISABLED=1 npm run build --silent
    [ -f scripts/check_site.py ] && python3 scripts/check_site.py
fi
echo "check.sh: all checks passed"
