#!/bin/bash
# LQ-85: build the frontend, then run Lighthouse (mobile) 5 times on 3 pages.
# Limits are in lighthouserc.json; a missed limit is only a warning, the run goes on.
# Use: bash perf/run-lighthouse.sh   (backend running, frontend dev server stopped)
cd "$(dirname "$0")" || exit 1
app=../../linea-accessorize-jewelry/frontend

if lsof -i :8080 | grep -q LISTEN; then
  echo "STOP: port 8080 is in use. Stop the frontend dev server (Ctrl+C), then run again."
  exit 1
fi
if ! curl -sf http://localhost:3001/api/health > /dev/null; then
  echo "STOP: the backend does not answer. Start it (npm run dev in backend/), then run again."
  exit 1
fi

npm --prefix "$app" run build || exit 1

lhci() { npx -y -p @lhci/cli@0.18.0 lhci "$@"; }
lhci collect || exit 1
lhci assert
lhci upload || exit 1
echo "DONE: reports in perf/results/lighthouse/"
