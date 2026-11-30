#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if command -v geng >/dev/null; then
  default_geng=geng
else
  default_geng=nauty-geng
fi
geng_bin=${GENG:-$default_geng}
build_dir=$(mktemp -d)
trap 'rm -rf "$build_dir"' EXIT
c++ -std=c++20 -O3 ed151-d12-n67-filter-twolow.cpp -o "$build_dir/score"
generate() {
  local q low
  for q in 9 10 11 12; do
    low=$(((3*q+1)/2))
    if [[ $1 == receiving ]]; then
      case "$q" in
        9) low=12 ;;
        10) low=14 ;;
        11) low=15 ;;
        12) low=16 ;;
      esac
    fi
    "$geng_bin" -qtd2 "$q" "$low:$((q*q/4))"
  done
}
generate dense | "$build_dir/score" > "$build_dir/dense"
python3 ed151-d12-n67-audit.py "$build_dir/dense" > "$build_dir/marked"
cat "$build_dir/marked"
cmp "$build_dir/marked" n67-final-links.log
python3 n67_mixed.py
generate receiving | "$build_dir/score" > "$build_dir/receiving"
python3 n67_discharge.py "$build_dir/receiving"
