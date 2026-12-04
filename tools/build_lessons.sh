#!/usr/bin/env bash
# Build every lesson that has a CMakePresets.json (STM32CubeMX writes one per lesson).
# Usage: tools/build_lessons.sh [preset]   (default: Debug)
set -euo pipefail
cd "$(dirname "$0")/.."
preset="${1:-Debug}"
built=0
for presets in lessons/*/CMakePresets.json; do
  [ -e "$presets" ] || continue
  dir="$(dirname "$presets")"
  echo "== $dir ($preset)"
  (cd "$dir" && cmake --preset "$preset" && cmake --build --preset "$preset")
  built=$((built + 1))
done
echo "$built lesson project(s) built"
