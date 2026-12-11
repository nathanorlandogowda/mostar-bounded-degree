exec(open('check.py').read().split('random.seed(1)')[0])
exec('import random\n' + open('check.py').read()[open('check.py').read().index('def tree_plus'):open('check.py').read().index('for it in range')])
random.seed(7); k=0
for it in range(15000):
    n=random.randint(2,40); adj=tree_plus(n,random.choice([0,1,n//4,n,3*n]),random.choice([3,3,4,5,40]))
    Ds=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        Ds.append(d)
    if min(Ds[0])<0: continue
    sig=[sum(r) for r in Ds]; r=min(range(n),key=sig.__getitem__)
    par={r:None}; q=[r]
    for x in q:
        for y in random.sample(list(adj[x]),len(adj[x])):
            if y not in par: par[y]=x; q.append(y)
    T=[1]*n
    for y in q[:0:-1]: T[par[y]]+=T[y]
    assert sum(T[c] for c in q[1:])==sig[r]
    P=0; negd=0
    for c in q[1:]:
        p=par[c]; D=sig[c]-sig[p]; d=n-abs(D)
        assert 2*T[c]<=n and D<=n-2*T[c]
        if D>0: P+=T[c]
        else: negd+=d
    assert 2*P >= sig[r]-negd/2
    S=sum(n-abs(sig[u]-sig[v]) for u in range(n) for v in adj[u] if u<v)
    assert S>=sig[r]; k+=1
print('all proof steps verified on',k,'random graphs')
