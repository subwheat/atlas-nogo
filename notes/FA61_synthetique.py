"""Etape 22, lemme 1(c) hors donnees : C_tout = 2K si K >= 3, 0 sinon.
Groupes artificiels : indices distincts d'ordre n, chiffres tires, K zeros imposes."""
import random
from math import gcd
from FA61_chiffres import composante_non_bip
random.seed(22); tests=0
for p in (31,61,101,211):
    for sigma in (1,-1):
        N=p-sigma
        for n in [k for k in range(5,N//2+1) if N%(2*k)==0]:
            d=N//(2*n)
            idx=[d*r for r in range(1,n) if gcd(r,2*n)==1 and d*r<N//4]
            if len(idx)<6: continue
            for K in range(0,7):
                for rep in range(20):
                    js=random.sample(idx,min(len(idx),K+random.randint(0,8)))
                    if len(js)<K: continue
                    L=[(j,0 if i<K else random.randint(1,p-1)) for i,j in enumerate(js)]
                    C=composante_non_bip(L,N,n,p)
                    assert C==(2*K if K>=3 else 0),(p,sigma,n,K,C,L)
                    tests+=1
print("CONTROLE_SYNTHETIQUE_OK",tests)
