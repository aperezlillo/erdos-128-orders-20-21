#define main census_main
#include "fast.cpp"
#undef main
int w[25],N,K,D;
long long counts[26], tried[26];
bool complete(const Graph& g,int n,int left,int cost,U sel,U pool){
 if(!left)return true;
 EACH(i,(one(n)-1)^sel)if(left<=w[i]){
    int deg=0; EACH(j,sel&g[i])deg+=w[j];
    if(deg*left<=cost)return true;
 }
 while(pool){
    int i=bit(pool);
    pool^=one(i);
    int deg=0;EACH(j,sel&g[i])deg+=w[j];
    if(w[i]<left&&deg*w[i]<=cost&&complete(g,n,left-w[i],cost-deg*w[i],sel|one(i),pool))return true;
 }
 return false;
}
void search(const Graph& g,int n,int i,int left,int* deg){
 if(i==n){
   tried[n]++;
   if(complete(g,n,K,D-1,0,one(n)-1))return;
   if(!counts[n]++){
     cout<<"example ";
     cout<<N<<" "<<D<<" "<<encode(g,n)<<" ";
     for(int j=0;j<n;j++)cout<<(j?" ":"")<<w[j];
     cout<<endl;
   }
   return;
 }
 int cap=left;
 EACH(j,g[i])cap=min(cap,K-2-deg[j]);
 for(int a=i==n-1?left:0;a<=cap;++a){
    EACH(j,g[i])deg[j]+=a;
    w[i]=1+a;
    search(g,n,i+1,left-a,deg);
    EACH(j,g[i])deg[j]-=a;
 }
}
int main(int argc,char** argv){
 if(argc!=2)return 2;
 N=stoi(argv[1]);
 if(N!=22&&N!=24)return 2;
 K=N/2;D=N==22?9:11;
 vector<Graph> last(1);
 for(int n=2;n<=14;n++){
  Level next;
  for(auto& g:last){Extend e{g,&next,n-1,{},0,0,0}; e.run();}
  last=move(next.list);
  for(auto& g:last){
    int deg[MAXN]={};bool twins=false;
    for(int i=0;i<n;i++){deg[i]=pop(g[i]);for(int j=0;j<i;j++)if(g[i]==g[j])twins=true;}
    if(!twins)search(g,n,0,N-n,deg);
  }
  cout<<n<<" "<<last.size()<<" "<<tried[n]<<" "<<counts[n]<<endl;
 }
}
