#!/usr/bin/env bash
set -euo pipefail
if (( $# != 2 )); then
  printf 'Usage: bash %s NAUTY_BUILD_DIRECTORY OUTPUT_DIRECTORY\n' "$0" >&2
  exit 2
fi
source_dir=$(cd -- "$(dirname -- "$0")" && pwd)
nauty_dir=$(cd -- "$1" && pwd)
mkdir -p -- "$2"
cd -- "$2"
export LC_ALL=C

cxx=( "${CXX:-g++}" -O3 -std=c++20 -Wall -Wextra )
"${cxx[@]}" "$source_dir/../rooted/arcs.cpp" -o rooted_arcs
"${cxx[@]}" -isystem "$nauty_dir" "$source_dir/local.cpp" "$nauty_dir/nauty.a" -o rooted_local

for order in 8 9; do
  "$nauty_dir/geng" -qtd2 "$order" > "links$order.g6"
  "$nauty_dir/geng" -qk "$order" | ./rooted_arcs > "arc-fail-$order.g6"
done
python3 "$source_dir/marked.py"

# Use explicit lower and upper bounds. In geng 2.8.8, "38:" means exactly 38.
"$nauty_dir/geng" -qk 10 |
  ./rooted_local |
  tee local-10.txt |
  cut -d' ' -f1 |
  ./rooted_arcs > arc-fail-10.g6

for order in 11 12; do
  min_degree=$(( order - 9 ))
  min_edges=$(( 8 * order - 58 ))
  max_edges=$(( order * order / 3 ))
  "$nauty_dir/geng" -qk "-d$min_degree" -D9 "$order" "$min_edges:$max_edges" |
    ./rooted_local |
    tee "local-$order.txt" |
    cut -d' ' -f1 |
    ./rooted_arcs > "arc-fail-$order.g6"
done

python3 "$source_dir/check_residues.py"
python3 "$source_dir/attachments.py" cycle-11.g6 --cycle
python3 "$source_dir/attachments.py" attachment-12.g6
