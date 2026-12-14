"""Contrôle des signes sur S2 = 104977. Python 3.9 ou supérieur. Aucune entrée."""
from math import isqrt
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")
def premier(n):
    return n >= 2 and all(n%d for d in range(2,1+isqrt(n)))
B = 104977

def D(d,c,v):
    assert 2*(2*d**2-c**2)**2-c**4==B*v**2
    return F(8*B*d**2,c**2),F(8*B**2*d*v,c**3)
P=D(3,19,1)
Q=D(747,2701,14849)
R=F(17949209,25),F(2759142077,125)
def f(x): return x*(x*x-8*B*x+8*B**2)
def df(x): return 3*x*x-16*B*x+8*B**2
def red(Z,p):
    x,y=Z
    assert y*y==f(x)
    return tuple(a.numerator*pow(a.denominator,-1,p)%p for a in Z)
def add(P,Q,p):
    if not P:return Q
    if not Q:return P
    x,y=P
    X,Y=Q
    if x==X:
        if (y+Y)%p==0:return None
        assert y==Y
        a=df(x)*pow(2*y,-1,p)%p
    else:
        a=(y-Y)*pow(x-X,-1,p)%p
    z=(a*a+8*B-x-X)%p
    v=(a*(x-z)-y)%p
    assert (f(z)-v*v)%p==0
    return z,v
def mul(n,P,p):
    if n<0:return mul(-n,(P[0],-P[1]%p),p)
    A=None
    for bit in bin(n)[2:]:
        A=add(A,A,p)
        if bit=='1':
            A=add(A,P,p)
    return A

from itertools import product, combinations
from math import gcd,prod

def chi(x,l):
    c=pow(x%l,(l-1)//2,l)
    return c if c!=l-1 else -1

def rang(M):
    A=[list(v) for v in M]
    r=0
    for j in range(3):
        ii=next((i for i in range(r,len(A)) if A[i][j]%7),None)
        if ii is None:
            continue
        A[r],A[ii]=A[ii],A[r]
        for k in range(r+1,len(A)):
            u=A[k][j]*pow(A[r][j],-1,7)
            A[k]=[(x-u*y)%7 for x,y in zip(A[k],A[r])]
        r+=1
    return r

def analyser(l):
    assert premier(l) and l%8==5 and (l+1)%14==0 and (l+1)%49
    m=(l+1)//14
    p,q,r=[red(z,l) for z in (P,Q,R)]
    G=mul(2*m,p,l)
    assert G and not mul(7,G,l)
    proj=[mul(i,G,l) for i in range(7)]
    ligne=tuple(proj.index(mul(2*m,z,l)) for z in (p,q,r))
    # Les pas 6P, P+Q, 2R conservent les conditions d’admission.
    pas=[mul(6,p,l),add(p,q,l),mul(2,r,l)]
    assert all(mul(7*m,t,l) is None for t in pas)
    # L'ordre de l'image est divisible par chaque puissance première de 7m.
    for d in range(2,7*m+1):
        if (7*m)%d==0 and premier(d):
            assert any(mul(7*m//d,t,l) is not None for t in pas)
    total=0
    nb=[0]*7
    positifs=[0]*7
    def classe(z):
        if not z:return 1
        if not z[0]:return chi(2,l)
        return chi(z[0],l)
    carres={y*y%l:y for y in range(l)}
    def points():
        yield None
        for x in range(l):
            y=carres.get(f(x)%l)
            if y is not None:
                yield (x,y)
                if y:yield (x,l-y)
    for z in points():
        total+=1
        if classe(z)!=chi(2*B,l):continue
        h=chi((4*B-z[0])*B,l) if z else chi(-2,l)
        assert h!=0
        i=proj.index(mul(2*m,z,l))
        nb[i]+=1
        positifs[i]+=int(h>0)
    assert total==l+1 and nb==[m]*7
    assert positifs[1:]==positifs[:0:-1]
    print(l, 'm',m,'G',G,'ligne',ligne,'effectifs +',positifs)
    return m,ligne,positifs

# Près de P(7) ou de son opposé. Comparaison exacte dans le disque modulo 49.
assert [red(z,7) for z in (P,Q,R)]==[(6,2),(6,2),(3,1)]
assert red(P,49)[0]==4*B%49==27
assert [mul(2,red(z,7),7) for z in (P,Q,R)]==[(1,0)]*3
def indice(z):
    x,y=mul(2,z,49)
    assert y%7==0
    return 2*(y//7)*pow(df(x),-1,7)%7
a=tuple(indice(red(z,49)) for z in (P,Q,R))
assert a==(3,2,4)
for e in (1,-1):
    tels=[(x,y) for x in range(6,49,7) for y in range(2*e%7,49,7)
          if (y*y-f(x))%49==0]
    assert len(tels)==7
    assert {indice(z) for z in tels}==set(range(7))
    for z in tels:
        assert ((27-z[0])//7*pow(27,-1,7))%7==(e*indice(z)-3)%7
assert [chi(t-3,7)+chi(-t-3,7) for t in range(7)]==[2,-2,0,1,1,0,-2]
print('Les 14 points modulo 49 et les signes des unités sont vérifiés.')
donnees={l:analyser(l) for l in (13,181,349,461,1301,1693)}

def paquet(L,coeff,attendu,gu):
    mm=[donnees[l][0] for l in L]
    assert all(gcd(x,y)==1 for x,y in combinations(mm,2))
    M=[donnees[l][1] for l in L]
    assert rang(M)==len(L)
    assert all(c%7 for c in coeff)
    assert tuple(sum(c*v[i] for c,v in zip(coeff,M))%7 for i in range(3))==a
    assert all(rang([a]+M[:i]+M[i+1:])==len(L) for i in range(len(L)))
    N=prod(7*m for m in mm)
    print('Paquet',L,'coefficients de a',coeff,'volume',N)
    gainC=gainU=compte=0
    for eps in product((1,-1),repeat=len(L)):
        h=[1]+[0]*6
        for l,c,e in zip(L,coeff,eps):
            m,v,positifs=donnees[l]
            f0=[(positifs if e>0 else [m-z for z in positifs])[s*pow(c,-1,7)%7]
                for s in range(7)]
            h=[sum(h[(t-s)%7]*f0[s] for s in range(7)) for t in range(7)]
        assert h[1:]==h[:0:-1]
        n=sum(h)
        compte+=n
        pc=1-F(7*h[3],8*n)
        pu=F(1,2)+F(h[0]-2*h[1]+h[3],2*n)
        gainC+=F(n,N)*(pc-F(7,8))**2
        gainU+=F(n,N)*(pu-F(1,2))**2
        print(''.join('+' if e>0 else '-' for e in eps),n,h,'survie',pc,'unité positive',pu)
    assert compte==N and gainC==attendu and gainU==gu
    print('Gains de Brier',gainC,gainU)
paquet((1301,),(3,),F(169,6780416),F(841,423776))
paquet((181,461),(2,1),F(1,1734359040),F(1,1338240))
paquet((13,181,349),(2,3,5),F(1,9593100),F(4,2398275))
paquet((349,1693),(5,5),F(0),F(125,16866927))
print('Toutes les assertions sont vérifiées.')
