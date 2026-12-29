#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
#include <stdexcept>
using namespace std;
using U=uint32_t;
using L=uint64_t;
constexpr int MAXN=13;
using Graph=array<U,MAXN>;
int pop(U x){return __builtin_popcount(x);}
int bit(U x){return __builtin_ctz(x);}
U one(int i){return U(1)<<i;}
#define EACH(i,x) for(U mask_##i=(x), i=0;mask_##i && ((i=bit(mask_##i)),true);mask_##i&=mask_##i-1)

// These modular signatures only select candidates. Discard requires a bijection.
using Colours=array<L,MAXN>;
L mix(L v){
    v^=v>>30;v*=0xbf58476d1ce4e5b9ULL;
    v^=v>>27;v*=0x94d049bb133111ebULL;
    return v^(v>>31);
}
L key(const Graph& g,int n,Colours& c){
    for(int i=0;i<n;i++) c[i]=mix(1+pop(g[i]));
    for(int round=0;round<3;round++){
        Colours tmp{};
        for(int i=0;i<n;i++){
            L z=11*c[i];
            EACH(j,g[i]) z+=c[j];
            tmp[i]=mix(z);
        }
        c=tmp;
    }
    L value=0;
    for(int i=0;i<n;i++) value+=c[i];
    return value;
}
bool biject(const Graph& g,const Graph& h,const Colours& c,const Colours& d,
            U a,U b,U order[],U image[],int t){
    if(!a) return true;
    int i=bit(a), high=-1;
    EACH(v,a){
        int score=pop(g[v]&~a);
        if(score>high){ high=score; i=v; }
    }
    order[t]=i;
    EACH(j,b){
        if(c[i]!=d[j]) continue;
        // Interchanging unused twins is an automorphism of h.
        bool same=false;
        EACH(l,b&(one(j)-1)) if(h[l]==h[j]){same=true;break;}
        if(same) continue;
        int k=0;
        while(k<t && ((g[i]>>order[k])&1)==((h[j]>>image[k])&1)) k++;
        if(k<t) continue;
        image[t]=j;
        if(biject(g,h,c,d,a^one(i),b^one(j),order,image,t+1)) return true;
    }
    return false;
}
struct Level{
    vector<Graph> list;
    vector<int> prev;
    unordered_map<L,int> head;
    void insert(const Graph& g,int n){
        Colours c{},d{};
        L hash=key(g,n,c);
        int& bucket=head[hash];
        for(int p=bucket;p;p=prev[p-1]){
            auto& h=list[p-1];
            key(h,n,d);
            U order[MAXN],image[MAXN];
            if(biject(g,h,c,d,one(n)-1,one(n)-1,order,image,0)) return;
        }
        prev.push_back(bucket);
        list.push_back(g);
        bucket=int(list.size());
    }
};
int induced(const Graph& g,U set){
    int e=0;
    while(set){int i=bit(set);set^=one(i);e+=pop(g[i]&set);}
    return e;
}

constexpr int n=13;
const U full=one(n)-1;
bool three(const Graph& g,U pool,U a=0,U b=0,U c=0){
 if(!pool)return true;
 int i=bit(pool);
 pool ^= one(i);
 return (!(g[i]&a)&&three(g,pool,a|one(i),b,c))||
 (a&&!(g[i]&b)&&three(g,pool,a,b|one(i),c))||
 (b&&!(g[i]&c)&&three(g,pool,a,b,c|one(i)));
}
void rainbow(const Graph& g,const vector<U>& inds,U pool,U a,U b,U c,U d,vector<vector<U>>& out){
 if(!pool){
  vector<U> ok;
  for(U w:inds)if((w&a)&&(w&b)&&(w&c)&&(w&d))ok.push_back(w);
  out.push_back(move(ok));return;
 }
 int i=bit(pool);U v=one(i);pool^=v;
 if(!(g[i]&a))rainbow(g,inds,pool,a|v,b,c,d,out);
 if(a&&!(g[i]&b))rainbow(g,inds,pool,a,b|v,c,d,out);
 if(b&&!(g[i]&c))rainbow(g,inds,pool,a,b,c|v,d,out);
 if(c&&!(g[i]&d))rainbow(g,inds,pool,a,b,c,d|v,out);
}

// Extend a saturated graph by one vertex with each possible neighbourhood.
// After deleting internal edges, test saturation by common neighbours.
vector<Graph> saturated() {
    vector<Graph> last(1,Graph{});
    for(int k=1;k<n;k++){
        Level next;
        for(const auto& g:last) for(U s=0;s<one(k);++s){
            Graph h=g;
            EACH(i,s) h[i]=(h[i]&~s)|one(k);
            h[k]=s;
            bool ok=true;
            for(int i=0;i<=k && ok;++i) for(int j=0;j<i;++j){
                bool adjacent=(h[i]&one(j))!=0, common=(h[i]&h[j])!=0;
                if(adjacent==common){ok=false;break;}
            }
            if(ok)next.insert(h,k+1);
        }
        last=move(next.list);
    }
    return last;
}
using Clauses=vector<vector<U>>;
constexpr int target=60;
long long nodes=0;

// Besides distinctness, the labels in P0 have distinct representatives.
// Bound each positive integer level of the score distribution.
int upper(const vector<U>& inds,const vector<int>& scores){
    int counts[n+1]={};
    U bits[n+1]={};
    for(size_t i=0;i<inds.size();i++)if(scores[i]>0) {
        counts[scores[i]]++;
        bits[scores[i]]|=inds[i];
    }
    int z=0,j=0;
    U pool=0;
    for(int i=n;i>0;i--){
        pool|=bits[i];j+=counts[i];
        z+=min(j,pop(pool));
    }
    return z;
}

// Select up to seven pairwise disjoint clauses on P. Each costs at most
// its largest score. Fill the unforced slots by any distinct positive scores.
bool forced(const Clauses& cl,const vector<U>& inds,int base,const vector<int>& scores){
    int weight[1<<n]={},hist[n+1]={};
    for(size_t i=0;i<inds.size();i++){
        weight[inds[i]]=scores[i];
        if(scores[i]>0)hist[scores[i]]++;
    }
    bool used[1<<n]={};
    int sum=0;
    for(int k=1;k<=7;k++){
        int id=-1,least=100000;
        for(int a=0;a<int(cl.size());a++){
            int b=-100000;
            for(U w:cl[a]){
                if(used[w]){b=100000;break;}
                b=max(b,weight[w]);
            }
            if(b<least){least=b;id=a;}
        }
        if(id==-1)break;
        sum+=least;
        for(U w:cl[id])used[w]=true;
        int val=base+sum,slots=n-k;
        for(int i=n;i>0 && slots>0;i--){
            int z=min(slots,hist[i]);
            val+=i*z;slots-=z;
        }
        if(val<=target)return true;
    }
    return false;
}

// Pick an unhit clause on Q, trying small clauses first. The lookahead
// weights only order the search. Returning -1 will fail the verification.
int pick(const Clauses& cl,const vector<U>& inds,int base,
         const vector<int>& scores,const vector<bool>& selected) {
    int id=-1,best=1000000000;
    vector<int> tmp(inds.size());
    for(int a=0;a<int(cl.size()) && a<=240;a++){
        if(cl[a].size()>30)break;
        int cost=0;
        bool skip=false;
        for(U w:cl[a]){
            if(selected[w]){skip=true;break;}
            for(size_t i=0;i<inds.size();i++)tmp[i]=scores[i]-((inds[i]&w)!=0);
            int val=base+pop(w)+upper(inds,tmp);
            if(val>target)cost+=1<<min(17,val-target);
            if(cost>=best){skip=true;break;}
        }
        if(!skip){id=a;best=cost;if(!cost)break;}
    }
    return id;
}
bool verify(const Clauses& cl,const vector<U>& inds,int base,
            vector<int>& scores,vector<bool>& selected){
    nodes++;
    if(base+upper(inds,scores)<=target || forced(cl,inds,base,scores))return true;
    int id=pick(cl,inds,base,scores,selected);
    if(id<0)return false;
    for(U w:cl[id]){
        if(selected[w])throw logic_error("clause already hit");
        selected[w]=true;
        for(size_t i=0;i<inds.size();i++)scores[i]-=(inds[i]&w)!=0;
        if(!verify(cl,inds,base+pop(w),scores,selected))return false;
        selected[w]=false;
        for(size_t i=0;i<inds.size();i++)scores[i]+=(inds[i]&w)!=0;
    }
    return true;
}
int main(){
    vector<Graph> last=saturated();
    cout<<"saturated: "<<last.size()<<endl;
    Level all;
    for(auto& g:last)if(!three(g,full))all.insert(g,n);
    int small=0,passed=0;
    for(size_t k=0;k<all.list.size();k++){
        Graph g=all.list[k]; // copy before inserting more graphs
        for(int i=0;i<n;i++)EACH(j,g[i]&(one(i)-1)){
            Graph h=g; h[i]^=one(j);h[j]^=one(i);
            if(!three(h,full))all.insert(h,n);
        }
        vector<U> inds;
        vector<int> scores;
        int alpha=0;
        for(U s=1;s<=full;++s)if(!induced(g,s)){
            inds.push_back(s);scores.push_back(pop(s));alpha=max(alpha,pop(s));
        }
        if(alpha>7)continue;
        small++;
        Clauses cl;
        rainbow(g,inds,full,0,0,0,0,cl);
        sort(cl.begin(),cl.end(),[](auto& a,auto& b){
            return a.size()!=b.size()?a.size()<b.size():a<b;
        });
        cl.erase(unique(cl.begin(),cl.end()),cl.end());
        if(!cl.empty() && cl.front().empty())continue;
        vector<bool> selected(1<<n);
        if(!verify(cl,inds,induced(g,full),scores,selected)){
            cerr<<"inconclusive on graph "<<k<<endl;
            return 1;
        }
        passed++;
    }
    cout<<"non-3-colourable: "<<all.list.size()<<", alpha <= 7: "<<small
        <<", passed to search: "<<passed<<", nodes: "<<nodes<<endl;
    if(last.size()!=392 || all.list.size()!=1110 || small!=1110 || passed!=332)return 2;
    cout<<"certified c <= "<<target<<endl;
}
