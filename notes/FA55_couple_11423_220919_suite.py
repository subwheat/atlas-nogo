import sys, time, itertools, collections
from cypari import pari
sys.set_int_max_str_digits(0)
pari.allocatemem(6*10**9)
pari('B=104977;E=ellinit([0,-8*B,0,8*B^2,0]);P=[8*B*9/361,8*B^2*3/6859];Q=[8*B*747^2/2701^2,8*B^2*747*14849/2701^3];R=[17949209/25,2759142077/125];')
pari('hit(q,i,j,k)=my(Eq=ellinit(E,q),Z=elladd(Eq,elladd(Eq,ellmul(Eq,P*Mod(1,q),i),ellmul(Eq,Q*Mod(1,q),j)),ellmul(Eq,R*Mod(1,q),k)));#Z==2&&Z[1]==Mod(4*B,q)')
H=(-3,350,114); u=(36,-48,776); w=(6,-700,-228); t=(396,-42,-318)
K=int(sys.argv[1]); cand=[]
for x,y,z in itertools.product(range(-K,K+1),repeat=3):
    i,j,k=[H[m]+x*u[m]+y*w[m]+z*t[m] for m in range(3)]
    if (i+j)%2==1 and k%2==0 and (i-j)%3!=0 and int(pari('hit(11423,%d,%d,%d)&&hit(220919,%d,%d,%d)'%(i,j,k,i,j,k))):
        cand.append((max(abs(i),abs(j),abs(k)),i,j,k))
cand.sort(); print("cas communs trouves :",len(cand),flush=True)
c=collections.Counter(); t0=time.time()
for m,i,j,k in cand:
    if m>int(sys.argv[2]): continue
    v=int(pari('my(Z=elladd(E,elladd(E,ellmul(E,P,%d),ellmul(E,Q,%d)),ellmul(E,R,%d)));valuation(Z[1]/(4*B)-1,7)'%(i,j,k)))
    c[v]+=1; print((i,j,k),"v7(A) =",v,"%.0fs"%(time.time()-t0),flush=True)
print("bilan v7(A) :",sorted(c.items()))
