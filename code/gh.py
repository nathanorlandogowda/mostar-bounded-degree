import math, sys
def build(D,H):
    adj=[[]]; lvl=[[0]]
    def add(a,b): adj[a].append(b); adj[b].append(a)
    for d in range(1,H+1):
        cur=[]
        for p in lvl[-1]:
            k=D if d==1 else D-1
            for _ in range(k):
                adj.append([]); v=len(adj)-1; add(p,v); cur.append(v)
        lvl.append(cur)
    leaves=lvl[H]
    for i in range(0,len(leaves),D):
        grp=leaves[i:i+D]
        for _ in range(D-1):
            adj.append([]); g=len(adj)-1
            for u in grp: add(g,u)
    return adj
def stats(adj):
    n=len(adj); sig=[0]*n; dist=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        dist.append(d); sig[s]=sum(d)
    m=sum(len(a) for a in adj)//2; Mo=0
    for u in range(n):
        for v in adj[u]:
            if u<v: Mo+=abs(sig[u]-sig[v])
    return n,m,Mo,min(sig)
for D,Hs in ((3,range(3,10)),(4,range(3,7)),(5,range(3,6))):
    for H in Hs:
        n,m,Mo,sm=stats(build(D,H)); S=n*m-Mo; L=n*math.log(n,D-1)
        print(f"D={D} H={H} n={n} regular={2*m==D*n} S={S} sigma_min={sm} S/sigma_min={S/sm:.3f} sigma_min/(n log n)={sm/L:.3f} S/(n log n)={S/L:.3f}",flush=True)
