"""Contrôle du témoin de dépendance 7, 28 447. Aucune entrée requise."""
from math import isqrt
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")
def premier(n):
    return n >= 2 and all(n%d for d in range(2,1+isqrt(n)))
B,q = 104977,28447
assert premier(q) and q+1==32*7*127 and premier(127)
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

T=[red(z,49) for z in (P,Q,R)]
assert T==[(27,9),(20,16),(38,29)]
doubles=[add(z,z,49) for z in T]
assert doubles==[(15,42),(15,28),(15,7)]
assert (4*B)%49==27 and (df(15)%7)==4
assert [2*(y//7)*pow(df(x),-1,7)%7 for x,y in doubles]==[3,2,4]
print("En 49, les doubles valent",doubles)
Dq=(21650,2860)
assert Dq[0]==4*B%q and (Dq[1]**2-f(Dq[0]))%q==0
T=[red(z,q) for z in (P,Q,R)]+[Dq]
m=4064
G=mul(m,T[0],q)
assert G==(4443,6227) and mul(7,G,q) is None
assert [mul(m,Z,q) for Z in T]==[mul(i,G,q) for i in [1,3,6,5]]
print("En",q,"le point",G,"est d’ordre 7 et les multiples sont 1,3,6,5.")
i,j,k=8,3,-2
assert (i+j)%2 and k%2==0 and (i-j)%3
u,v,w=[red(z,q*q) for z in (P,Q,R)]
Z=add(add(mul(i,u,q*q),mul(j,v,q*q),q*q),mul(k,w,q*q),q*q)
assert Z==(351655017,758940373)
assert tuple(t%q for t in Z)==Dq
assert (Z[0]-4*B)%(q*q)==12347*q
print("En q², le témoin (8,3,-2) donne",Z,"et la valuation de A vaut 1.")
# Complément pour le calcul de la fréquence
r={x*x%q for x in range(1,1+q//2)}
assert sum(1 if (t:=f(a)%q)==0 else 2 if t in r else 0 for a in range(q))+1==28448
assert 2 in r
for H,n in zip(T,(14224,1778)):
    assert n in (16*7*127,2*7*127)
    assert mul(n,H,q) is None and all(mul(n//p,H,q) for p in (2,7,127))
assert u==(789077992,788801453)
L=mul(14223,u,q*q)
assert L==(208588510,150262464) and L[0]!=u[0]
print("Ordres du groupe, de P et Q",28448,14224,1778)
print("14223 P en q²",L,"distinct de -P")
print("Fréquence limite de q dans S₁",F(4*q,(q+1)**2))

# Les trois contrôles indépendants modulo 7
def taille(p):
    r={j*j%p for j in range(1,1+p//2)}
    return sum(1 if (t:=f(a)%p)==0 else 2 if t in r else 0 for a in range(p))+1
assert taille(5)==6 and taille(7)==8
assert all(mul(4,(a,b),7) is None for a in range(7) for b in range(7) if (f(a)-b*b)%7==0)
mat=[]
for ell,N,H,ligne in [(13,14,(12,4),(1,5,1)),(167,168,(48,34),(1,1,6)),(181,182,(142,160),(1,6,1))]:
    assert premier(ell) and taille(ell)==N and N%7==0 and N%49
    assert H and mul(7,H,ell) is None
    assert [mul(N//7,red(z,ell),ell) for z in (P,Q,R)]==[mul(i,H,ell) for i in ligne]
    mat.append(ligne)
    print("Premier, ordre, générateur et ligne",ell,N,H,ligne)
(a,b,c),(d,e,t),(g,h,k)=mat
assert (a*(e*k-t*h)-b*(d*k-t*g)+c*(d*h-e*g)) == -5
print("Déterminant -5, soit 2 modulo 7")
assert red(P,5)==(4,4) and red(Q,5)==(4,1) and R[0].denominator==25
assert mul(3,red(P,5),5) is None and mul(5,red(P,5),5)==(4,1)
assert B%q not in r and 2 in r
assert (q+1)//7==4064
assert red(P,7)==red(Q,7)==(6,2)
assert R[0]/929==F(139,5)**2
assert premier(113) and premier(929)
assert 104977==113*929 and pow(2,(q-1)//2,q)==1
assert all(mul(j,G,q) for j in range(1,7))
assert (3*5)%7 not in (3,4)
assert 4*B%49==27
assert taille(11)==18 and 28448%7==0 and 28448%49!=0
assert mul(2,red(P,7),7)==(1,0)
print("Contrôle des données supplémentaires réussi.")

# Un second calcul, dans les rationnels, construit le départ entier.
from math import gcd
def somme(A,C):
    x,y=A
    z,w=C
    m=df(x)/(2*y) if A==C else (w-y)/(z-x)
    u=m*m+8*B-x-z
    v=m*(x-u)-y
    assert v*v==f(u)
    return u,v

P2=somme(P,P)
P4=somme(P2,P2)
P8=somme(P4,P4)
Q3=somme(somme(Q,Q),Q)
r,s=somme(R,R)
W=somme(somme(P8,Q3),(r,-s))
assert red(W,q*q)==Z
t2=W[0]/(8*B)
d,c=isqrt(t2.numerator),isqrt(t2.denominator)
assert t2==F(d*d,c*c) and 0<d<c and d%2==c%2==1
a,b=(c-d)//2,(c+d)//2
v=abs(W[1])*c**3/(8*B**2*d)
assert gcd(a,b)==1 and a*b*c%5 and v.denominator==1
A=2*d*d-c*c
assert 2*A*A-c**4==B*v**2
assert A%49==28 and A%(q*q)==513070092 and A%q==0
assert len(str(c))==162
print("Témoin entier pour bêta 104977")
for cle,valeur in (("a",a),("b",b),("c",c),("d",d),("v",v),("A",A)):
    print(cle,"=",valeur)
print("A modulo 49 et q^2",A%49,A%(q*q))
print("Valuations en 7 et 28447 égales à 1")
# Classe 113 sur la courbe duale du paragraphe 21.
x,y=F(113*435**2,8**2),F(113*435*3151231,8**3)
assert y*y==x*(x*x+4*B*x+2*B*B)
print("Point de la courbe duale contrôlé.")
