#!/usr/bin/env python3
# CAT-03, replication independante : meme domaine, autre programme (Python), radical de c par PARI (factor, premiers prouves).
# usage : cat03_pari.py T sortie [LO [HI]]
import sys, bisect
from itertools import combinations
from multiprocessing import Pool
T=int(sys.argv[1]); LO=int(sys.argv[3]) if len(sys.argv)>3 else 10**18; HI=int(sys.argv[4]) if len(sys.argv)>4 else 2**63
PR=[p for p in range(2,T+1) if all(p%q for q in range(2,int(p**.5)+1))]
def sqfree():
    out=[]
    def rec(i,m,ps):
        if m>1: out.append((m,tuple(ps)))
        for j in range(i,len(PR)):
            if m*PR[j]>T: break
            rec(j+1,m*PR[j],ps+[PR[j]])
    rec(0,1,[]); return out
def gen(S):
    L=[1]
    for p in S:
        N=[]
        for x in L:
            y=x*p
            while y<HI: N.append(y); y*=p
        L=N
    L.sort(); return L
pari=None
def work(job):
    global pari
    if pari is None:
        import cypari2; pari=cypari2.Pari(); pari.default("factor_proven",1)
    m,ps=job; hits=[]; ncand=0
    for k in range(len(ps)+1):
        for A in combinations(ps,k):
            B=tuple(p for p in ps if p not in A)
            LA,LB=gen(A),gen(B)
            for b in LB:
                if 2*b<=LO: continue
                for a in LA:
                    if a>=b: break
                    c=a+b
                    if c<LO or c>=HI: continue
                    ncand+=1
                    rc=1
                    for p in pari.factor(c)[0]: rc*=int(p)
                    if m*rc<c: hits.append((a,b,c,m*rc,m))
    return ncand,hits
if __name__=="__main__":
    jobs=sqfree(); tot=0; H=[]
    with Pool(4) as pool:
        for n,h in pool.imap_unordered(work,jobs,chunksize=1): tot+=n; H+=h
    H.sort(key=lambda t:(t[2],t[0]))
    with open(sys.argv[2],"w") as f:
        for t in H: f.write("%d %d %d %d %d\n"%t)
    print("T=%d m=%d candidats=%d hits=%d"%(T,len(jobs),tot,len(H)),file=sys.stderr)
