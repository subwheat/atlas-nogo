#!/usr/bin/env python3
"""ATLAS F2, etape 22. Chiffres verticaux par groupe (p, sigma, n).
Pour chaque groupe : m = nombre de departs candidats, K = nombre de chiffre nul,
histogramme des multiplicites N(a) du chiffre a (par depart, a pris dans F_p),
et taille C_tout de la plus grande composante non bipartie du graphe a toutes
les etiquettes (calculee par parcours, sans utiliser le lemme).
Generateur et chiffre repris de energie.py (etape 19). Fenetre p dans (H/2, H]."""
import sys, csv
from math import gcd, isqrt, log
from collections import Counter
from multiprocessing import Pool

from FA59_energie import power_trace, gen_trace, deps, primes, lucasU

def composante_non_bip(L,N,n,p):
    """Graphe complet des etiquettes : sommets (k,i), i=+-1, chiffre i*e, indice i*j.
    Arete si departs distincts, somme des chiffres nulle, somme d'indices d'ordre > 2 dans Z/n."""
    d=N//(2*n)
    par={}
    for k,t in enumerate(L):
        for i in (1,-1):
            par.setdefault((i*t[1])%p,[]).append((k,i))
    best=0
    for a,A in par.items():
        if a> (p-a)%p: continue
        B=par.get((-a)%p,[])
        if len(A)+len(B)<3: continue
        verts=list(dict.fromkeys(A+B))
        adj={v:[] for v in verts}
        for v in A:
            for w in B:
                if v[0]==w[0]: continue
                J=(v[1]*L[v[0]][0]+w[1]*L[w[0]][0])//d % n if (v[1]*L[v[0]][0]+w[1]*L[w[0]][0])%d==0 else None
                assert J is not None
                if (2*J)%n==0: continue
                adj[v].append(w); adj[w].append(v)
        col={}
        for r in verts:
            if r in col: continue
            comp=[r]; col[r]=0; odd=False
            for u in comp:
                for v in adj[u]:
                    if v not in col: col[v]=1-col[u]; comp.append(v)
                    elif col[v]==col[u]: odd=True
            if odd:
                assert a==0
                best=max(best,len(comp))
    return best

def un_premier(args):
    H,p,V,NH,hi=args
    P=p*p; rows=[]
    for sigma in (1,-1):
        N=p-sigma
        zg=gen_trace(p,N)
        y=[2,zg];u=[0,1]
        for j in range(2,N//2+1):
            y.append((zg*y[-1]-y[-2])%p);u.append((zg*u[-1]-u[-2])%p)
        index={y[j]:j for j in range(N//2+1)}
        groups={}
        for q,m,c,d in V:
            if c%p==0:continue
            z=2*d*pow(c,-1,p)%p
            j=index.get(z)
            if j is None or j==0 or 2*j==N:continue
            n=N//gcd(N,2*j)
            if n*n<=H or n>hi:continue
            zt=power_trace(y[j],p,P)
            zd=2*d*pow(c,-1,P)%P
            eps=((zd-zt)//p)%p
            e=eps*pow(u[j],-1,p)%p
            groups.setdefault(n,[]).append((j,e,q,m,c,d))
        for n,L in groups.items():
            K=sum(1 for t in L if t[1]==0)
            for t in L:
                if t[1]==0: assert lucasU(t[4],t[5],n,p**3)%P==0
            cnt=Counter(t[1] for t in L)
            # multiplicites par chiffre non nul, puis par classe {a,-a}
            h1=Counter(v for a,v in cnt.items() if a)
            cl=Counter()
            for a,v in cnt.items():
                if a: cl[min(a,p-a)]+=v
            h2=Counter(cl.values())
            C=composante_non_bip(L,N,n,p)
            assert C==(2*K if K>=3 else 0) or K>=3   # lemme A, hors etiquettes d'ordre <= 2
            rows.append([H,p,sigma,n,len(L),K,C,
                         h1[1],h1[2],h1[3],sum(v for k,v in h1.items() if k>=4),max(h1,default=0),
                         h2[2],h2[3],sum(v for k,v in h2.items() if k>=4),max(h2,default=0)])
    return rows

if __name__=='__main__':
    H=int(sys.argv[1]); V=deps(H); NH=len(V); hi=H**(9/11)
    ps=primes(H//2,H)
    with Pool(4) as pool, open(f'chiffres_{H}.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow("H p sigma n m K C_tout a1 a2 a3 a4plus amax cl2 cl3 cl4plus clmax".split())
        for rows in pool.imap(un_premier,[(H,p,V,NH,hi) for p in ps],chunksize=4):
            w.writerows(rows)
    print("FIN",H,NH,len(ps))
