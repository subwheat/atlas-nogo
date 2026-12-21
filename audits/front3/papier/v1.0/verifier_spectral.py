"""Contrôles finis de la note ATLAS Lucas spectral. Python >= 3.9, sans dépendance."""
from math import gcd,isqrt
from collections import Counter, defaultdict
from controle import mul,add,S,crible,log_entier,intervalle
from croise import racines,par_conique,par_parametres
if not __debug__:
    raise SystemExit("Ne pas désactiver les assertions.")

def fourth(g):
    s=mul(g,g)
    return mul(s,s)
C=[3,4,6]
B=[1,6,2]
V=[1,0,-2]
octique=add([98*x for x in fourth(V)],fourth(C),-1)
def rho(p):
    if p%16==15: return 4
    if p%16!=1: return 0
    return 8 if pow(392,(p-1)//4,p)==1 else 0
def somme(N):
    lo=hi=0
    dist=Counter()
    for p in crible(N)[4:]:
        r=rho(p)
        assert r==racines(octique,p),(p,r)
        dist[r]+=1
        if not r: continue
        a,b=log_entier(p)
        z=4*(p*p-1)
        lo+=r*a//z
        hi+=(r*b+z-1)//z
    M=N-16
    num=3*M*(log_entier(M)[1]+S)
    den=16*(M*M-1)
    err=(num+den-1)//den
    print('Octique (puissances croissantes de m)',octique)
    print('Trace et PGCD de 11 à',N, 'comparaisons',sum(dist.values()),sorted(dist.items()))
    print('Somme partielle',intervalle(lo,hi))
    print('Queue majorée',intervalle(0,err))
    print('C8',intervalle(lo,hi+err))

def depart(m,q):
    c=3*q*q+4*q*m+6*m*m
    d=q*q+6*m*q+2*m*m
    v=q*q-2*m*m
    return c,d,v

def direct(m,q,p,horizon):
    c,d,u=depart(m,q)
    z=p*p
    if c*(d*d-c*c)%p==0: return (0,False)
    a,b=0,1
    for i in range(2,horizon+1):
        a,b=b,(2*d*b-c*c*a)%z
        if not b%p:
            return (i,b==0)
    return (0,False)

def local(A=199,N=32):
    tests=dirs=double=inf=0
    rangs=Counter()
    for p in crible(A)[4:]:
        for m,q in [(t,1) for t in range(p)]+[(1,0)]:
            n,_=direct(m,q,p,N)
            if n<7: continue
            assert (p-1)%n==0 or (p+1)%n==0
            dirs+=1
            inf+=int(q==0)
            rangs[n]+=1
            k=0
            for i in range(p):
                x,y=(m+i*p,q) if q else (1,i*p)
                a,b=direct(x,y,p,N)
                assert a==n
                k+=int(b)
                tests+=1
                c,d,u=depart(x,y)
                assert (a==8 and b)==((98*u**4-c**4)%(p*p)==0)
            assert k==1
            double+=k
    assert double==dirs and inf and len(rangs)==N-6
    print('Rangs 7 à',N,'et p de 11 à',A,'directions',dirs,'dont infini',inf,'tests p²',tests,'relevés',double)
    print('Directions par rang',sorted(rangs.items()))

def hauteurs(H=5000):
    a=Counter(par_conique(H))
    b=Counter(par_parametres(H))
    assert a==b and max(a.values())==1
    print('Conique et pentes, H =',H,'départs',len(a))
    for c,d,u in a:
        x,y=0,1
        for i in range(8):
            x,y=y,2*d*y-c*c*x
            if i==3: u4=x
        assert x==2*u4*(98*u**4-c**4)

def etoiles(T=32,L=257):
    # Compare directement toutes les pentes et les niveaux d'une direction.
    def key(m,q,p,j):
        z=p**j
        if q%p: return (0,m*pow(q,-1,z)%z)
        return (1,q*pow(m,-1,z)%z)
    pts=[(m,q) for q in range(T+1) for m in range(-T,T+1)
         if gcd(m,q)==1 and (q or m==1)]
    g=[(m,q,98*u**4-c**4) for m,q in pts for c,d,u in [depart(m,q)]]
    assert all(x for _,_,x in g)
    total=0
    gain=0
    high=0
    byroot=defaultdict(list)
    for p in crible(L)[4:]:
        for m,q,x in g:
            if x%(p*p): continue
            e=0
            while x%p==0:
                x//=p; e+=1
            r=key(m,q,p,1)
            byroot[p,r].append((e,m,q))
    for (p,r),group in byroot.items():
        w=max(e for e,m,q in group)-1
        total+=len(group)
        gain+=w
        assert sum(1 for e,m,q in group if p**e>2*T*T)<=1
        high+=sum(e-1 for e,m,q in group if p**e>2*T*T)
        for j in range(2,w+2):
            assert len({key(m,q,p,j) for e,m,q in group if e>=j})==1
    assert high<=gain
    print('Boîte',T,'p<=',L,'pentes',len(g),'incidences',total,'directions distinctes',len(byroot),
          'somme des maxima sans log',gain,'part p^e>2T²',high)

if __name__=='__main__':
    hauteurs()
    local()
    etoiles()
    somme(10**6)
