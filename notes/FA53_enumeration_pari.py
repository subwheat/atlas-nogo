import sys, math, json, itertools
from cypari import pari
from math import gcd, isqrt, log
sys.set_int_max_str_digits(0)
B=104977
pari.allocatemem(3*10**9)
pari('E=ellinit([0,-8*104977,0,8*104977^2,0])')
pari('G=[[37896697/9, 209383240051/27], [2372480200/19321, 10138556886680/2685619], [21439264/361, 341796301616/6859]]')
pari('G=ellsaturation(E,G,100)'); print("base saturee", pari('G'))
pari('M=ellheightmatrix(E,G)'); print(pari('M'), "reg", pari('matdet(M)'))
M=[[float(pari('M[%d,%d]'%(i+1,j+1))) for j in range(3)] for i in range(3)]
P0=pari('[8*104977*9/361, 8*104977^2*3/6859]'); print("h(P) pari", pari('ellheight(E,[8*104977*9/361, 8*104977^2*3/6859])'), "log 19", log(19))
Lmax=float(sys.argv[1])   # en unites pari
def q(z): return sum(M[i][j]*z[i]*z[j] for i in range(3) for j in range(3))
# boite
import numpy as np
Mi=np.linalg.inv(np.array(M)); R=[int(math.sqrt(Lmax*Mi[i][i]))+1 for i in range(3)]
print("boite",R)
PR=[3,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,127,131,137,139,149,151,157,163,167,173,179,181,191]
def leg(x,p):
    s=pow(x%p,(p-1)//2,p); return -1 if s==p-1 else s
out=[]; npts=0
G1,G2,G3=[pari('G[%d]'%i) for i in (1,2,3)]
E=pari('E'); T=pari('[0,0]')
for z1 in range(-R[0],R[0]+1):
  A1=pari.ellmul(E,G1,z1)
  for z2 in range(-R[1],R[1]+1):
    A2=pari.elladd(E,A1,pari.ellmul(E,G2,z2))
    Z=pari.elladd(E,A2,pari.ellmul(E,G3,-R[2]))
    for z3 in range(-R[2],R[2]+1):
      if z3>-R[2]: Z=pari.elladd(E,Z,G3)
      hz=q((z1,z2,z3))
      if hz>Lmax: continue
      for tor in (0,1):
        W=pari.elladd(E,Z,T) if tor else Z
        npts+=1
        if len(W)<2: continue
        U=W[0]; num=int(U.numerator()); den=int(U.denominator())
        # s=U/(8B)=d^2/c^2
        sn=num; sd=den*8*B; g=gcd(sn,sd); sn//=g; sd//=g
        if sn<=0: continue
        d=isqrt(sn); c=isqrt(sd)
        if d*d!=sn or c*c!=sd: continue
        if not (c%2 and d%2 and d<c): continue
        a=(c-d)//2; b=(c+d)//2
        if (a*b*c)%5==0: continue
        A=2*d*d-c*c; F=2*A*A-c**4
        assert F%B==0; v=isqrt(F//B); assert v*v*B==F   # meme deuxieme trace (a carre pres)
        sig=tuple(leg(abs(A),p) for p in PR)
        out.append(dict(z=(z1,z2,z3,tor),h=hz,logc=log(c),d5=d%5==0,sgn=(A>0),sig=sig,v7=next(e for e in range(1,10**6) if abs(A)%7**(e+1)),vsign=int(W[1]>0)))
print("points",npts,"departs (2 points chacun)",len(out))
json.dump(out,open('out7_%g.json'%Lmax,'w'))
