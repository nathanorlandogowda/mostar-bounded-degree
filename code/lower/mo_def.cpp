// Independent check: Mo from the definition (n_u, n_v counted from a BFS distance matrix).
// stdin: repeated "D n m  u v ..." ; stdout: "n mo maxdeg connected"
#include <cstdio>
#include <vector>
#include <algorithm>
int main(){
  int D,n,m;
  while(scanf("%d %d %d",&D,&n,&m)==3){
    std::vector<std::pair<int,int>> E(m); std::vector<std::vector<int>> A(n);
    for(auto&e:E){ if(scanf("%d %d",&e.first,&e.second)!=2) return 1; A[e.first].push_back(e.second); A[e.second].push_back(e.first);}
    std::vector<short> d((size_t)n*n,-1); std::vector<int> q(n); int conn=1;
    for(int s=0;s<n;s++){ short*ds=&d[(size_t)s*n]; ds[s]=0; q[0]=s; int t=1;
      for(int h=0;h<t;h++){int x=q[h]; for(int y:A[x]) if(ds[y]<0){ds[y]=ds[x]+1;q[t++]=y;}}
      if(t!=n) conn=0; }
    size_t md=0; for(auto&a:A){ md=std::max(md,a.size()); std::vector<int> c=a; std::sort(c.begin(),c.end()); if(std::adjacent_find(c.begin(),c.end())!=c.end()) conn=0; }
    long long mo=0;
    for(auto&e:E){ const short*du=&d[(size_t)e.first*n],*dv=&d[(size_t)e.second*n]; int a=0,b=0;
      for(int w=0;w<n;w++){ a+=du[w]<dv[w]; b+=dv[w]<du[w]; }
      mo+= a>b? a-b : b-a; }
    printf("%d %lld %d %d\n",n,mo,(int)md,conn); fflush(stdout);
  }
}
