#!/usr/bin/env bash
set -euo pipefail

BUILD_DIR="${1:-build}"
OUTPUT_DIR="${2:-results}"
MAX_OPERAND="${3:-30}"
REPEATS="${4:-10}"
SEED="${5:-12345}"
BINARY="$BUILD_DIR/unary"

if [[ ! -x "$BINARY" ]]; then
  echo "Could not find executable: $BINARY" >&2
  exit 1
fi
mkdir -p "$OUTPUT_DIR"

first=1
for jobs in 10000 50000 100000 250000; do
  raw="$OUTPUT_DIR/raw-$jobs.csv"
  echo "Benchmarking $jobs jobs -> $raw"
  "$BINARY" bench "$jobs" "$MAX_OPERAND" "$REPEATS" "$SEED" > "$raw"
  if [[ "$first" -eq 1 ]]; then
    cp "$raw" "$OUTPUT_DIR/raw-all.csv"
    first=0
  else
    tail -n +2 "$raw" >> "$OUTPUT_DIR/raw-all.csv"
  fi
done

python3 analysis/plot.py "$OUTPUT_DIR/raw-all.csv"
echo "Benchmark collection and graph generation complete in $OUTPUT_DIR"
