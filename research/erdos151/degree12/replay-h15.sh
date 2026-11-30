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
dense() {
  local q
  for q in 9 10 11 12; do
    "$geng_bin" -qtd2 "$q" "$(((3*q+1)/2)):$((q*q/4))"
  done
}
receivers() {
  "$geng_bin" -qtd2 11 16:30
  "$geng_bin" -qtd2 12 17:36
}
c++ -std=c++20 -O3 h15_receiver.cpp -o "$build_dir/receiver"
receivers | "$build_dir/receiver" > "$build_dir/receivers"
c++ -std=c++20 -O3 profiles_newstar_with_graph.cpp -o "$build_dir/profile"
dense | "$build_dir/profile" > "$build_dir/profiles"
python3 h15_filter.py "$build_dir/receivers" "$build_dir/profiles"
