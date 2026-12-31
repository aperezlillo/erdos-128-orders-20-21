#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <bits/stdc++.h>
using namespace std;
using G=vector<int>;
int popc(int x){return __builtin_popcount(x);}
int n;
bool has(int x,int v){return x & (1<<v);}
int excl(int x){return ((1<<n)-1)^x;}
int low(int x){return __builtin_ctz(x);}
bool valid(const G&g,bool sat){
 for(int i=0;i<n;i++){
   assert(!has(g[i],i) && g[i]>=0 && g[i]<(1<<n));
   int two=0;
   for(int j=0;j<n;j++){
     assert(has(g[i],j)==has(g[j],i));
     if(has(g[i],j)) two|=g[j];
   }
   if(two&g[i])return false;
   if(sat && excl(two|g[i]|(1<<i)))return false;
 }
 return true;
}
bool color3(const G&g){
 for(int A=1;A<(1<<n);A+=2){
    bool ok=true;
    for(int bits=A;bits;bits=bits&(bits-1)) if(g[low(bits)]&A){ok=false;break;}
    if(!ok) continue;
    int p=0,q=0,rem=excl(A);
    while(rem&&ok){
      int border=rem&-rem;
      while(border){
         int bit=border&-border, v=low(bit);
         if(!((p|q)&bit))p|=bit;
         if((p&bit)&& (g[v]&p)){ok=false;break;}
         if((q&bit)&& (g[v]&q)){ok=false;break;}
         border^=bit;rem^=bit;
         if(p&bit)q|=g[v]&rem;
         else p|=g[v]&rem;
         border|=g[v]&rem;
      }
    }
    if(ok)return true;
 }
 return false;
}
int sig(const G&g,int i){
 int x=popc(g[i]);
 for(int b=g[i];b;b&=b-1)x+=32*(1<<(popc(g[low(b)])));
 return x;
}
G signature(const G&g){
 G z;
 for(int i=0;i<n;i++)z.push_back(sig(g,i));sort(z.begin(),z.end());return z;
}
bool iso(const G&g,const G&h,G&pi,int freeA,int freeB){
 if(!freeA){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(has(g[i],j)!=has(h[pi[i]],pi[j]))return false;
    return true;
 }
 int best=INT_MAX,u=-1,poss=0;
 for(int a=freeA;a;a&=a-1){
   int i=low(a),choices=0,expected=0;
   for(int b=(g[i]&excl(freeA));b;b&=b-1)expected|=1<<pi[low(b)];
   for(int b=freeB;b;b&=b-1){
      int j=low(b);
      if(popc(g[i])==popc(h[j]) && ((h[j]&excl(freeB))==expected))choices|=1<<j;
   }
   if(!choices)return false;
   if(popc(choices)<best){best=popc(choices);u=i;poss=choices;}
 }
 for(int b=poss;b;b&=b-1){
    pi[u]=low(b);
    if(iso(g,h,pi,freeA^(1<<u),freeB^(1<<pi[u])))return true;
 }
 return false;
}
struct L {
 vector<G> graphs;
 map<G,vector<G>> buckets;
 bool occurs(const G&g){
  G pi(n);
  for(auto&h:buckets[signature(g)])if(iso(g,h,pi,excl(0),excl(0)))return true;
  return false;
 }
 void add(G g){assert(!occurs(g));graphs.push_back(g);buckets[signature(g)].push_back(g);}
};
int main(){
 ifstream sat("levels.txt"),all("all.txt");
 n=1;L prev;prev.add(G(1,0));
 for(n=2;n<=ORDER;n++){
    int k,t;assert(sat>>k>>t);assert(k==n);L next;
    for(int i=0;i<t;i++){G g(n);for(int&v:g)assert(sat>>v);assert(valid(g,true));next.add(g);}
    for(auto g:prev.graphs)for(int mask=0;mask<(1<<(n-1));mask++){
       G h(n);h[n-1]=mask;
       for(int u=0;u<n-1;u++){
          if(has(mask,u))h[u]|=1<<(n-1);
          for(int v=0;v<n-1;v++)if(has(g[u],v)&&!(has(mask,u)&&has(mask,v)))h[u]|=1<<v;
       }
       if(valid(h,true))assert(next.occurs(h));
    }
    prev=move(next);cerr<<n<<" "<<t<<endl;
 }
 n=ORDER;
 L hard;for(int i=0;i<(ORDER==13?1110:76261);i++){G g(n);for(int&v:g)assert(all>>v);assert(valid(g,false));assert(!color3(g));hard.add(g);}
 int hardsat=0,edge=0;
 for(auto&g:prev.graphs)if(!color3(g)){assert(hard.occurs(g));hardsat++;}
 for(auto&g:hard.graphs)for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(has(g[i],j)){
    G h=g;h[i]^=1<<j;h[j]^=1<<i;
    if(!color3(h)){assert(hard.occurs(h));edge++;}
 }
 cerr<<hardsat<<" saturated, "<<edge<<" retained deletions; closure verified\n";
}
