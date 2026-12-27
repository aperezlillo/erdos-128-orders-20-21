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
constexpr int MAXN=24;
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

// Every potential new member already pays its edges to used. If the
// cheapest count such payments exceed budget, continuing cannot work.
bool sparse(const Graph& g,U pool,U used,int count,int budget,U& witness){
    if(!count){witness=used;return true;}
    if(pop(pool)<count) return false;
    int hist[MAXN+1]={};
    int best=MAXN+1, pick=-1;
    EACH(i,pool){
        int cost=pop(g[i]&used);
        if(cost>budget){pool^=one(i);continue;}
        hist[cost]++;
        if(cost<best){best=cost;pick=i;}
    }
    if(pop(pool)<count) return false;
    int cap=budget;
    for(int k=best, left=count; left>0; k++){
        int take=min(hist[k],left);
        cap-=take*k;left-=take;
        if(cap<0) return false;
    }
    pool^=one(pick);
    return sparse(g,pool,used|one(pick),count-1,budget-best,witness) ||
           sparse(g,pool,used,count,budget,witness);
}
bool sparse(const Graph& g,U pool,U used,int count,int budget){
    U dummy;
    return sparse(g,pool,used,count,budget,dummy);
}
int induced(const Graph& g,U set){
    int e=0;
    while(set){int i=bit(set);set^=one(i);e+=pop(g[i]&set);}
    return e;
}
string encode(const Graph& g,int n){
    string s;
    for(int i=0;i<n;i++) s+=to_string(g[i])+(i==n-1?"":",");
    return s;
}

#ifdef AUDIT
vector<U> generated;
#endif
struct Extend{
    const Graph& g;
    Level& layer;
    int n,deg[MAXN]{};
    U all;
    int pruneK,pruneBudget;
    U saved[64]{};
    int nsaved=0;
    void accept(U S){
        // A vertex within S and one outside still need a common neighbour
        // outside S unless they are adjacent.
        U outside=all^S;
        EACH(i,S){
            U reached=g[i];
            EACH(j,g[i]&outside) reached|=g[j];
            if(outside&~reached) return;
        }
#ifdef AUDIT
        generated.push_back(S);
#endif
        Graph h=g;
        EACH(i,S) h[i]=(g[i]&outside)|one(n);
        h[n]=S;
        if(pruneK && n+1>=pruneK){
            for(int j=0;j<min(64,nsaved);j++)
                if(induced(h,saved[j])<=pruneBudget) return;
            U witness=0;
            if(sparse(h,one(n+1)-1,0,pruneK,pruneBudget,witness)){
                if(pop(witness)!=pruneK || induced(h,witness)>pruneBudget) throw runtime_error("invalid witness");
                saved[nsaved++%64]=witness;
                return;
            }
        }
        layer.insert(h,n+1);
    }
    void grow(U S,U available,U need,int d,int left){
        if(!left){if(!need)accept(S);return;}
        if(pop(available)<left) return;
        U options=available;
        if(need){
            int i=bit(need);
            options&=g[i]|one(i);
        }
        while(options){
            int i=bit(options);
            options^=one(i);
            available^=one(i);
            U neighbours=g[i]&S;
            if(deg[i]+1-pop(neighbours)<d) continue;
            bool ok=true;
            EACH(j,neighbours) if(deg[j]-pop(g[j]&S)<d){ok=false;break;}
            if(ok) grow(S|one(i),available,need&~(one(i)|g[i]),d,left-1);
        }
    }
    void run(){
        int delta=n;
        all=one(n)-1;
        for(int i=0;i<n;i++){deg[i]=pop(g[i]);delta=min(delta,deg[i]);}
        for(int d=1;d<=delta+1;d++){
            U forced=0,need=all;
            if(d>delta) for(int i=0;i<n;i++) if(deg[i]<d){
                forced|=one(i);need&=~(one(i)|g[i]);
            }
            if(pop(forced)>d) continue;
            bool ok=true;
            EACH(i,forced) if(g[i]&forced) ok=false;
            if(ok) grow(forced,all^forced,need,d,d-pop(forced));
        }
    }
};
#ifdef AUDIT
bool valid(Graph x, int n) {
    for(int i=0;i<n;++i){
        if(x[i]>>n || (x[i]&one(i))) return false;
        for(int j=0;j<i;++j){
            if(((x[i]>>j)&1)!=((x[j]>>i)&1)) return false;
            if(bool(x[i]&one(j))==bool(x[i]&x[j])) return false;
        }
    }
    return true;
}
void checkextensions(Graph g, int n){
    if(!valid(g,n)) abort();
    vector<U> brute;
    for(U s=1;s<one(n);s++){
        int d=pop(s);
        U dominated=s;
        bool good=true;
        EACH(i,s){
           dominated|=g[i];
           if(pop(g[i]&~s)+1<d){good=false;break;}
        }
        if(!good || dominated!=one(n)-1) continue;
        Graph h=g;
        h[n]=s;
        for(int i=0;i<n;i++){
           if(s&one(i))h[i]=(h[i]&~s)|one(n);
           if(pop(h[i])<d){good=false;break;}
        }
        if(good && valid(h,n+1)) brute.push_back(s);
    }
    sort(generated.begin(),generated.end());
    if(generated!=brute)abort();
}
#endif
int main(int argc,char** argv){
    int stop=argc>1?stoi(argv[1]):17;
    int k=argc>2?stoi(argv[2]):0;
    int budget=argc>3?stoi(argv[3]):0;
    if(stop<2 || stop>MAXN || k<0 || k>stop || budget<0) return 2;
    vector<Graph> last(1);
    for(int n=2;n<=stop;n++){
        Level next;
        for(auto& g:last){
            Extend e{g,next,n-1,{},0,k,budget};
#ifdef AUDIT
            generated.clear();
#endif
            e.run();
#ifdef AUDIT
            checkextensions(g,n-1);
#endif
        }
        last=move(next.list);
#ifdef AUDIT
        for(const auto& g:last){
            if(!valid(g,n)) throw runtime_error("invalid template");
            if(k && n>=k){
                for(U s=one(k)-1;s<one(n);){
                    if(induced(g,s)<=budget) throw runtime_error("invalid survivor");
                    U low=s&-s, next=s+low;
                    s=next|(((next^s)>>2)/low);
                }
            }
        }
#endif
        if(argc>4 && k && n>=19 && (last.size()<=100 || n==stop))
            for(const auto& g:last) cerr<<n<<" "<<encode(g,n)<<"\n";
        cout<<n<<" "<<last.size();
        if(!k){
            int best=0;
            Graph ex=last.at(0);
            for(auto& g:last) while(!sparse(g,one(n)-1,0,n/2,best)){best++;ex=g;}
            cout<<" "<<best<<" "<<encode(ex,n);
        }
        if(k && !last.empty() && n==stop){
            int best=budget+1;
            Graph ex=last[0];
            for(auto& g:last) while(!sparse(g,one(n)-1,0,k,best)){best++;ex=g;}
            cout<<" "<<best<<" "<<encode(ex,n);
        }
        cout<<endl;
        if(last.empty()) break;
    }
}
