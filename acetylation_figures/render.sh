#!/usr/bin/env bash
# Render every .pptx given on the command line with headless LibreOffice.
#   <name>.png        direct `libreoffice --headless --convert-to png`
#   <name>_hires.png  same LibreOffice layout via PDF at 200 dpi (for close inspection)
set -euo pipefail
cd "$(dirname "$0")"
SOFFICE=${SOFFICE:-libreoffice}
for f in "$@"; do
  base="${f%.pptx}"
  $SOFFICE --headless --convert-to png "$f" >/dev/null 2>&1
  $SOFFICE --headless --convert-to pdf "$f" >/dev/null 2>&1
  pdftoppm -png -r 200 -singlefile "$base.pdf" "${base}_hires"
  rm -f "$base.pdf"
  echo "rendered $base.png ${base}_hires.png"
done
