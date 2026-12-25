#!/bin/bash
# LQ-85: run the k6 test 3 times and keep the evidence in perf/results/ (about 6 minutes).
# Use: bash perf/run-k6.sh   (backend running, laptop plugged in, no heavy app open)
cd "$(dirname "$0")" || exit 1
mkdir -p results

for run in 1 2 3; do
  out="results/k6-run$run.txt"
  {
    echo "Run $run of 3 - $(date '+%d/%m/%Y %H:%M:%S')"
    echo "App commit: $(git -C ../../linea-accessorize-jewelry rev-parse --short HEAD)"
    k6 version
  } | tee "$out"

  # CPU of the whole machine, measured for 10 s in the middle of the judged minute
  (sleep 40; top -l 2 -s 10 -n 0 | grep 'CPU usage' | tail -1 > results/.cpu) &
  k6 run -q products-list.k6.js 2>&1 | tee -a "$out"
  wait
  cat results/.cpu | tee -a "$out"

  if [ "$run" -lt 3 ]; then
    echo "Resting 60 s before the next run..."
    sleep 60
  fi
done
rm -f results/.cpu
echo "DONE: 3 files in perf/results/"
