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
#ifndef ORDER
#define ORDER 13
#endif
static_assert(ORDER == 13 || ORDER == 14);
constexpr int MAXN=ORDER;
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

constexpr int n=MAXN;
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
 // Fewer necessary clauses suffice for the weaker order-14 target.
 if(n==14&&out.size()>=64)return;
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
using V=vector<U>;
using C=vector<V>;
C reduce(C cl){
    C out;
    sort(cl.begin(),cl.end(),[](auto& a,auto& b){
        return a.size()!=b.size()?a.size()<b.size():a<b;
    });
    for(auto& c:cl){
        bool skip=false;
        for(auto& d:out) if(includes(c.begin(),c.end(),d.begin(),d.end())){skip=true;break;}
        if(!skip)out.push_back(c);
    }
    return out;
}
#include <numeric>
struct Rec{
 Graph g; int ef;
 C cl,penalty; V inds;
 vector<int> idx,order[4];
 long long limit=0,nodes=0;
 int score[1<<n]={};
 bool used[1<<n]={},skip[1<<n]={};
 int goal;
 Rec(Graph g,int goal):g(g),goal(goal) {
    ef=induced(g,full);for(U i=1;i<=full;i++)if(!induced(g,i)){inds.push_back(i);score[i]=pop(i);}
    rainbow(g,inds,full,0,0,0,0,cl);cl=reduce(cl);idx.resize(cl.size());iota(idx.begin(),idx.end(),0);
    // Only the left penalty search uses single-vertex support clauses.
    // Their witnesses need not have four or more elements.
    penalty=cl;
    for(int j=0;j<n;j++){
        V support;for(U i:inds)if(i&one(j))support.push_back(i);
        penalty.push_back(move(support));
    }
    for(auto& o:order)o=idx;
    reverse(order[1].begin(),order[1].end());
    int hits[1<<n]={};
    for(auto &c:cl)for(U i:c)hits[i]++;
    for(int p=2;p<4;p++){
        vector<int> val(cl.size());
        for(int k:idx)for(U i:cl[k])val[k]+=p==2?hits[i]:1000/hits[i];
        sort(order[p].begin(),order[p].end(),[&](int i,int j){return val[i]!=val[j]?val[i]<val[j]:i<j;});
    }

 }
 // An upper bound, returning the target on early success.
 int bd(int base){
    // Number of matched left labels at each positive score threshold.
    int hist[n+1]={},w[1<<n]={},t[n+1]={};U touches[n+1]={};
    for(U i:inds)if(score[i]>0)hist[score[i]]++,touches[score[i]]|=i;else w[i]=-score[i];
    int pos=0;
    for(int j=n-1;j>=0;j--){hist[j]+=hist[j+1];touches[j]|=touches[j+1];t[j]=min(hist[j+1],pop(touches[j+1]));pos+=t[j];}
    if(base+pos<=goal)return goal;

    // Subtract a packing of the compulsory negative costs.
    // The four passes are alternatives, never added to one another.
    int orig=base;
    for(int pass=0;pass<(base+pos>goal+30?1:4);pass++) {
        int now=orig;
        if(pass)for(U i:inds)w[i]=max(0,-score[i]);
        for(int p:order[pass]){
          const auto& c=cl[p];int a=1000000;
          for(U i:c){a=min(a,w[i]);if(!a)break;}
          if(a){now-=a;for(U i:c)w[i]-=a;}
          if(now+pos<=goal)return goal;
        }
        base=min(base,now);
    }
    // Matched cheap witnesses occupy up to seven certified slots.
    for(int j=0;j<=6;j++)if(t[j]){
      bool v[1<<n]={};int k=0;
      for(auto& c:cl){
        bool ok=true;for(U i:c)if(v[i]||score[i]>j){ok=false;break;}
        if(ok){for(U i:c)v[i]=true;k++; if(k==7)break;}
      }
      pos-=max(0,k+t[j]-n);
      if(base+pos<=goal)return goal;
    }
    return base+pos;
 }
 // Apply the bound in reverse using actual selected left labels.
 bool reverse_upper(const bool* take){
    int base=ef; V x;
    for(U i:inds)if(take[i]){x.push_back(i);base+=pop(i);}
    int hist[n+1]={};int prices[1<<n]={};
    for(U i:inds){
        int w=pop(i);
        for(U j:x)w-=(i&j)!=0;
        if(w>0&&!skip[i])hist[w]++;
        if(w<0){
            if(used[i])base+=w;
            else prices[i]=-w;
        }
    }
    for(int j=n,slots=n;j&&slots;j--){
        int z=min(hist[j],slots);slots-=z;base+=j*z;
    }
    if(base<=goal)return true;
    // Q already hits the original clauses. Account for singleton support.
    for(int j=0;j<n;j++){
        int least=100000;
        for(U i:penalty[cl.size()+j])if(!skip[i])least=min(least,prices[i]);
        if(least){
            base-=least;
            if(base<=goal)return true;
            for(U i:penalty[cl.size()+j])if(!skip[i])prices[i]-=least;
        }
    }
    return false;
 }
 // Test the residual weighted hitting-set problem on the left.
 // All branches include one actual witness of the indicated unhit clause.
 bool cost(int allowance,bool* take, int& count) {
    if(allowance<0)return true;
    if(++count>20000)return false;
    int w[1<<n]={};
    for(U i:inds)w[i]=max(0,-score[i]);
    int residual=allowance;
    int id=-1,mn=10000;
    for(int k=0;k<int(penalty.size());k++) {
        bool hit=false;int a=1000000,ct=0;
        for(U i:penalty[k]){
            if(take[i]){hit=true;break;}
            if(-score[i]<=allowance){ct++;a=min(a,w[i]);}
        }
        if(hit)continue;
        if(!ct)return true;
        if(a){residual-=a;if(residual<0)return true;
            for(U i:penalty[k])if(-score[i]<=allowance)w[i]-=a;}
        if(ct<mn){mn=ct;id=k;}
    }
    if(id==-1)return reverse_upper(take);
    for(U i:penalty[id])if(-score[i]<=allowance){
        take[i]=true;
        bool ok=cost(allowance+min(0,score[i]),take,count);
        take[i]=false;
        if(!ok)return false;
    }
    return true;
 }
 bool exact_penalty(int base){
    // Independent fallback, recomputing the top n without any rank discount.
    int hist[n+1]={};for(U i:inds)if(score[i]>0)hist[score[i]]++;
    for(int j=n,slots=n;j&&slots;j--){
        int z=min(hist[j],slots);slots-=z;base+=j*z;
    }
    int count=0;bool take[1<<n]={};
    return cost(base-goal-1,take,count);
 }
 bool rec(int base,int depth){
    if(++nodes>limit)return false;
    int b=bd(base);if(b<=goal)return true;
    int id=-1,mn=1000000;
    for(int i:idx){int ct=0;bool hit=false;
       for(U s:cl[i]){if(used[s]){hit=true;break;}if(!skip[s])ct+=10+pop(s);if(ct>=mn)break;}
       if(!hit&&ct<mn){mn=ct;id=i;if(!mn)return true;}
    }
    if(id==-1){
        if(exact_penalty(base))return true;
        // Try certificates for subsets of the selected right labels.
        V pool;
        for(U i:inds)if(used[i])pool.push_back(i);
        while(pool.size()>1){
            int low=100000; U win=0;
            for(U s:pool){
                for(U i:inds)score[i]+=(i&s)!=0;
                int val=bd(base-pop(s));
                for(U i:inds)score[i]-=(i&s)!=0;
                if(val<low){low=val;win=s;}
                if(low<=goal)break;
            }
            if(low<=goal){
                for(U s:inds)if(used[s]&&find(pool.begin(),pool.end(),s)==pool.end())
                    for(U i:inds)score[i]-=(i&s)!=0;
                return true;
            }
            pool.erase(find(pool.begin(),pool.end(),win));
            base-=pop(win);
            for(U i:inds)score[i]+=(i&win)!=0;
        }
        return false;
    }
    // Split on the first actually present option. The skipped earlier
    // options are restored after all children have succeeded.
    V chosen;
    for(U s:cl[id])if(!skip[s]){
       used[s]=true;
       for(U i:inds)score[i]-=(i&s)!=0;
       if(!rec(base+pop(s),depth+1))return false;
       used[s]=false;skip[s]=true;chosen.push_back(s);
       for(U i:inds)score[i]+=(i&s)!=0;
    }
    for(U s:chosen)skip[s]=false;
    return true;
 }
};

int main(){
    constexpr int target = n==13 ? 37 : 109;
    constexpr long long budget = 10000000;
    vector<Graph> last=saturated();
    Level all;
    for(auto& g:last)if(!three(g,full))all.insert(g,n);
    int searched=0, direct=0, impossible=0, open=0;
    long long visits=0;
    for(size_t k=0;k<all.list.size();k++){
        Graph g=all.list[k]; 
        for(int i=0;i<n;i++)EACH(j,g[i]&(one(i)-1)){
            Graph h=g; h[i]^=one(j);h[j]^=one(i);
            if(!three(h,full))all.insert(h,n);
        }
        int sizes[n+1]={};
        for(U s=1;s<=full;++s)if(!induced(g,s))sizes[pop(s)]++;
        int z=induced(g,full);
        for(int u=n,t=n;u>0&&t>0;u--){int m=min(t,sizes[u]);z+=m*u;t-=m;}
        if(z<=target){direct++;continue;}
        Rec p(g,target);
        if(!p.cl.empty() && p.cl.front().empty()){impossible++;continue;}
        ++searched;
        p.limit=budget;
        bool ok=p.rec(p.ef,0);
        visits+=p.nodes;
        if(!ok){
            ++open;
            cout<<"unresolved "<<k<<" "<<(p.nodes>budget?"budget":"leaf")<<" nodes "<<p.nodes;
            for(U v:g)cout<<" "<<v;
            cout<<endl;
        }
    }
    cout<<"order "<<n<<" target "<<target<<" saturated "<<last.size()<<" non3 "<<all.list.size()
        <<" direct "<<direct<<" empty "<<impossible<<" search "<<searched<<" nodes "<<visits<<" unresolved "<<open<<endl;
    if(last.size()!=(n==13?392:1274) || all.list.size()!=(n==13?1110:76261))return 2;
    return open ? 1 : 0;
}
