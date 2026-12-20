#!/usr/bin/env python3
"""Application du plan PREREG_SIGNAL_MEET. Exploration 2^15..2^17, validation 2^18."""
import csv, sys
from math import sqrt, exp, log, lgamma, isqrt
from collections import Counter, defaultdict
import numpy as np
from scipy.stats import chi2, poisson
from FA59_energie import primes

EXPLO=[32768,65536,131072]; VALID=[262144]
VARS=["D1","D2","D3a","D3b","P1","P2","P3","P4"]

def charge(H):
    dep=list(csv.DictReader(open(f'departs_{H}.csv')))
    E=np.load(f'cases_{H}.npy')
    ev=list(csv.DictReader(open(f'evenements_{H}.csv')))
    pr=list(csv.DictReader(open(f'premiers_{H}.csv')))
    return dep,E,ev,pr

def sonde_bins(cell,octv):
    return {"P1":cell//8,"P2":(cell%8)//2,"P3":octv,"P4":cell%2}

def tables(H):
    """attendu et observe par variable et par case"""
    dep,E,ev,pr=charge(H)
    Et={v:Counter() for v in VARS}; Ot={v:Counter() for v in VARS}
    Edep=E.sum(axis=(1,2))
    for r,e in zip(dep,Edep):
        for v in ("D1","D2","D3a","D3b"): Et[v][int(r[v])]+=e
    Ecell=E.sum(axis=0)   # 16 x 3
    for cell in range(16):
        for o in range(3):
            for v,b in sonde_bins(cell,o).items(): Et[v][b]+=Ecell[cell,o]
    for r in ev:
        d=dep[int(r['i'])]
        for v in ("D1","D2","D3a","D3b"): Ot[v][int(d[v])]+=1
        for v,b in sonde_bins(int(r['sonde']),int(r['octave'])).items(): Ot[v][b]+=1
    return Et,Ot,dep,E,ev,pr

def somme(listes):
    out={v:Counter() for v in VARS}
    for t in listes:
        for v in VARS: out[v].update(t[v])
    return out

def fusion(E,O,ref=None):
    """fusionne les cases d'attendu < 5 (selon ref si donne) en 'autres'"""
    ref=E if ref is None else ref
    petites={b for b in set(E)|set(ref) if ref.get(b,0)<5}
    e=Counter();o=Counter()
    for b in set(E)|set(O):
        k='autres' if b in petites else b
        e[k]+=E.get(b,0);o[k]+=O.get(b,0)
    return e,o,petites

res={}
T={H:tables(H) for H in EXPLO+VALID}
Eex=somme([T[H][0] for H in EXPLO]); Oex=somme([T[H][1] for H in EXPLO])
Eva=somme([T[H][0] for H in VALID]); Ova=somme([T[H][1] for H in VALID])
print("== Totaux")
for nom,Hs in (("exploration",EXPLO),("validation",VALID)):
    Etot=sum(T[H][3].sum() for H in Hs); Otot=sum(len(T[H][4]) for H in Hs)
    print(f"{nom}: observes {Otot}, attendus {Etot:.1f}, z = {(Otot-Etot)/sqrt(Etot):+.2f}")
for H in EXPLO+VALID:
    print(f"  H={H}: observes {len(T[H][4])}, attendus {T[H][3].sum():.1f}")

print("\n== 1. Chi-deux par variable (seuil exploration 0,05/8 = 0,00625)")
poids={}
for v in VARS:
    e,o,petites=fusion(Eex[v],Oex[v])
    x=sum((o[b]-e[b])**2/e[b] for b in e if e[b]>0); df=len([b for b in e if e[b]>0]); pv=chi2.sf(x,df)
    e2,o2,_=fusion(Eva[v],Ova[v],ref=Eex[v])
    bs=[b for b in e if e[b]>0 and e2.get(b,0)>0]
    x2=sum((o2[b]-e2[b])**2/e2[b] for b in bs); pv2=chi2.sf(x2,len(bs))
    r1=np.array([o[b]/e[b]-1 for b in bs]); r2=np.array([o2[b]/e2[b]-1 for b in bs])
    cor=float(np.corrcoef(r1,r2)[0,1]) if len(bs)>2 else float('nan')
    cand=pv<0.05/8; conf=cand and pv2<0.05 and cor>0
    print(f"{v}: cases {df}, explo chi2 {x:.2f} p={pv:.3f} | valid chi2 {x2:.2f} p={pv2:.3f} | corr {cor:+.2f} | candidat {cand} confirme {conf}")
    print("    explo  O/E par case:",{str(b):f"{o[b]}/{e[b]:.1f}" for b in sorted(e,key=str)})
    print("    valid  O/E par case:",{str(b):f"{o2[b]}/{e2[b]:.1f}" for b in sorted(e2,key=str)})
    poids[v]=({b:(o[b]+5)/(e[b]+5) for b in e},petites)
    res[v]=(cand,conf)
    emin=min(e[b] for b in e if e[b]>0)
    print(f"    ecart relatif detectable a 3 sigma dans la plus petite case: {3/sqrt(emin):.2f} ; dans la plus grande: {3/sqrt(max(e.values())):.2f}")

def w_de(v,b):
    tab,petites=poids[v]
    k='autres' if b in petites else b
    return tab.get(k,tab.get('autres',1.0))

print("\n== 2. Compte pondere en validation")
for H in VALID:
    Et,Ot,dep,E,ev,pr=T[H]
    wD=np.array([np.prod([w_de(v,int(r[v])) for v in ("D1","D2","D3a","D3b")]) for r in dep])
    wP=np.array([[np.prod([w_de(v,b) for v,b in sonde_bins(cell,o).items()]) for o in range(3)] for cell in range(16)])
    W=wD[:,None,None]*wP[None,:,:]
    den=(W*E).sum(); var=(W*W*E).sum()
    num=sum(wD[int(r['i'])]*wP[int(r['sonde']),int(r['octave'])] for r in ev)
    G=num/den; sG=sqrt(var)/den
    print(f"H={H}: G = {G:.4f}, sigma_G = {sG:.4f}, seuil 1+3 sigma = {1+3*sG:.4f}, signal {G>1+3*sG}")
    print(f"   etendue des poids : min {W.min():.3f} max {W.max():.3f}")
    res['G']=(G>1+3*sG,)

print("\n== 3. Plusieurs sondes sur un meme depart")
def multi(Hs):
    R=Eo=Va=0.0; n2=0
    for H in Hs:
        Et,Ot,dep,E,ev,pr=T[H]
        X=Counter(int(r['i']) for r in ev)
        R+=sum(x*(x-1) for x in X.values()); n2+=sum(1 for x in X.values() if x>=2)
        lam=np.array([float(r['lam'].replace('np.float64(','').rstrip(')')) for r in dep]); lam2=np.array([float(r['lam2'].replace('np.float64(','').rstrip(')')) for r in dep])
        Eo+=(lam**2-lam2).sum(); Va+=(4*lam**3+2*lam**2).sum()
    return R,Eo,(R-Eo)/sqrt(Va),n2
for nom,Hs in (("exploration",EXPLO),("validation",VALID)):
    R,Eo,z,n2=multi(Hs); print(f"{nom}: R = {R:.0f}, attendu {Eo:.1f}, z = {z:+.2f} ; departs a 2 evenements ou plus : {n2}")
    res['R_'+nom]=z

print("\n== 4. Meet a un meme premier")
def meet(Hs):
    Q=Eo=Va=0.0
    for H in Hs:
        for r in T[H][5]:
            p=int(r['p']); x=int(r['vrais']); mu=int(r['essais'])/p
            Q+=x*(x-1)/2; Eo+=mu*mu/2; Va+=mu**3+mu*mu/2
    return Q,Eo,(Q-Eo)/sqrt(Va)
for nom,Hs in (("exploration",EXPLO),("validation",VALID)):
    Q,Eo,z=meet(Hs); print(f"{nom}: Q = {Q:.0f}, attendu {Eo:.1f}, z = {z:+.2f}")
    res['Q_'+nom]=z

print("\n== 5. Meet dans un meme corps")
def sf(n):
    s=1;f=2
    while f*f<=n:
        k=0
        while n%f==0: n//=f;k+=1
        if k%2: s*=f
        f+=1 if f==2 else 2
    return s*n
def corps(c,d):
    a,b=sf(c-d),sf(c+d)
    g=__import__('math').gcd(a,b)
    return (a//g)*(b//g)
Qc=Ec=0.0
for H in EXPLO+VALID:
    Et,Ot,dep,E,ev,pr=T[H]
    cls=[corps(int(r['c']),int(r['d'])) for r in dep]
    g=Counter(cls); paires=sum(v*(v-1)//2 for v in g.values())
    s2=sum(1.0/(p*p) for p in primes(H//8,H))
    parp=defaultdict(list)
    for r in ev: parp[int(r['p'])].append(cls[int(r['i'])])
    q=sum(v*(v-1)//2 for L in parp.values() for v in Counter(L).values())
    Qc+=q; Ec+=paires*s2
    print(f"H={H}: corps distincts {len(g)}, plus grande classe {max(g.values())}, paires de meme corps {paires}, attendu {paires*s2:.4f}, observe {q}")
pv=poisson.sf(Qc-1,Ec) if Qc>0 else 1.0
print(f"ensemble: Q_corps = {Qc:.0f}, attendu {Ec:.4f}, P(Poisson >= observe) = {pv:.4f}, signal {Qc>=3 and pv<0.001}")

print("\n== Verdict")
conf=[v for v in VARS if res[v][1]]
sig=bool(conf) or res['G'][0] or (abs(res['R_exploration'])>3 and abs(res['R_validation'])>2 and res['R_exploration']*res['R_validation']>0) \
    or (abs(res['Q_exploration'])>3 and abs(res['Q_validation'])>2 and res['Q_exploration']*res['Q_validation']>0) or (Qc>=3 and pv<0.001)
print("variables candidates:",[v for v in VARS if res[v][0]],"confirmees:",conf)
print("VERDICT:", "signal" if sig else "pas de signal detectable")
