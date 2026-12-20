"""Etape 22, lemme B : au plus un depart par classe de trace modulo p^2,
et pente q/m racine de (2-3T)X^2+(12-4T)X+(4-6T) modulo p^2."""
import sys
from math import gcd

from FA59_energie import deps, primes
tot=0
for H in (32768,65536,131072):
    V=deps(H); ps=primes(H//2,H); ps=[ps[0],ps[len(ps)//2],ps[-1]]+primes(__import__("math").isqrt(54*H)+1,H//2)[:3]
    for p in ps:
        assert p*p>54*H
        P=p*p; seen={}; coll_p={}
        for q,m,c,d in V:
            if c%p==0: continue
            T=2*d*pow(c,-1,P)%P
            if (T*T-2)%p==0: continue   # v^4=-1, rang 4, exclu
            assert ((2-3*T)*q*q+(12-4*T)*q*m+(4-6*T)*m*m)%P==0
            assert T not in seen and P-T not in seen, (p,(q,m,c,d))
            seen[T]=(q,m,c,d); coll_p[T%p]=coll_p.get(T%p,0)+1
            tot+=1
        print(H,p,len(seen),"classes mod p^2 distinctes au signe pres ; max par classe mod p :",max(coll_p.values()))
print("CONTROLE_RESEAU_OK",tot)
