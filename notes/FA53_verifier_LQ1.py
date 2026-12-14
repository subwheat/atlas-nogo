"""Recompte LQ1 et contrôle des réductions locales pour la fibre 104977.
Python 3.9 ou ultérieur, bibliothèque standard, aucun fichier d'entrée.
Les assertions sont nécessaires. Voir la note pour les hypothèses géométriques.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import isqrt, pi, sqrt

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")
B = 104977

def point(d, c, v):
    assert 2*(2*d*d-c*c)**2-c**4 == B*v*v
    return F(8*B*d**2,c**2), F(8*B**2*d*v,c**3)

P = point(3,19,1)
Q = point(747,2701,14849)
R = F(17949209,25), F(2759142077,125)
for x,y in (P,Q,R):
    assert y*y == x*(x*x-8*B*x+8*B*B)

def add(A,C):
    x,y = A
    X,Y = C
    if A == C:
        m = (3*x*x-16*B*x+8*B**2)/(2*y)
    else:
        m = (Y-y)/(X-x)
    u = m*m+8*B-x-X
    return u,m*(x-u)-y

def red(A,m):
    return tuple(x.numerator*pow(x.denominator,-1,m)%m for x in A)

def plus(A,C,p):
    if A is None: return C
    if C is None: return A
    x,y = A
    X,Y = C
    if x==X:
        if (y+Y)%p==0: return None
        m = (3*x*x-16*B*x+8*B**2)*pow(2*y,-1,p)%p
    else:
        m = (y-Y)*pow(x-X,-1,p)%p
    u = (m*m+8*B-x-X)%p
    v = (m*(x-u)-y)%p
    assert (v*v-u*(u*u-8*B*u+8*B**2))%p==0
    return u,v

def orbit(A,p):
    t = [None]
    while True:
        Z = plus(t[-1],A,p)
        if Z is None: return t
        assert len(t)<=2*p+1
        t.append(Z)

def chi(x,p):
    s=pow(x,(p-1)//2,p)
    return -1 if s==p-1 else s

def mot(i,j,k):
    return (1 if k%3==0 else -1, 1 if (i-3*j-6*k)%18 in (3,15,5,13,9) else -1)

def adm(i,j,k):
    return (i+j)%2==1 and k%2==0 and (i-j)%3!=0

def local():
    orbits = {}
    for p in (3,7,11):
        orbits[p] = [orbit(red(A,p),p) for A in (P,Q,R)]
        print("p =",p, "points", [o[1] for o in orbits[p]], "ordres", list(map(len,orbits[p])))
    assert red(add(P,P),49) == (15,42)
    assert red(P,49) == (27,9)
    print("2P modulo 49",red(add(P,P),49))
    counts = Counter()
    for i,j,k in product(range(36),repeat=3):
        if not adm(i,j,k): continue
        signs = []
        for p in (3,7,11):
            Z = None
            for z,o in zip((i,j,k),orbits[p]):
                Z = plus(Z,o[z%len(o)],p)
            assert Z is not None
            if p==7:
                assert Z in ((6,2),(6,5))
            else:
                signs.append(chi(1-Z[0]*pow(4*B,-1,p),p))
        assert tuple(signs)==mot(i,j,k)
        counts[tuple(signs)] += 1
    print("Poids exacts dans les classes modulo 36", [F(counts[t],sum(counts.values())) for t in labels])
    assert [counts[t] for t in labels]==[2880,2304,1440,1152]

# Intervalles d'entiers fermés pour la duplication homogène.
def prod(X,Y):
    v=[x*y for x in X for y in Y]
    return min(v),max(v)
def sub(X,Y): return X[0]-Y[1],X[1]-Y[0]
def mul(n,X): return n*X[0],n*X[1]  # n positif
def scale(X,e):  # diviser par 2**e avec arrondi extérieur
    if e>=0: return X[0]>>e, -((-X[1])>>e)
    return X[0]<<(-e),X[1]<<(-e)
def height_bounds(A,n=18):
    """Renvoie H=2*h en unités de 10^(-9), bornes entières inclusives."""
    x=A[0]/B
    a,b=x.numerator,x.denominator
    M,L=(a,a),(b,b)
    # M et L encadrent les coordonnées réduites multipliées par 2**(-e).
    e=0
    for j in range(n):
        U,V,W=prod(M,M),prod(L,L),prod(M,L)
        D=sub(U,mul(8,V))
        M,L=prod(D,D),mul(4,prod(W,sub(U,sub(mul(8,W),mul(8,V)))))
        g=0 if j>0 or a%2 else (4 if a%4 else 6)
        shift=max(abs(t) for t in M+L).bit_length()-256
        M,L=scale(M,shift),scale(L,shift)
        e=4*e+shift-g
    assert M[0]>=0 and L[0]>=0
    lo=e+max(M[0],L[0]).bit_length()-1
    hi=e+max(M[1],L[1]).bit_length()
    assert hi-lo<=2 and lo>2
    # ln 2 est encadré par la série de 2 atanh(1/3).
    lower=(lo-2)*log2_lo*unit/(4**n)
    upper=(hi+3)*log2_hi*unit/(4**n)
    return int(lower),int(upper)+1

unit=10**9
log2_lo=sum(F(2,(2*j+1)*3**(2*j+1)) for j in range(24))
log2_hi=log2_lo+F(3,3**49)
labels=[(-1,1),(-1,-1),(1,1),(1,-1)]

def recount():
    h=[height_bounds(A) for A in (P,Q,R,add(P,Q),add(P,R),add(Q,R))]
    print("Hauteurs H au milliardième, bornes",h)
    # Forme de Gram pour H, termes croisés déjà multipliés par 2.
    for a,b,c in [(0,1,3),(0,2,4),(1,2,5)]:
        h[c]=h[c][0]-h[a][1]-h[b][1],h[c][1]-h[a][0]-h[b][0]
    # Contrôle de H(z) >= 5 ||z||_inf^2 par Sylvester aux sommets.
    for g in product(*h):
        for r in range(3):
            diag=list(g[:3])
            diag[r]-=5*unit
            a,b,c=(2*x for x in diag)
            d,e,f=g[3:]
            assert a>0 and a*b>d*d and a*b*c+2*d*e*f>a*f*f+b*e*e+c*d*d
    # Les deux valeurs affichées ici sont indicatives. Tous les seuils
    # de l'énumération utilisent uniquement les bornes entières ci-dessus.
    a,b,c,d,e,f=[(x+y)/(2*unit) for x,y in h]
    d,e,f=d/2,e/2,f/2
    det=a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d
    print("Constantes indicatives pour H et log X",pi/(9*sqrt(det)),pi*sqrt(8)/(9*sqrt(det)))
    assert 5*35**2>6000
    rows=[Counter() for _ in range(6)]
    final=[]
    for i,j,k in product(range(-34,35),repeat=3):
        if i<0 or (i==0 and j<0) or not adm(i,j,k):continue
        L=U=0
        for coef,(x,y) in zip((i*i,j*j,k*k,i*j,i*k,j*k),h):
            L+=min(coef*x,coef*y)
            U+=max(coef*x,coef*y)
        for t,row in enumerate(rows,1):
            bound=1000*t*unit
            assert U<=bound or L>bound
            if U<=bound: row[mot(i,j,k)] += 1
        if U<=bound: final.append((i,j,k))
    print("H, effectif, nombres dans les quatre mots, fréquences")
    for t,row in enumerate(rows,1):
        m=sum(row.values())
        print(1000*t,m,[row[a] for a in labels],["%.3f"%(row[a]/m) for a in labels])

    return final

def seven(final):
    # Les pas pairs se réduisent à (1,0), les points courants à (6,±2).
    # La sécante est donc licite dans l'anneau Z / 7^n Z à chaque pas.
    n=10
    mod=7**n
    steps=[red(add(A,A),mod) for A in (P,Q,R)]
    assert all((u%7,v%7)==(1,0) for u,v in steps)
    counts=Counter()
    for i,j,k in final:
        Z=red(P if i%2 else Q,mod)
        for t,(x,y) in zip((i//2,j//2,k//2),steps):
            for _ in range(abs(t)):
                assert Z[0]%7==6
                Z=plus(Z,(x,y if t>0 else -y),mod)
        w=(1-Z[0]*pow(4*B,-1,mod))%mod
        assert w and w%7==0
        e=0
        while w%7==0:
            w//=7
            e+=1
        counts[e]+=1
    print("v7(A), effectifs",sorted(counts.items()))
    print("7 divise S1",sum(n for e,n in counts.items() if e%2))

def separate(final):
    # Liste déterministe propre à ce contrôle. Le tri est remplacé par
    # l'égalité exacte des mots binaires de 40 bits dans un ensemble.
    signatures=[0]*len(final)
    primes=[]
    for p in range(1201,6000,2):
        if any(p%d==0 for d in range(2,1+isqrt(p))):continue
        if (19*2701*25)%p==0 or chi(-2*B,p)!=-1: continue
        primes.append(p)
        a,b,c=(orbit(red(A,p),p) for A in (P,Q,R))
        for r,(i,j,k) in enumerate(final):
            Z=plus(plus(a[i%len(a)],b[j%len(b)],p),c[k%len(c)],p)
            val=chi(-2,p) if Z is None else chi(1-Z[0]*pow(4*B,-1,p),p)
            assert val in (-1,1)
            signatures[r]=2*signatures[r]+(val==1)
        if len(primes)==40:break
    print("Premiers du contrôle",primes)
    print("Signatures distinctes",len(set(signatures)))
    assert len(primes)==40 and len(set(signatures))==len(final)

if __name__=="__main__":
    local()
    final=recount()
    seven(final)
    separate(final)

