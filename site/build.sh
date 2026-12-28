#!/usr/bin/env bash
# Builds the landing page into _site/ : the page itself plus copies of the reports it links to.
# Used by .github/workflows/pages.yml. Preview: bash site/build.sh, then open http://localhost:4173
#   (cd _site && python3 -m http.server 4173)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p _site/fonts _site/reports
cp site/index.html site/og.png _site/
cp site/fonts/* _site/fonts/
cp evidence/LQ-68/newman-*.html _site/reports/
L=perf/results/lighthouse
cp "$L/localhost--2026_12_25_04_24_03.report.html" _site/reports/lighthouse-home.html
cp "$L/localhost-danh_muc_cua_hang-2026_12_25_04_24_34.report.html" _site/reports/lighthouse-product-list.html
cp "$L/localhost-san_pham_lac_tay_bac_dinh_da_060275-2026_12_25_04_25_16.report.html" _site/reports/lighthouse-product-detail.html
echo "Built _site/"
