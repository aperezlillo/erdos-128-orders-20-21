#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sed '/last=move(next.list);/a\
    ofstream out("levels.txt",ios::app); out<<k+1<<" "<<last.size()<<"\\n"; for(auto h:last){for(int i=0;i<=k;i++)out<<h[i]<<" ";out<<"\\n";}' ../check.cpp | sed '/^        int sizes\[n+1\]/i\
        for(U x:g)cout<<x<<" "; cout<<"\\n"; continue;' | sed '/^    cout<<"order /i\
    return 0;' > "$work/list.cpp"
cp closure.cpp "$work/"
cd "$work"
for n in 13 14
do
    : > levels.txt
    for name in list closure
    do
        g++ -std=c++17 -O3 -include fstream -DORDER=$n "$name.cpp" -o "$name"
    done
    ./list > all.txt
    ./closure
done
