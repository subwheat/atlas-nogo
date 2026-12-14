"""Atlas abc. Contrôles finis pour les lois de mémoire des tordues.
Python 3.9 ou supérieur. Bibliothèque standard, sans entrée ni réseau.
Les assertions sont nécessaires. Ce programme ne démontre ni les théorèmes
cités ni le passage à la limite. Le fichier PDF contient ces arguments.
"""
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Réactiver les assertions.")

def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

def sf(n):
    return all(n%(a*a) for a in range(2,isqrt(n)+1))

def chi(x,p):
    z=pow(int(x)%p,(p-1)//2,p)
    return z if z<=1 else -1

def res(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def reduce(P,m):
    if P is None: return None
    return tuple(res(v,m) for v in P)

def eq(B,x):
    return x*(x*x-8*B*x+8*B*B)

def pts(B,p):
    return [None]+[(x,y) for x in range(p) for y in range(p)
                   if (y*y-eq(B,x))%p==0]

def plus(B,P,Q,p=0):
    if P is None: return Q
    if Q is None: return P
    x,y=P
    z,w=Q
    if x==z:
        if ((y+w)%p if p else y+w)==0: return None
        a,b=3*x*x-16*B*x+8*B*B,2*y
    else:
        a,b=w-y,z-x
    m=a*pow(b,-1,p)%p if p else F(a,b)
    u=m*m+8*B-x-z
    v=m*(x-u)-y
    if p:
        assert (v*v-eq(B,u))%p==0
        return u%p,v%p
    assert v*v==eq(B,u)
    return u,v

def orbit(B,P,p):
    R=[None]
    for _ in range(2*p+2):
        Q=plus(B,R[-1],P,p)
        if Q is None: return R
        R.append(Q)
    raise AssertionError("Ordre impossible")

def departure(a,b,B,v=1):
    d,c=b-a,b+a
    assert 0<a<b and gcd(a,b)==1 and c%2==1 and a*b*c%5 and sf(abs(B))
    A=2*d*d-c*c
    assert 2*A*A-c**4==B*v*v
    x,y=F(8*B*d*d,c*c),F(8*B**2*d*v,c**3)
    assert y*y==eq(B,x)
    print("Départ",(a,b),"bêta",B,"A",A,"A mod 49",A%49)
    return (x,y),A

def atan_bounds(d):
    # Série alternée, 40 termes puis 41.
    lo=sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(40))
    return lo,lo+F(1,81*d**81)

def angle():
    l,h=atan_bounds(5)
    u,v=atan_bounds(239)
    pi=(16*l-4*v,16*h-4*u)
    scale=10**45
    a=isqrt(scale**2//2)
    root=(F(a,scale),F(a+1,scale))
    bounds=[]
    for end in (0,1):
        # I+ = somme paire moins somme impaire, I- = leur somme.
        M=[pi[end]/2,F(1)]
        for k in range(2,160): M.append(M[-2]*F(k-1,k))
        parts=[F(0),F(0)]
        c=F(1)
        for k in range(160):
            parts[k%2]+=c*M[k]*(1 if k%2==0 else root[end])/2**(k//2)
            c*=F(2*k+1,2*k+2)
        bounds.append(parts)
    # Chaque queue est < 8 * 2^(-80), car pi/2 < 2 et 1/sqrt(2) < 3/4.
    tail=F(8,2**80)
    even_lo,odd_lo=bounds[0]
    even_hi,odd_hi=[x+tail for x in bounds[1]]
    # kappa = (I- - I+)/(I- + I+) = somme impaire / somme paire.
    k0,k1=odd_lo/even_hi,odd_hi/even_lo
    neg=((1-k1)/2,(1-k0)/2)
    mix=(k0/(1+k0),k1/(1+k1))
    for label,(lo,hi) in zip(("lambda","kappa","rho"),(neg,(k0,k1),mix)):
        w=lo*10**14//1
        assert w<lo*10**14<hi*10**14<w+1
        print(label,"entre",w,"et",w+1,"en unités de 10^-14")
    assert F(1,3)<neg[0]<neg[1]<F(1,2)
    assert F(1,5)<mix[0]<mix[1]<F(21,100)
    for label,(lo,hi) in zip(("négatif","positif mixte"),(neg,mix)):
        gains=[]
        for t in (lo,hi):
            m=(2*t-1)**2
            gains.append((1-m)**2/(4*(9-m)))
        w=gains[0]*10**9//1
        assert w<gains[0]*10**9<gains[1]*10**9<w+1
        print("Gain de Brier minimal garanti",label,"entre",w,"et",w+1,"en unités de 10^-9")
    # Identités rationnelles des deux changements de variable, s=t^2.
    f=lambda s:8*s*s-8*s+1
    for s in map(F,range(1,12)):
        assert f(1/(8*s))==f(s)/(8*s*s)
        assert f(-f(s)/(16*s))==(8*s*s-1)**2/(32*s*s)
    _,A=departure(18,19,1863217)
    _,B=departure(4,103,1863217)
    assert A<0<B

def small_signs():
    P,A=departure(2,7,-4639)
    B=-4639
    assert B%3==2 and reduce(P,5)==(0,0) and reduce(P,11)==(7,10)
    assert [len(pts(B,p)) for p in (3,5,11)]==[2,6,18]
    o=orbit(B,reduce(P,11),11)
    assert len(o)==18
    w=[chi((x-4*B)*pow(4*B,-1,11),11) for x,y in o[1::2]]
    assert w==[-1,-1,1,1,-1,1,1,-1,-1]
    print("Signes de A en 11 pour les indices impairs",w)
    for p in (3,5,7,11):
        counts=[len(pts(b,p)) for b in range(1,p)]
        print("Ordres réduits possibles en",p,sorted(set(counts)))
        assert set(counts)=={3:{2,6},5:{6},7:{8},11:{6,18}}[p]
        assert all((8*t**4-8*t*t+1)%p for t in range(p))
    for b in range(1,7):
        if chi(b,7)!=-1: continue
        E=pts(b,7)
        ys=[Z for Z in E if Z and chi(Z[0],7)==-1]
        assert len(ys)==4 and {Z[0] for Z in ys}=={(2*b)%7,(4*b)%7}
        D={plus(b,Z,Z,7) for Z in E}
        assert D=={None,(3*b%7,0)}
        assert all(plus(b,Z,Z,7)==(3*b%7,0) for Z in ys)
    print("Contrôle des deux classes en 7 réussi")

def seven():
    R=(-8,16)
    R2=plus(-2,R,R)
    assert R2==(1,-7) and plus(-2,R2,R2)[0]==F(961,196)
    assert len(orbit(-2,reduce(R,7),7))==4
    print("Section commune R, 2R et U(4R)",R,R2,plus(-2,R2,R2)[0])
    P17,A=departure(1,2,17)
    assert A==-7 and reduce(P17,49)==(26,33)
    D=plus(17,P17,P17)
    assert D==(F(5329,36),F(168119,216))
    assert reduce(D,49)==(16,0) and reduce(D,343)[1]==294
    assert len(pts(17,13))==14 and reduce(D,13)==(9,2)
    print("Bêta 17, 2P modulo 49, 343 et 13",*[reduce(D,p) for p in (49,343,13)])
    assert all(chi(z,17)==-1 for z in (1+4,1-4,7,-7))
    sq={t*t%8 for t in range(8)}
    for d,i,j,k,l in ((-1,1,0,1,-17),(17,5,6,2,-1),(-17,1,4,3,-5)):
        assert (i*i-2*k*k,2*i*j-4*k*l,j*j-2*l*l)==(d,68,578//d)
        assert abs(i*l-j*k)==17
        if d==-1: continue
        allowed=set()
        for a in range(8):
            for b in range(8):
                if not (a%2 or b%2): continue
                L,M=a*a,b*b
                if (d*L*L+68*L*M+(578//d)*M*M)%8 not in sq: continue
                allowed.add((a%2,b%2,(i*L+j*M)%8,(k*L+l*M)%4))
        assert allowed=={(1,int(d<0),5,2)}
        print("Descente D =",d,"résidus r,s,G,W",sorted(allowed))
    P,A=departure(8,11,104977)
    assert A==-343 and reduce(plus(104977,P,P),49)==(15,42)
    P,A=departure(431,1346,-52319,10319)
    assert A%49==0
    B=-4303575421919
    assert -B==17*97*463*1249*4513
    P,A=departure(142,1387,B)
    Q,C=departure(491,1356,B)
    assert A%49==14 and C%49==10 and B%7==3
    assert reduce(plus(B,P,P),49)==(2,28)
    print("Exemple mixte en 7, P et 2P modulo 49",reduce(P,49),reduce(plus(B,P,P),49))


def lien_30721():
    B=30721
    assert B==31*991 and prime(31) and prime(991)
    P,A=departure(6,11,B)
    Q,C=departure(4149,109364,B,13120721)
    assert (A,C)==(-239,9255191281)
    assert reduce(P,7)==(3,1) and reduce(Q,7)==(6,2)
    assert reduce(plus(B,Q,Q),49)==(1,21)
    assert chi(-31,991)==chi(-991,7)==-1 and chi(2,991)==1
    assert [(i,chi(i,31)) for i in range(31) if (i*i+4*i+2)%31==0]==[(6,-1),(21,-1)]
    for x in range(1,7):
        U=(x+4*B+2*B*B*pow(x,-1,7))%7
        assert U==(1,5,0,5,0,4)[x-1]
        if chi(U,7)==-1: continue
        assert eq(B,U)%7==0
        Z=plus(B,(U,0),reduce(P,7),7)
        assert Z[0]==(6 if chi(x,7)==-1 else 3)
    print("Bêta 30721, correspondance des classes en 7 vérifiée.")

def descente(B,p,u,v):
    # Vérifier les exclusions par la 2-isogénie duale, y compris les
    # contraintes simultanées G + z et G - z, modulo 16.
    q=B//p
    assert B==p*q and prime(p) and (q==1 or prime(q))
    assert p%8==q%8==1 and chi(q,p)==1
    minus1=[a for a in range(p) if (a*a+1)%p==0]
    minus2=[a for a in range(p) if (a*a+2)%p==0]
    assert len(minus1)==len(minus2)==2
    assert all(chi(a+1,p)==-1 for a in minus1)
    assert all(chi(q*a,p)==-1 for a in minus2)
    print("Bêta",B,"racines de -1 et -2 modulo",p,minus1,minus2)
    for D,(r,s) in ((-1,(1,1)),(p,u),(-p,v)):
        assert r*r-2*s*s==D
        g,h,j,k=r,2*(B//D)*(r-s),s,-(B//D)*(r-2*s)
        assert g*k-h*j==-B and g>0 and h>=0
        assert (g*g-2*j*j,2*g*h-4*j*k,h*h-2*k*k)==(D,4*B,2*B*B//D)
        m=F(-k,j)
        assert isqrt(m.numerator)**2!=m.numerator or isqrt(m.denominator)**2!=m.denominator
        if D==-1: continue
        classes=set()
        for a in range(32):
            for b in range(32):
                if a%2==b%2==0: continue
                L,M=a*a,b*b
                f=D*L*L+4*B*L*M+(2*B*B//D)*M*M
                G=g*L+h*M
                for z in range(32):
                    if (z*z-f)%32==0:
                        classes.add(tuple(sorted(((G-z)%16,(G+z)%16))))
        assert classes==({(12,14)} if B==17 else {(0,14)})
        print("D =",D,"résidus non ordonnés des deux facteurs en 16",sorted(classes))

if __name__=="__main__":
    angle()
    small_signs()
    seven()
    lien_30721()
    descente(17,17,(5,2),(1,3))
    descente(104977,929,(31,4),(23,27))
    print("Tous les contrôles finis ont réussi.")

