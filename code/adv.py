import random, sys
def ratio(adj,n):
    D=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        if len(q)<n: return None
        D.append(d)
    sig=[sum(r) for r in D]; S=0
    for u in range(n):
        for v in adj[u]:
            if u<v: S+=n-abs(sig[u]-sig[v])
    return S/min(sig)
random.seed(int(sys.argv[1])); best=9
for n in (10,12,14,17,20,24):
    for rep in range(6):
        # start from random tree, hill-climb by flipping edges / rewiring
        adj=[set() for _ in range(n)]
        for v in range(1,n):
            u=random.randrange(v); adj[u].add(v); adj[v].add(u)
        cur=ratio(adj,n)
        for step in range(3000):
            u,v=random.sample(range(n),2); w=random.random()
            if v in adj[u]:
                if sum(len(a) for a in adj)//2<=n-1 and w<0.9: continue
                adj[u].discard(v); adj[v].discard(u)
            else: adj[u].add(v); adj[v].add(u)
            r=ratio(adj,n)
            if r is None or r>cur+(0.02 if random.random()<0.05 else 0):
                if v in adj[u]: adj[u].discard(v); adj[v].discard(u)
                else: adj[u].add(v); adj[v].add(u)
            else: cur=r
            best=min(best,cur)
    print('n',n,'best ratio so far',round(best,4),flush=True)
