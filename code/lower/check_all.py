"""Exact Mo of G(Delta,n) for EVERY n in [2*Delta, N], twice: (1) here, sum |sigma(u)-sigma(v)| with numba BFS;
(2) mo_def.exe, the definition itself. Prints max deficit/(n log2 n).  usage: check_all.py Delta N"""
import sys, subprocess, math
import numpy as np
from numba import njit
from graph import build, parts
@njit(cache=True)
def mo_sigma(n,start,adj,U,V):
    sig=np.zeros(n,np.int64); d=np.empty(n,np.int32); q=np.empty(n,np.int32)
    for s in range(n):
        d[:]=-1; d[s]=0; q[0]=s; t=1; h=0
        while h<t:
            x=q[h]; h+=1
            for i in range(start[x],start[x+1]):
                y=adj[i]
                if d[y]<0: d[y]=d[x]+1; q[t]=y; t+=1
        if t!=n: return -1
        sig[s]=d.sum()
    tot=0
    for i in range(U.size): tot+=abs(sig[U[i]]-sig[V[i]])
    return tot
def csr(n,E):
    e=np.array(E,np.int32); U=e[:,0]; V=e[:,1]
    src=np.concatenate([U,V]); dst=np.concatenate([V,U]); o=np.argsort(src,kind='stable')
    deg=np.bincount(src,minlength=n); start=np.zeros(n+1,np.int64); start[1:]=np.cumsum(deg)
    return start,dst[o],U,V,int(deg.max()),int(deg.sum())
D=int(sys.argv[1]); N=int(sys.argv[2])
P=subprocess.Popen(['./mo_def.exe'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
best=(0,0); bad=0; dfc=0; cnt=0; marks={}
for n in range(2*D,N+1):
    E=build(D,n); start,adj,U,V,md,degsum=csr(n,E)
    m1=mo_sigma(n,start,adj,U,V)
    P.stdin.write(f"{D} {n} {len(E)} "+" ".join(f"{u} {v}" for u,v in E)+"\n"); P.stdin.flush()
    n2,m2,md2,conn=map(int,P.stdout.readline().split())
    if not(n2==n and m1==m2 and md==md2<=D and conn==1): bad+=1
    ratio=(D/2*n*n-m1)/(n*math.log2(n)); cnt+=1
    if ratio>best[0]: best=(ratio,n)
    dfc=max(dfc,(D*n-degsum)/math.log2(n))
    if n%250==0 or n==N: print(f"  n={n} pieces={parts(D,n)[0]} r={parts(D,n)[1]} Mo={m1} D(n)/(n log2 n)={ratio:.3f}",flush=True)
P.stdin.close()
print(f"Delta={D} n={2*D}..{N}: {cnt} graphs, failures={bad}, max D(n)/(n log2 n)={best[0]:.3f} at n={best[1]}, max degree-deficiency/log2 n={dfc:.2f}")
