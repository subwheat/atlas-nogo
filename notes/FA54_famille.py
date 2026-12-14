import sys, math, json, itertools
from cypari import pari
from math import gcd, isqrt, log
import numpy as np
sys.set_int_max_str_digits(0)
B=int(sys.argv[1]); Lmax=float(sys.argv[2])
pari.allocatemem(3*10**9)
pari('E=ellinit([0,-8*(%d),0,8*(%d)^2,0])'%(B,B))
pari('G=ellrank(E,1)[4]'); pari('G=ellsaturation(E,G,100)')
r=int(pari('#G')); print("rang",r)
M=np.array([[float(pari('ellheightmatrix(E,G)[%d,%d]'%(i+1,j+1))) for j in range(r)] for i in range(r)])
Mi=np.linalg.inv(M); R=[int(math.sqrt(Lmax*Mi[i][i]))+1 for i in range(r)]
E=pari('E'); T=pari('[0,0]'); G=[pari('G[%d]'%(i+1)) for i in range(r)]
tabs=[{z:pari.ellmul(E,G[i],z) for z in range(-R[i],R[i]+1)} for i in range(r)]
out=[]
def v7(x):
    e=0
    while x%7==0: x//=7; e+=1
    return e
for z in itertools.product(*[range(-R[i],R[i]+1) for i in range(r)]):
    zz=np.array(z); hz=float(zz@M@zz)
    if hz>Lmax: continue
    Z=tabs[0][z[0]]
    for i in range(1,r): Z=pari.elladd(E,Z,tabs[i][z[i]])
    for tor in (0,1):
        W=pari.elladd(E,Z,T) if tor else Z
        if len(W)<2 or not (W[1]>0): continue
        U=W[0]; sn=int(U.numerator()); sd=int(U.denominator())*8*B
        if sd<0: sn,sd=-sn,-sd
        g=gcd(sn,sd); sn//=g; sd//=g
        if sn<=0: continue
        d=isqrt(sn); c=isqrt(sd)
        if d*d!=sn or c*c!=sd or not (c%2 and d%2 and d<c): continue
        a=(c-d)//2; b=(c+d)//2
        if (a*b*c)%5==0: continue
        A=2*d*d-c*c
        out.append((hz, A>0, v7(A), A%3 and (1 if pow(abs(A)%3,1,3)==1 else -1)))
print("departs",len(out))
K=6
for k in range(1,K+1):
    L=Lmax*k/K; S=[x for x in out if x[0]<=L]
    if not S: continue
    n=len(S); pos=sum(x[1] for x in S); s7=[x for x in S if x[2]>0]
    print("%7.0f n=%5d  P(A>0)=%.4f  7|A:%5d dont A>0:%5d  7|S1 (v7 impair):%5d"%(L,n,pos/n,len(s7),sum(x[1] for x in s7),sum(x[2]%2 for x in s7)), " [A>0 et 7 ne divise pas A:%d]"%sum(1 for x in S if x[1] and x[2]==0))
