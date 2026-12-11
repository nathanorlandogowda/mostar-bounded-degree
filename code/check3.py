import random
src=open('check.py').read()
exec(src[src.index('def tree_plus'):src.index('for it in range')].replace('def tree_plus','def tree_plus'))
random.seed(11)
bad_edge=0; bad_tree=0; bad_all=0; tot=0; edges=0
for it in range(20000):
    n=random.randint(3,36); adj=tree_plus(n,random.choice([0,1,n//4,n,3*n]),random.choice([3,3,4,5,40]))
    Ds=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        Ds.append(d)
    sig=[sum(r) for r in Ds]; r=min(range(n),key=sig.__getitem__)
    for trial in range(3):
        par={r:None}; q=[r]
        for x in q:
            for y in random.sample(sorted(adj[x]),len(adj[x])):
                if y not in par: par[y]=x; q.append(y)
        T=[1]*n
        for y in q[:0:-1]: T[par[y]]+=T[y]
        st=0
        for c in q[1:]:
            p=par[c]; d=n-abs(sig[c]-sig[p]); edges+=1
            if d<2*T[c]: bad_edge+=1
            st+=d
        tot+=1
        if st<2*sig[r]: bad_tree+=1
    S=sum(n-abs(sig[u]-sig[v]) for u in range(n) for v in adj[u] if u<v)
    if S<2*sig[r]: bad_all+=1
print('graphs',tot,'| tree edges with d<2T:',bad_edge,'of',edges,'| BFS-tree-only sum < 2*s_min:',bad_tree,'| full S < 2 s_min:',bad_all)
