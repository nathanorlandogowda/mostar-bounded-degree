"""The graph G(Delta,n) of the lower-bound theorem (paper.tex, Section 'every order')."""
def piece(D,h):
    """Q_h: complete (D-1)-ary tree of depth h; leaves cut into consecutive blocks of D (last may be smaller);
    each block gets D-1 cap vertices joined to all leaves of the block. Vertex 0 is the root."""
    b=D-1; E=[]; level=[0]; n=1
    for _ in range(h):
        new=[]
        for p in level:
            for _ in range(b): E.append((p,n)); new.append(n); n+=1
        level=new
    blocks=[level[i:i+D] for i in range(0,len(level),D)]
    caps=[]
    for B in blocks:
        for _ in range(b):
            for a in B: E.append((a,n))
            caps.append(n); n+=1
    return n,E,level,blocks,caps
def size(D,h):
    b=D-1; L=b**h
    return (b**(h+1)-1)//(b-1) + b*((L+D-1)//D)
def parts(D,n):
    hs=[]; R=n
    while R>=size(D,1)+1:
        h=1
        while size(D,h+1)+1<=R: h+=1
        hs.append(h); R-=size(D,h)+1
    return hs,R
def build(D,n):
    hs,r=parts(D,n); k=len(hs); E=[]; N=k+r        # path vertices are 0..k+r-1
    for i in range(k+r-1): E.append((i,i+1))
    for i,h in enumerate(hs):
        m,F,*_=piece(D,h)
        E.append((i,N)); E.extend((u+N,v+N) for u,v in F); N+=m
    assert N==n
    return E
