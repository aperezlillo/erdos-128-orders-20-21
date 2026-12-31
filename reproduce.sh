#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for n in 13 14
do
    g++ -O3 -std=c++17 -Wall -Wextra -DORDER=$n check.cpp -o "$work/check"
    "$work/check" > "$work/log" || { cat "$work/log"; exit 1; }
    cat "$work/log" >> "$work/both"
    cat "$work/log"
done
diff -u expected.txt "$work/both"
