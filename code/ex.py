import sys
def parse(s,n):
    adj=[[] for _ in range(n)]; k=ord(s[0])-63 if False else None
    return adj
def g6(line):
    line=line.strip(); n=ord(line[0])-63; bits=[]
    for ch in line[1:]:
        v=ord(ch)-63
        bits+=[(v>>i)&1 for i in range(5,-1,-1)]
    adj=[[] for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i].append(j); adj[j].append(i)
            k+=1
    return adj
best=9; cnt=0; worst=None
for line in sys.stdin:
    adj=g6(line); n=len(adj); D=[]
    for s in range(n):
        d=[-1]*n; d[s]=0; q=[s]
        for x in q:
            for y in adj[x]:
                if d[y]<0: d[y]=d[x]+1; q.append(y)
        D.append(d)
    sig=[sum(r) for r in D]; S=0
    for u in range(n):
        for v in adj[u]:
            if u<v: S+=n-abs(sig[u]-sig[v])
    r=S/min(sig); cnt+=1
    if r<best: best=r; worst=line.strip()
print('connected graphs',cnt,'min S/s_min =',best,'attained by',worst)
