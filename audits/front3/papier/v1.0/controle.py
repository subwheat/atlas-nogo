"""ATLAS · Fibre 7, rang 7. Contrôles entiers indépendants de la preuve asymptotique.
Python 3.9+, bibliothèque standard. Ne pas désactiver les assertions.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise SystemExit("Activer les assertions.")

# Polynômes homogènes représentés par les coefficients des m^i q^(n-i).
def add(A, B, k=1):
    assert len(A) == len(B)
    return [a+k*b for a,b in zip(A,B)]

def mul(A, B):
    C = [0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            C[i+j] += a*b
    return C

def resultant(A, B):
    m,n = len(A)-1,len(B)-1
    M = [[0]*i+A[::-1]+[0]*(n-1-i) for i in range(n)]
    M += [[0]*i+B[::-1]+[0]*(m-1-i) for i in range(m)]
    det = F(1)
    for i in range(m+n):
        j = next(j for j in range(i,m+n) if M[j][i])
        if i != j:
            M[i],M[j] = M[j],M[i]
            det = -det
        pivot = M[i][i]
        det *= pivot
        for j in range(i+1,m+n):
            f = F(M[j][i])/pivot
            M[j] = [x-f*y for x,y in zip(M[j],M[i])]
    assert det.denominator == 1
    return int(det)

def disc(A):
    n = len(A)-1
    r = (-1)**(n*(n-1)//2)*resultant(A,[j*A[j] for j in range(1,n+1)])
    assert r % A[-1] == 0
    return r//A[-1]

def facteurs_27(n):
    assert n
    s = '-' if n < 0 else ''
    n = abs(n)
    out = []
    for p in (2,7):
        e = 0
        while n%p == 0:
            e += 1
            n //= p
        out.append(f"{p}^{e}")
    assert n == 1
    return s+'·'.join(out)

def identites():
    A,C = [2,12,4],[3,4,6]  # 2B, C
    Q = mul(C,C)
    u,v = [1],A
    for _ in range(2,7):
        u,v = v,add(mul(A,v),mul(Q,u),-1)
    L = mul(A,add(mul(A,A),Q,-2))
    M = mul(C,add(mul(A,A),Q,-1))
    G,J = add(L,M),add(L,M,-1)
    assert mul(G,J) == v
    print("U7(2B,C²) = G+ G−. Coefficients par puissances croissantes de m")
    print("G+",G,"  G−",J)
    print("Disc G+, disc G−, résultant",*(facteurs_27(z) for z in (disc(G),disc(J),resultant(G,J))))

def valeurs(m,q):
    c = 3*q*q+4*m*q+6*m*m
    a = 2*(q*q+6*m*q+2*m*m)
    u,v = 0,1
    for _ in range(7):
        u,v = v,a*v-c*c*u
    l = a**3-2*a*c*c
    t = a*a*c-c**3
    return u,l+t,l-t,2*c*(a*a-4*c*c)

def projectif(p,k):
    # P¹(Z/p^k) = [m:1] ou [1:q] avec p divisant q.
    mod = p**k
    rec,plus,moins = set(),set(),set()
    for b in (0,1):
        for t in range(0,mod,p if b else 1):
            m,q = (1,t) if b else (t,1)
            u,g,j,e = valeurs(m,q)
            if u%mod == 0:
                rec.add((b,t))
                if p>7:
                    assert e%p and bool(g%p) != bool(j%p)
            if g%mod == 0: plus.add((b,t))
            if j%mod == 0: moins.add((b,t))
    assert rec == plus|moins
    if p>7:
        assert not plus&moins and len(plus)==len(moins)
    return rec

def produit(A,B,p):
    # Dans Fp[T]/(T³+T²−2T−1), T³=1+2T−T², T⁴=−1−T+3T².
    a,b,c=A
    d,e,f=B
    u,v=b*f+c*e,c*f
    return ((a*d+u-v)%p,(a*e+b*d+2*u-v)%p,(a*f+b*e+c*d-u+3*v)%p)

def rho(p):
    # Pour p>7, les racines cubiques existent exactement pour p=±1 (mod 7).
    # Delta(B−TC/2)=14(2−T²). Le cubic opposé remplace T par −T.
    if p%7 not in (1,6): return 0
    H,K,n = (1,0,0),(28,0,-14),(p-1)//2
    while n:
        if n&1: H = produit(H,K,p)
        K = produit(K,K,p)
        n //= 2
    # Trace de Delta^((p−1)/2). Les traces de 1,T,T² valent 3,−1,5.
    a,b,c=H
    tr=(3*a-b+5*c)%p
    if tr>p//2: tr-=p
    assert tr in (-3,-1,1,3)
    return 2*(3+tr)

def crible(n):
    ok=bytearray(b'\x01')*(n+1)
    ok[0]=ok[1]=0
    for p in range(2,isqrt(n)+1):
        if ok[p]:
            ok[p*p::p] = bytes((n-p*p)//p+1)
    return [i for i in range(2,n+1) if ok[i]]

def local(P):
    petits=[]
    for p in (2,3,5,7):
        n1,n2 = (len(projectif(p,k)) for k in (1,2))
        petits.append((p,n1,n2))
    assert petits==[(2,1,2),(3,0,0),(5,0,0),(7,1,7)]
    print("Formes brutes avant division par h, (p,ρ(p),ρ(p²))",petits)
    print("Au rang 7 admissible, 2 est exclu et 7 ne divise pas p±1 pour p=3,5,7.")
    compte=Counter()
    inf=[]
    for p in P:
        if p>199: break
        if p<=7: continue
        a,b = projectif(p,1),projectif(p,2)
        assert Counter((j,t%p) for j,t in b) == Counter(a)
        assert len(a)==rho(p)
        if (1,0) in a: inf.append(p)
        compte[len(a)] += 1
    assert inf==[13,43]
    print("11 ≤ p ≤ 199, relevés uniques contrôlés par récurrence et sextiques")
    print("Premiers par nombre de racines projectives",dict(sorted(compte.items())),"  infini",inf)

# Encadrement logarithmique par 2 atanh(z), 0 ≤ z ≤ 1/3 après réduction.
S=10**20
def log_reduit(a,b):
    assert 0<b<=a<=2*b
    A,B=a-b,a+b
    v,w=A,B
    somme=0
    for i in range(1,32,2):
        somme += (2*S*v)//(i*w)
        v,w = v*A*A,w*B*B
    # Reste ≤ 2 z^33/(33(1−z²)), plus 16 erreurs d'arrondi.
    num,den=2*S*v*B*B,33*w*(B*B-A*A)
    return somme,somme+16+(num+den-1)//den

L2,U2=log_reduit(2,1)
def log_entier(p):
    k=p.bit_length()-1
    lo,hi=log_reduit(p,1<<k)
    return k*L2+lo,k*U2+hi

def intervalle(lo,hi):
    def fmt(x):return f"{x//S}.{x%S:020d}"
    return '['+fmt(lo)+', '+fmt(hi)+']'

def constante(P,N):
    lo,hi=0,0
    dist=Counter()
    for p in P:
        if p<=7:continue
        r=rho(p)
        dist[r]+=1
        if not r:continue
        a,b=log_entier(p)
        z=7*(p*p-1)
        lo += r*a//z
        hi += (r*b+z-1)//z
    # Pour p>N, les deux classes ±1 mod 14 donnent par décroissance
    # une somme ≤ (2/14) intégrale de N−14 à l'infini. ρ≤12.
    M=N-14
    num=12*M*(log_entier(M)[1]+S)
    den=49*(M*M-1)
    err=(num+den-1)//den
    print("Distribution (ρ, nombre de premiers) de 11 à",N,sorted(dist.items()))
    print("Somme locale tronquée Σ ρ(p) log p / (7(p²−1))",intervalle(lo,hi))
    print("Queue de la série locale",intervalle(0,err))
    print("Constante locale",intervalle(lo,hi+err))

def exposants():
    # Deux tables vérifiées par les mêmes comparaisons, en nombres entiers.
    def controle_table(D,bornes):
        for i,n in enumerate(bornes,1):
            # (n−1)/10000 < max_{s≥i} D_s^(−1/s) < n/10000
            assert all(D[s-1]*n**s>10000**s for s in range(i,9))
            assert any(D[s-1]*(n-1)**s<10000**s for s in range(i,9))
        return F(sum(bornes)+5,10000)
    avant=controle_table([2,2,2,3,3,9,27,81],[8028]*5+[6934,6245,5774])
    assert avant==F(59098,10000)
    D=[2,2,2,3,9,27,81,81]
    bornes=[7938]*3+[7599,6444]+[5774]*3
    total=controle_table(D,bornes)
    assert total==F(55184,10000)<F(552,100)
    eta=F(1,36)
    assert F(25,26)<1-eta
    xa=(1+eta)/6
    xb=F(1,2)-(1-eta)/3
    assert xa==F(37,216)<xb==F(19,108)
    assert 1+2*eta==F(19,18) and (1+2*eta)/6 == xb
    assert 2*7938**3>10**12 and 3*7599**4>10**16 and 9*6444**5>10**20 and 3*5774**2>10**8
    prod=xb*F(552,100)
    assert prod==F(437,450)==1-eta-F(1,900)
    assert 4*(1-eta)-3==F(8,9)
    assert 1-2*eta==F(17,18) and max(-F(1,26),-F(1,12),-F(1,4))<-eta
    print("Table v2",D)
    print("Majorants E_i en dix-millièmes",bornes)
    print("Somme majorée avec marge de 0,0005",total,"< 552/100")
    print("Boîte",xa,xb,", fenêtre relue",1-eta,1+eta,", prolongement",1+2*eta)
    print("Produit majorant",prod,", marge",1-eta-prod,", sans coupure",1-2*eta,"+ epsilon")
    print("Ancienne table avec le même epsilon",avant)

if __name__=='__main__':
    identites()
    exposants()
    N=10**6
    P=crible(N)
    local(P)
    constante(P,N)
