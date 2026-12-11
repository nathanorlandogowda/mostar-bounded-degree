import random, itertools
def stats(adj):
    n=len(adj); D=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        if len(q)<n: return None
        D.append(d)
    sig=[sum(r) for r in D]; m=0; Mo=0
    for u in range(n):
        for v in adj[u]:
            if u<v:
                a=sum(D[u][w]<D[v][w] for w in range(n)); b=sum(D[v][w]<D[u][w] for w in range(n))
                assert sig[u]-sig[v]==b-a
                m+=1; Mo+=abs(a-b)
    return n,m,Mo,min(sig)
random.seed(1); tested=0; worst=9e9
def tree_plus(n,extra,D):
    adj=[set() for _ in range(n)]
    for v in range(1,n):
        c=[u for u in range(max(0,v-random.choice([2,5,n])),v) if len(adj[u])<D] or [u for u in range(v) if len(adj[u])<D]
        u=random.choice(c); adj[u].add(v); adj[v].add(u)
    for _ in range(extra):
        u,v=random.sample(range(n),2)
        if len(adj[u])<D and len(adj[v])<D: adj[u].add(v); adj[v].add(u)
    return adj
for it in range(20000):
    n=random.randint(2,40); D=random.choice([3,3,4,5,40])
    r=stats(tree_plus(n,random.choice([0,1,n//4,n,3*n]),D))
    if r is None: continue
    n,m,Mo,smin=r; tested+=1
    assert Mo <= n*m - smin/2, r
    if smin: worst=min(worst,(n*m-Mo)/smin)
# all graphs on <=7 vertices
for n in range(2,8):
    E=list(itertools.combinations(range(n),2))
    for mask in range(1<<len(E)):
        adj=[set() for _ in range(n)]
        for i,(u,v) in enumerate(E):
            if mask>>i&1: adj[u].add(v); adj[v].add(u)
        r=stats(adj)
        if r is None: continue
        _,m,Mo,smin=r; tested+=1
        assert Mo <= n*m - smin/2, r
        worst=min(worst,(n*m-Mo)/smin)
print('graphs tested',tested,'violations 0; smallest observed (nm-Mo)/smin =',round(worst,3))
