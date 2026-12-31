#!/bin/sh
# A negative control on the current method, not a counterexample.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sed -e 's/37 : 109/36 : 109/' -e '/^        int sizes\[n+1\]/i\
        if(k!=1105) continue;' ../check.cpp > "$work/limit.cpp"
g++ -std=c++17 -O3 -DORDER=13 "$work/limit.cpp" -o "$work/limit"
result=0
"$work/limit" > "$work/out" || result=$?
cat "$work/out"
test "$result" = 1
grep -q '^unresolved 1105 leaf nodes [0-9]* 4752 5632 1792 7168 3073 0 0 1281 6276 2055 158 792 267$' "$work/out"
grep -q '^order 13 target 36 .* search 1 .* unresolved 1$' "$work/out"
