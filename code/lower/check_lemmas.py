"""Every lemma of the lower-bound proof, checked exhaustively on the pieces Q_h."""
from graph import piece, size
def run(D,h):
    b=D-1; n,E,leaves,blocks,caps=piece(D,h)
    A=[[] for _ in range(n)]
    for u,v in E: A[u].append(v); A[v].append(u)
    def bfs(s):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in A[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        return d
    d=[bfs(s) for s in range(n)]
    t=(b**(h+1)-1)//(b-1); T=range(t)
    par=[None]*t; lev=[0]*t; kids=[[] for _ in T]
    for u,v in E:
        if u<t and v<t: par[v]=u; lev[v]=lev[u]+1; kids[u].append(v)
    anc=[]                                   # root path of x
    for x in T: anc.append([x] if par[x] is None else anc[par[x]]+[x])
    def lca_lev(x,y):
        k=0
        while k<min(len(anc[x]),len(anc[y])) and anc[x][k]==anc[y][k]: k+=1
        return k-1
    dT=[[lev[x]+lev[y]-2*lca_lev(x,y) for y in T] for x in T]
    block={a:i for i,B in enumerate(blocks) for a in B}
    # Lemma A: one jump suffices
    for x in T:
        best=[dT[x][y] for y in T]
        near=[min(dT[x][a]+2 for a in B if a!=a2) if len(B)>1 else 10**9 for B in blocks for a2 in B]  # per target leaf a2
        order=[a2 for B in blocks for a2 in B]
        for a2,c in zip(order,near):
            for y in T:
                if c+dT[a2][y]<best[y]: best[y]=c+dT[a2][y]
        assert all(best[y]==d[x][y] for y in T),('lemmaA',D,h,x)
    tau=lambda s:(b**(s+1)-1)//(b-1) if s>=0 else 0
    sub=[[w for w in T if x in anc[w]] for x in T]
    N=[0]*t; sumNT=0; sumN=0
    for x in T:
        if x==0: continue
        q=par[x]; W=[w for w in range(n) if d[w][x]<d[w][q]]
        N[x]=len(W); NT=sum(w<t for w in W); sumNT+=NT; sumN+=len(W)
        assert len(W)<=D*NT,('lemmaD',D,h,x)
        Tx=set(sub[x]); out={a2 for a in leaves if a in Tx for a2 in blocks[block[a]] if a2 not in Tx}
        assert NT<=len(Tx)+sum(tau(lev[x]-2-lca_lev(x,a2)) for a2 in out),('lemmaB',D,h,x)
    assert sumNT<=h*t+4*(b+1)*h*b**h,('lemmaC',D,h)
    # Lemma E and Phi
    capsum=0
    for i,B in enumerate(blocks):
        lc=min(lca_lev(B[0],a) for a in B) if len(B)>1 else h
        XB={x for a in B for x in anc[a][lc+1:]}
        for g in caps[i*b:(i+1)*b]:
            for a in B:
                ng=sum(d[w][g]<d[w][a] for w in range(n))
                assert ng<=1+sum(N[x] for x in XB),('lemmaE',D,h,i)
                capsum+=ng
    Phi=sumN+capsum
    c=(2*D*D-2*D+1)*D*(4*D+1)+D
    assert Phi<=c*h*n,('Phi',D,h)
    print(f"Delta={D} h={h} |Q|={n}: lemmas A-E hold; sumN_T/(h|T|)={sumNT/(h*t):.3f}  Phi/(h|Q|)={Phi/(h*n):.3f}",flush=True)
for D,H in ((3,9),(4,6),(5,5),(6,4),(7,3)):
    for h in range(1,H+1): run(D,h)
