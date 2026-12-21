"""Vérification croisée du dénombrement fini. Python 3.9+, bibliothèque standard."""
from math import gcd,isqrt
from collections import Counter
import controle as ref

if not __debug__:
    raise SystemExit("Activer les assertions.")

def reduit(f,p):
    f=[a%p for a in f]
    while f and not f[-1]:
        f.pop()
    return f

def unitaire(f,p):
    f=reduit(f,p)
    inv=pow(f[-1],-1,p)
    return [a*inv%p for a in f]

def reste(f,g,p):
    assert g[-1]==1
    f=f.copy()
    d=len(g)-1
    while len(f)>d:
        b=f.pop()%p
        if b:
            k=len(f)-d
            for i in range(d):
                f[i+k]-=b*g[i]
    return reduit(f,p)

def carre(f,g,p):
    a=[0]*(2*len(f)-1)
    for i,x in enumerate(f):
        a[2*i]+=x*x
        for j in range(i):
            a[i+j]+=2*x*f[j]
    return reste(a,g,p)

def racines(F,p):
    # Aucune condition de congruence préalable sur p.
    # Les zéros affines sont comptés par deg pgcd(F, X^p-X).
    g=unitaire(F,p)
    a=[1]
    for b in bin(p)[2:]:
        a=carre(a,g,p)
        if b=='1':
            a=reste([0]+a,g,p)
    a=a+[0,0]
    a[1]-=1
    a=reduit(a,p)
    while a:
        a=unitaire(a,p)
        g,a=a,reste(g,a,p)
    return len(g)-1+int(F[-1]%p==0)

def verifie_rho():
    plus=[-43,-116,446,1392,892,-464,-344]
    moins=[-13,-220,-334,-48,-668,-880,-104]
    primes=ref.crible(10**6)
    assert len(primes)==78498
    dist=Counter()
    for p in primes:
        if p<=7:continue
        a,b=racines(plus,p),racines(moins,p)
        assert a==b and a+b==ref.rho(p),(p,a,b,ref.rho(p))
        dist[a+b]+=1
    print("PGCD des sextiques avec X^p−X et carte à l'infini. Comparaisons",sum(dist.values()))
    print("Distribution",sorted(dist.items()),"  divergences 0")

def par_conique(H):
    for c in range(3,H+1,2):
        if c%5==0:continue
        for d in range(1,c,2):
            k=c*c-2*d*d
            if k<=0:break
            if k%7 or isqrt(k//7)**2!=k//7:continue
            a,b=(c-d)//2,(c+d)//2
            if (a*b)%5 and gcd(a,b)==1:
                yield c,d,isqrt(k//7)

def par_parametres(H):
    for q in range(1,isqrt(6*H)+1):
        for m in range(-q,q+1):
            if gcd(m,q)!=1: continue
            c=3*q*q+4*m*q+6*m*m
            d=q*q+6*m*q+2*m*m
            u=q*q-2*m*m
            h=gcd(c,d)
            assert 14%h==u%h==0
            c,d,u=c//h,d//h,u//h
            if u<=0 or not 0<d<c<=H or c%2==0 or c*(c*c-d*d)%5==0:continue
            assert d%2==1 and (3*d-c)*q==m*(3*c-2*d+7*u)
            yield c,d,u

if __name__=="__main__":
    H=5000
    direct=Counter(par_conique(H))
    pentes=Counter(par_parametres(H))
    assert direct==pentes and max(pentes.values())==1
    print("Conique directe et paramétrage, H =",H," Départs",len(direct),"  divergences 0")
    verifie_rho()

