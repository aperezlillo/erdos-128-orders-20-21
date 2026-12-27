// Alternate check of the final step using every subset S, no degree or
// maximality test on the child, no recursion and no isomorphism code.
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
#include <stdexcept>
using namespace std;
using U=uint32_t;
constexpr U endmask=1u<<20;
int main(){
    string row;
    int count=0;
    while(getline(cin,row)){
        replace(row.begin(),row.end(),',',' ');
        istringstream input(row);
        int n;
        U g[20];
        if(!(input>>n) || n!=20) throw runtime_error("order");
        for(U &v:g) if(!(input>>v) || v>=endmask) throw runtime_error("bad row");
        for(int i=0;i<20;i++) for(int j=0;j<=i;j++){
            if(((g[i]>>j)&1)!=((g[j]>>i)&1) || ((g[i]>>j)&1 && (g[i]&g[j])))
                throw runtime_error("bad graph");
        }
        vector<int> cost(endmask);
        vector<U> nine,ten;
        int best=200;
        for(U s=1;s<endmask;s++){
            U t=s&(s-1);
            cost[s]=cost[t]+__builtin_popcount(g[__builtin_ctz(s)]&t);
            int size=__builtin_popcount(s);
            if(size==9 && cost[s]<=6) nine.push_back(s);
            if(size==10){
                best=min(best,cost[s]);
                if(cost[s]==7) ten.push_back(s);
            }
        }
        if(best<7 || best>8) throw runtime_error("parent minimum");
        auto ok=[&](U s){
            // Erase all edges inside S. A ten-set may omit the new vertex...
            for(U t:ten) if(cost[s&t]) return true;
            // ...or consist of the new vertex and a nine-set.
            for(U t:nine) if(cost[t]-cost[s&t]+__builtin_popcount(s&t)<=6) return true;
            // Fallback when several erased edges matter at once.
            for(U t=1;t<endmask;t++){
                int size=__builtin_popcount(t);
                if(size==10 && cost[t]-cost[s&t]<=6) return true;
                if(size==9 && cost[t]-cost[s&t]+__builtin_popcount(s&t)<=6) return true;
            }
            return false;
        };
        for(U s=0;s<endmask;s++) if(!ok(s)) throw runtime_error("insufficient witnesses");
        cout<<++count<<" "<<best<<" "<<nine.size()<<" "<<ten.size()<<" "<<endmask<<"\n";
    }
    if(count!=33) throw runtime_error("missing parents");
}
