#!/usr/bin/env python3
"""ATLAS F2 / B_libre : borne par l'energie multiplicative (sans torsion).
Pour chaque (p, sigma, n) de la tranche : candidats V_n, energie E du nuage
{(+-j [+N/2], +-e)} dans Z/N x F_p, borne K <= (2n E)^(1/4)/4."""
import sys, csv
from math import gcd, isqrt, log
import numpy as np

def factors(n):
    f=[];j=2
    while j*j<=n:
        if n%j==0:
            f.append(j)
            while n%j==0:n//=j
        j+=1
    if n>1:f.append(n)
    return f
def power_trace(z,m,P):
    a,b=2,z
    for bit in bin(m)[2:]:
        c=(a*b-z)%P
        if bit=='0':a,b=(a*a-2)%P,c
        else:a,b=c,(b*b-2)%P
    return a
def gen_trace(p,N):
    pr=factors(N)
    return next(z for z in range(p) if power_trace(z,N,p)==2 and all(power_trace(z,N//l,p)!=2 for l in pr))
def deps(H):
    out=[]
    for q in range(1,isqrt(6*H)+1):
        for m in range(1-q,q):
            if 2*m*m>=q*q or gcd(m,q)!=1:continue
            c,d=3*q*q+4*q*m+6*m*m,q*q+6*q*m+2*m*m
            h=gcd(c,d);c//=h;d//=h
            if 0<d<c<=H and c%2 and d%2 and (c*(c*c-d*d))%5:out.append((q,m,c,d))
    return out
def primes(lo,hi):
    s=bytearray([1])*(hi+1);s[0:2]=b'\0\0'
    for i in range(2,isqrt(hi)+1):
        if s[i]:s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(lo+1,hi+1) if s[i]]
def lucasU(c,d,n,M):
    a,b=0,1
    for bit in bin(n)[2:]:
        a,b=((2*d*a+2*b)*a)%M,(b*b-c*c*a*a)%M
        if bit=='1':a,b=(2*d*a+b)%M,(-c*c*a)%M
    return a

def run(H,w):
    V=deps(H);NH=len(V);hi=H**(9/11)
    tot=dict(cand=0,occ=0,K=0,bound=0,Wtriv=0.0,Wreal=0.0,Wbound=0.0,groups=0,Eoff=0,Ediag=0)
    for p in primes(H//2,H):
        P=p*p
        for sigma in (1,-1):
            N=p-sigma
            zg=gen_trace(p,N)
            y=[2,zg];u=[0,1]
            for j in range(2,N//2+1):
                y.append((zg*y[-1]-y[-2])%p);u.append((zg*u[-1]-u[-2])%p)
            index={y[j]:j for j in range(N//2+1)}
            assert len(index)==N//2+1
            groups={}
            for q,m,c,d in V:
                if c%p==0:continue
                z=2*d*pow(c,-1,p)%p
                j=index.get(z)
                if j is None or j==0 or 2*j==N:continue
                n=N//gcd(N,2*j)
                if n*n<=H or n>hi:continue
                zt=power_trace(y[j],p,P)          # trace de Teichmuller mod p^2
                zd=2*d*pow(c,-1,P)%P
                assert (zd-zt)%p==0
                eps=((zd-zt)//p)%p
                e=eps*pow(u[j],-1,p)%p            # chiffre additif de v/tau(t)
                groups.setdefault(n,[]).append((j,e,q,m,c,d))
            for n,L in groups.items():
                K=sum(1 for t in L if t[1]==0)
                for t in L:
                    if t[1]==0:
                        U=lucasU(t[4],t[5],n,p**3); assert U%P==0
                occ=len({min(t[0],N//2-t[0]) for t in L})
                J=[];E=[]
                for j,e,*_ in L:
                    J+= [j,(-j)%N,(j+N//2)%N,(N//2-j)%N]; E+=[e,(-e)%p,e,(-e)%p]
                J=np.array(J,dtype=np.int64);E=np.array(E,dtype=np.int64)
                keys=((J[:,None]+J[None,:])%N)*p+((E[:,None]+E[None,:])%p)
                _,cnt=np.unique(keys.ravel(),return_counts=True)
                En=int((cnt.astype(np.int64)**2).sum())
                bound=int(((2*n*En)**0.25)/4+1e-9)
                bound=min(bound,occ)
                nprime=n//gcd(2,n);wt=log(p)/(nprime*NH)
                # energie "attendue" sans coincidence : comptee sur les residus seuls
                tot['cand']+=len(L);tot['occ']+=occ;tot['K']+=K;tot['bound']+=bound
                tot['Wtriv']+=wt*occ;tot['Wreal']+=wt*K;tot['Wbound']+=wt*bound;tot['groups']+=1
                w.writerow([H,p,sigma,n,len(L),occ,K,En,bound])
                assert K<=bound
    return NH,tot
if __name__=='__main__':
    Hs=[int(a) for a in sys.argv[1:]]
    with open('energie_mesures.csv','a',newline='') as f:
        w=csv.writer(f)
        for H in Hs:
            NH,t=run(H,w)
            print(H,NH,t,flush=True)
