import sys, collections
from cypari import pari
sys.set_int_max_str_digits(0)
pari.allocatemem(3*10**9)
N=int(sys.argv[1]); M1=int(sys.argv[2]); M2=int(sys.argv[3])
pari('B=104977;E=ellinit([0,-8*B,0,8*B^2,0]);P=[8*B*9/361,8*B^2*3/6859];Q=[8*B*747^2/2701^2,8*B^2*747*14849/2701^3];R=[17949209/25,2759142077/125];')
pari('''prep(q,N)={my(Eq=ellinit(E,q),x4=Mod(4*B,q),y=sqrt(x4*(x4^2-8*B*x4+8*B^2)),M=Map(),v,
 Pq=P*Mod(1,q),Qq=Q*Mod(1,q),Rq=R*Mod(1,q));
 forstep(k=-N+(N%2),N,2,my(W=lift(ellmul(Eq,Rq,k)));if(mapisdefined(M,W,&v),mapput(M,W,concat(v,[k])),mapput(M,W,[k])));
 [Eq,[x4,y],[x4,-y],M,vector(2*N+1,i,ellmul(Eq,Pq,i-N-1)),vector(2*N+1,i,ellmul(Eq,Qq,i-N-1))]}''')
pari('''ks(D,i,j,N)={my(Eq=D[1],S=elladd(Eq,D[5][i+N+1],D[6][j+N+1]),v,r=[]);
 if(mapisdefined(D[4],lift(ellsub(Eq,D[2],S)),&v),r=concat(r,v));
 if(mapisdefined(D[4],lift(ellsub(Eq,D[3],S)),&v),r=concat(r,v));r}''')
pari('''run(N)={my(D1=prep(11423,N),D2=prep(220919,N),n=0,n1=0,n2=0,L1=List(),L2=List(),L=List(),nk=#[k|k<-[-N..N],k%2==0]);
 for(i=-N,N,for(j=-N,N,if((i+j)%2==1&&(i-j)%3!=0, n+=nk;
   my(a=ks(D1,i,j,N),b=ks(D2,i,j,N)); n1+=#a; n2+=#b;
   for(t=1,#a,listput(L1,[i,j,a[t]])); for(t=1,#b,listput(L2,[i,j,b[t]]));
   if(#a&&#b,my(c=setintersect(Set(a),Set(b)));for(t=1,#c,listput(L,[i,j,c[t]]))))));
 [n,n1,n2,Vec(L1),Vec(L2),Vec(L)]}''')
n,n1,n2,L1,L2,L=pari('run(%d)'%N)
n,n1,n2=int(n),int(n1),int(n2)
cv=lambda H:[[int(x) for x in h] for h in H]
L1,L2,L=cv(L1),cv(L2),cv(L)
print("triplets admissibles",n,"| 11423|A :",n1,"(1 sur %.1f)"%(n/n1),"| 220919|A :",n2,"(1 sur %.1f)"%(n/n2))
print("les deux :",len(L),"attendu si independants : %.2f"%(n1*n2/n), flush=True)
def v7(i,j,k):
    return int(pari('my(Z=elladd(E,elladd(E,ellmul(E,P,%d),ellmul(E,Q,%d)),ellmul(E,R,%d)));valuation(Z[1]/(4*B)-1,7)'%(i,j,k)))
for name,H,Mx in (("les deux",L,10**9),("11423 seul (indices <= %d)"%M1,L1,M1),("220919 seul (indices <= %d)"%M2,L2,M2)):
    c=collections.Counter()
    for i,j,k in H:
        if max(abs(i),abs(j),abs(k))<=Mx: c[v7(i,j,k)]+=1
    tot=sum(c.values()); odd=sum(v for a,v in c.items() if a%2)
    print(name,": v7(A)",sorted(c.items()),"| 7 reste :",odd,"/",tot, flush=True)
    if name=="les deux": print("  triplets :",H, flush=True)
