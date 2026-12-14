"""Atlas abc. Contrôles de l'addendum aux deux notes v1. Python 3.9+.
Aucune dépendance externe. Le contrôle porte sur les calculs finis.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from itertools import product

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")

def jacobi(a,n):
    assert n>0 and n%2
    acc=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): acc=-acc
        if n%4==a%4==3: acc=-acc
        n,a=a,n%a
    return acc if n==1 else 0

def premier(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def pli(a,b):
    c,d=a+b,b-a
    assert 0<a<b and gcd(a,b)==1 and (a*b*c)%5 and c%2
    A=2*d*d-c*c
    return A,2*A*A-c**4

# Vérifications sur des départs nommés dans les notes et les relectures.
assert pli(1,26)==(521,11441)
for B,ps,sgn in [(11441,(17,673),1),(104977,(113,929),-1),(17,(17,),-1)]:
    s,z=1,1
    for p in ps:
        assert premier(p) and p%8==1
        u=pow(2,(p-1)//4,p)
        assert u in (1,p-1)
        s*=1 if u==1 else -1
        z*=p
    assert z==B and s==sgn
    print('S2',B,'signe de A',s)
tests=[(1,26),(1,2),(8,11),(2,7),(6,11),(4149,109364),(57,116),(1,6)]
for a,b in tests:
    pli(a,b)
    c,d=a+b,b-a
    seq=[]
    for j in range(1,7):
        c=c*c
        d=2*d*d-c
        assert d%8==1
        for i,x in enumerate(seq,1):
            assert jacobi(abs(x),abs(d))==(-1 if j==i+1 and x<0 else 1)
        seq.append(d)
print('Jacobi sur valeurs absolues avant retrait des carrés',len(tests)*15,'paires')
# L'effacement est aussi vérifié sur l'exemple (8,11).
assert pli(8,11)==(-343,104977)
assert jacobi(7,104977)==jacobi(343,104977)==-1

# Énumération modulo 32 de T §21.
for B,p,uv,att in ((17,17,((5,2),(1,3)),(12,14)),
                   (104977,929,((31,4),(23,27)),(0,14))):
    for D,(u,v) in zip((p,-p),uv):
        assert u*u-2*v*v==D
        out=set()
        for a,b in product(range(32),repeat=2):
            if a%2==b%2==0: continue
            L,M=a*a,b*b
            G=u*L+2*(B//D)*(u-v)*M
            h=D*L*L+4*B*L*M+(2*B*B//D)*M*M
            for z in range(32):
                if (z*z-h)%32==0:
                    out.add(tuple(sorted(((G-z)%16,(G+z)%16))))
        assert out=={att}
        print('Descente',B,D,att)

B=104977
q,r=11423,220919
def pts(m):
    def div(x,y): return x*pow(y,-1,m)%m
    def point(d,c,v):
        return div(8*B*d*d,c*c),div(8*B**2*d*v,c**3)
    return (point(3,19,1),point(747,2701,14849),(div(17949209,25),div(2759142077,125)))
def f(x): return x*(x*x-8*B*x+8*B*B)
def fp(x): return 3*x*x-16*B*x+8*B*B
def neg(A,m):
    return None if A is None else (A[0],-A[1]%m)
def add(A,D,m):
    if A is None: return D
    if D is None: return A
    x,y=A
    t,w=D
    if x==t:
        if (w+y)%m==0: return None
        assert w==y
        a,b=fp(x),2*y
    else:
        a,b=w-y,t-x
    # Inversion contrôlée, y compris lors des calculs modulo un carré.
    assert gcd(b,m)==1
    k=a*pow(b,-1,m)%m
    X=(k*k+8*B-x-t)%m
    Y=(k*(x-X)-y)%m
    assert (Y*Y-f(X))%m==0
    return X,Y
def mul(n,A,m):
    if n<0: return mul(-n,neg(A,m),m)
    R=None
    for digit in bin(n)[2:]:
        R=add(R,R,m)
        if digit=='1': R=add(R,A,m)
    return R
def order(A,n,m):
    assert mul(n,A,m) is None
    for p in range(2,n+1):
        if n%p==0 and premier(p):
            assert mul(n//p,A,m) is not None

targets={q:(8680,5227),r:(198989,89617)}


proj={q:(1,2,6,2),r:(1,5,6,5)}
for l,oh,oi,rem in [(q,5712,2856,2417),(r,5523,18410,156006)]:
    N=l+1
    assert premier(l) and B%l and N%7==0 and N%49
    squares={x*x%l for x in range(1,(l+1)//2)}
    assert 1+sum(1 if y==0 else 2 if y in squares else 0
                 for y in (f(x)%l for x in range(l)))==N
    P,Q,R=pts(l)
    D=targets[l]
    assert (D[0]-4*B)%l==0
    assert all((y*y-f(x))%l==0 for x,y in (P,Q,R,D))
    H,I=add(P,Q,l),mul(2,R,l)
    order(H,oh,l)
    order(I,oi,l)
    G=mul(N//7,P,l)
    order(G,7,l)
    assert [mul(N//7,T,l) for T in (P,Q,R,D)]==[mul(i,G,l) for i in proj[l]]
    Y=mul(N//3,H,l)
    order(Y,3,l)
    assert mul(N//3,I,l)==(Y if l==q else None)
    if l==r:
        assert mul(27615,H,l) is None and mul(27615,I,l)==(90936,0)
    m=l*l
    P,Q,R=pts(m)
    Y=mul(N-1,P,m)
    assert Y[0]%l==P[0]%l and Y[0]!=P[0]
    # Z=P+375164(P+Q)-70(2R0). Les coefficients suffisent.
    Z=add(add(mul(375165,P,m),mul(375164,Q,m),m),mul(-140,R,m),m)
    assert (Z[0]%l,Z[1]%l)==neg(D,l)
    assert (Z[0]-4*B)%m==rem*l
    print(l,'ordres',oh,oi,'projection',proj[l],'témoin modulo le carré',Z,'quotient',rem)

a7=[]
for T in pts(49):
    x,y=mul(2,T,49)
    assert y%7==0
    a7.append(2*(y//7)*pow(fp(x),-1,7)%7)
assert a7==[3,2,4]
assert a7==[(v-5*u)%7 for u,v in zip(proj[q][:3],proj[r][:3])]
assert all((3*proj[l][1]-2)%7 for l in (q,r))
assert {(5*s-10*t)%7 for s,t in product((-1,1),repeat=2)}=={1,2,5,6}
assert (3*5-6*5)%7 and (1*0-1*1)%3
assert lcm(5712,5523)==1502256
assert 1502256*210==5712*55230==315473760
assert gcd(q*r,6*(q+1)*(r+1))==1
freq=F(4,315473760)*F(q,q+1)*F(r,r+1)
assert freq==F(2523557737,199047386497075200)
assert freq==F(2,5712)*F(q,q+1)*F(2,55230)*F(r,r+1)
print('Fréquence calculée par la formule',freq,'inverse',float(1/freq))

def decode(p,j,prefix):
    """S_j premier 3 modulo 4. Restitue d/c modulo p."""
    assert j>=2 and len(prefix)==j-2 and premier(p) and p%4==3
    assert p%2**(j+2)==2**(j+2)-1
    t=0
    for i in range(j-1,-1,-1):
        a=(1+t)*pow(2,-1,p)%p
        b=pow(a,(p+1)//4,p)
        assert b*b%p==a and a
        sign=(1 if (-p)%2**(j+3)==1 else -1) if i==0 else (1 if i==j-1 else prefix[i-1])
        t=b if jacobi(b,p)==sign else -b%p
        assert jacobi(t,p)==sign
    return t

for a,b in tests:
    c,d=a+b,b-a
    D=d
    for j in range(1,7):
        D=2*D*D-c**(2**j)
        if j==1: continue
        assert (D-1)%2**(j+3)==(0 if jacobi(2,c)==1 else 2**(j+2))
        assert jacobi(d,abs(D))==1 and jacobi(c,abs(D))==jacobi(2,c)
p=4639
assert decode(p,2,[])==516==5*pow(9,-1,p)%p
assert (2*516**2-1)%p==3665
# Les données du départ ne servent qu’à comparer le résultat.
assert pli(2,7)==(-31,-p)
print('S2 = 4639, direction imposée',decode(p,2,[]))

assert 2*(-4639)**2-9**8==-6079
assert decode(6079,3,[-1])==5*pow(9,-1,6079)%6079
print('S3 = 6079, signe de A négatif, direction imposée',decode(6079,3,[-1]))
# Justification rationnelle des bornes d'arc et du seuil de l'exemple.
assert F(1414213,10**6)**2<2<F(1414214,10**6)**2
assert 4*F(382,1000)**2<2-F(1414214,10**6)
assert 4*F(923880,10**6)**2>2+F(1414214,10**6)
assert max(5-9*F(382,1000),9*F(923880,10**6)-5)*2798<2*4639
assert (9*516-5)%4639==0
print("Tous les contrôles finis ont réussi.")
