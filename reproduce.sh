#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
compiler=${CXX:-c++}
"$compiler" -std=c++17 -O3 -Wall -Wextra -DAUDIT census.cpp -o "$tmp/census"
for b in 7 6
do
    echo "Auditing all layers for cutoff $b"
    "$tmp/census" 21 10 "$b" dump > "$tmp/$b.txt" 2> "$tmp/$b.graphs"
    diff -u "audit$b.txt" "$tmp/$b.txt"
    diff -u "audit$b.graphs" "$tmp/$b.graphs"
done
"$compiler" -std=c++17 -O3 -Wall -Wextra extension.cpp -o "$tmp/extension"
"$tmp/extension" < "$tmp/6.graphs" > "$tmp/extension.txt"
python3 -I check.py > "$tmp/checks.txt"
python3 -I witness.py > "$tmp/witness.txt"
for f in extension checks witness
do
    diff -u "$f.txt" "$tmp/$f.txt"
done
echo 'All comparisons passed.'
