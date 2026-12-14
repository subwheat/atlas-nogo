import sys, math, collections
from cypari import pari
N=int(sys.argv[1])
core=lambda n:int(pari('core(%d)'%n))
jac=lambda a,b:int(pari('kronecker(%d,%d)'%(a,b)))
isp=lambda n:int(pari('isprime(%d)'%n))
K=math.cos(math.pi/4)*math.sin(math.pi/8); s8=math.sin(math.pi/8)
fam=collections.defaultdict(list); nj=0; bad=0; n2=0; bad2=0; n3=0; bad3=0
for c in range(3,N+1,2):
    for d in range(1,c,2):
        if math.gcd(c,d)>1: continue
        a,b=(c-d)//2,(c+d)//2
        if a*b*c%5==0: continue
        D1=2*d*d-c*c; D2=2*D1*D1-c**4
        S1,S2=core(abs(D1)),core(abs(D2)); e1=1 if D1>0 else -1; e2=1 if D2>0 else -1
        fam[(e2,S2)].append((c,d,e1))
        if c<=int(sys.argv[2]):
            D=[d,D1,D2]
            for i in range(3,6): D.append(2*D[-1]**2-c**(2**i))
            S=[None,S1,S2,core(abs(D[3])) if c<=60 else abs(D[3]),abs(D[4]),abs(D[5])]
            S[1]=S1
            for i in range(1,6):
                for j in range(i+1,6):
                    nj+=1; want=(1 if D[i]>0 else -1) if j==i+1 else 1
                    if jac(S[i] if i<3 or c<=60 else core(S[i]) if i==3 and c<=60 else S[i],S[j])!=want: bad+=1
            # bit en 2 (S3): eps_j S_j mod 2^(j+3)
            for j in (2,):
                n3+=1; r=(e2*S2)%32; kr=jac(2,c)
                if r!=(1 if kr==1 else 17): bad3+=1
print("Jacobi : paires testees",nj,"echecs",bad," | bit en 2 (date 2) :",n3,"echecs",bad3)
# paragraphe 2 : tous les premiers de S2 valent 1 mod 4 -> signe de A impose
for (e2,S2),L in fam.items():
    f=[int(p) for p in pari('factor(%d)[,1]'%S2)] if S2>1 else []
    if f and all(p%4==1 for p in f):
        eta=1
        for p in f:
            x=pow(2,(p-1)//4,p); eta*= 1 if x==1 else -1
        for c,d,e1 in L:
            n2+=1; bad2+= e1!=eta
print("signe de A impose par S2 (premiers 1 mod 4) : departs",n2,"echecs",bad2)
# bornes de collision
w3=None; n3f=0; npairs=0; viol=0
w1=None; n1f=0; npairs1=0; viol1=0
for (e2,S2),L in fam.items():
    if len(L)<2 or not isp(S2): continue
    if S2%4==3:
        n3f+=1
        for x in range(len(L)):
            for y in range(x+1,len(L)):
                npairs+=1; r=S2/(L[x][0]*L[y][0])
                if r>=K: viol+=1
                if w3 is None or r>w3[0]: w3=(r,S2,L[x][:2],L[y][:2])
    elif all(e1<0 for _,_,e1 in L):
        n1f+=1
        for x in range(len(L)):
            for y in range(x+1,len(L)):
                npairs1+=1; r=S2/(L[x][0]*L[y][0])
                if r>=s8: viol1+=1
                if w1 is None or r>w1[0]: w1=(r,S2,L[x][:2],L[y][:2])
print("p = 3 mod 4 : familles a plusieurs departs",n3f,"paires",npairs,"violations",viol,"pire rapport p/(cc')",w3,"borne %.6f"%K)
print("p = 1 mod 4, A<0 : familles",n1f,"paires",npairs1,"violations",viol1,"pire",w1,"borne %.6f"%s8)
print("famille S2=4639, F<0 :",sorted(fam[(-1,4639)])[:5], "| direction 5/9 mod 4639 =",5*pow(9,-1,4639)%4639)
print("familles S2 premier 3 mod 4 :",sum(1 for (e,S) in fam if S%4==3 and isp(S)),"dont a un seul depart",sum(1 for (e,S),L in fam.items() if S%4==3 and isp(S) and len(L)==1))
# paragraphe 4, date 2 : la direction d/c mod p reconstruite depuis p seul
nd=0; badd=0
for (e2,S2),L in fam.items():
    p=S2
    if p%4!=3 or not isp(p): continue
    chi=lambda x:1 if pow(x,(p-1)//2,p)==1 else -1
    h=pow(2,-1,p); t1=pow(h,(p+1)//4,p)
    if chi(t1)!=1: t1=p-t1
    y=(1+t1)*h%p; t0=pow(y,(p+1)//4,p)
    assert t0*t0%p==y
    want=1 if (-p)%32==1 else -1
    if chi(t0)!=want: t0=p-t0
    for c,d,e1 in L:
        nd+=1; badd+= (d*pow(c,-1,p)-t0)%p!=0
print("direction d/c mod p retrouvee depuis p seul : departs",nd,"echecs",badd)
