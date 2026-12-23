#!/usr/bin/env bash
# Build a single printable PDF of the whole book.
#
#   ./source/build_pdf.sh [output.pdf]
#
# Pipeline:  SUMMARY.md order -> pandoc (single HTML, SVGs inlined)
#            -> headless Chromium print-to-PDF
#
# Requirements: pandoc, chromium (mdbook itself is not required).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/book.pdf}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

cd "$ROOT"

# 1. Chapter files in reading order, straight from SUMMARY.md
mapfile -t FILES < <(grep -o '([^)]*\.md)' src/SUMMARY.md | tr -d '()' | sed 's|^|src/|')

if [ "${#FILES[@]}" -eq 0 ]; then
  echo "error: no .md files found in src/SUMMARY.md" >&2
  exit 1
fi
echo "chapters: ${#FILES[@]}"

# 2. Markdown -> one self-contained HTML (all SVG figures inlined)
pandoc "${FILES[@]}" \
  --resource-path=src \
  --standalone --embed-resources \
  --toc --toc-depth=2 \
  --section-divs \
  --metadata title="Introduction to Programming with C++" \
  --metadata author="Esmaeel" \
  --css="$ROOT/theme/pdf.css" \
  -o "$WORK/book.html"

# 3. HTML -> PDF
chromium --headless --disable-gpu --no-sandbox \
  --no-pdf-header-footer \
  --virtual-time-budget=20000 \
  --print-to-pdf="$OUT" \
  "file://$WORK/book.html" 2>/dev/null

echo "wrote $OUT ($(du -h "$OUT" | cut -f1))"
