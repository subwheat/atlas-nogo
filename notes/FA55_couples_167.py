import sys
from cypari import pari
sys.set_int_max_str_digits(0)
pari.allocatemem(3*10**9)
N=int(sys.argv[1])
pari('B=104977;E=ellinit([0,-8*B,0,8*B^2,0]);P=[8*B*9/361,8*B^2*3/6859];Q=[8*B*747^2/2701^2,8*B^2*747*14849/2701^3];R=[17949209/25,2759142077/125];')
# projections b_q et valeur sur la cible
for q in (167,11423,220919):
    pari('q=%d;Eq=ellinit(E,q);Nq=ellcard(Eq);G=ellmul(Eq,P*Mod(1,q),Nq/7);x4=Mod(4*B,q);yD=sqrt(x4*(x4^2-8*B*x4+8*B^2));'%q)
    pari('idx(W)=my(H=ellmul(Eq,W,Nq/7));for(k=0,6,if(ellmul(Eq,G,k)==H,return(k)));-1')
    print(q,"N_q",pari('Nq'),"b(P,Q,R0)",pari('[idx(P*Mod(1,q)),idx(Q*Mod(1,q)),idx(R*Mod(1,q))]'),"b(cible)",pari('[idx([x4,yD]),idx([x4,-yD])]'))
# recherche des triplets admissibles avec 167 | A et q2 | A
pari('''hits(q2,N)={my(E1=ellinit(E,167),E2=ellinit(E,q2),x1=Mod(4*B,167),x2=Mod(4*B,q2),L=List(),n=0,n1=0,
 P1=P*Mod(1,167),Q1=Q*Mod(1,167),R1=R*Mod(1,167),P2=P*Mod(1,q2),Q2=Q*Mod(1,q2),R2=R*Mod(1,q2),
 TP=vector(168,i,ellmul(E1,P1,i-1)),TQ=vector(168,i,ellmul(E1,Q1,i-1)),TR=vector(168,i,ellmul(E1,R1,i-1)),
 UP=vector(2*N+1,i,ellmul(E2,P2,i-N-1)),UQ=vector(2*N+1,i,ellmul(E2,Q2,i-N-1)),UR=vector(2*N+1,i,ellmul(E2,R2,i-N-1)));
 for(i=-N,N,for(j=-N,N,if((i+j)%2==1&&(i-j)%3!=0,
   my(S=elladd(E1,TP[i%168+1],TQ[j%168+1]),S2=0);
   forstep(k=-N+(N%2),N,2, n++; my(Z=elladd(E1,S,TR[k%168+1]));
     if(#Z==2&&Z[1]==x1, n1++; if(S2===0,S2=elladd(E2,UP[i+N+1],UQ[j+N+1])); my(W=elladd(E2,S2,UR[k+N+1])); if(#W==2&&W[1]==x2,listput(L,[i,j,k])))))));
 [n,n1,Vec(L)]}''')
import collections
for q2,pred in ((11423,"v7(A)=1 toujours"),(220919,"v7(A)>=2 toujours")):
    n,n1,H=pari('hits(%d,%d)'%(q2,N))
    n=int(n); H=[[int(x) for x in h] for h in H]
    print("\ncouple 167 +",q2,": triplets",n,"avec 167|A",int(n1),"(attendu n/84 = %.0f)"%(n/84),"avec les deux",len(H))
    c=collections.Counter()
    for i,j,k in H:
        v=int(pari('my(Z=elladd(E,elladd(E,ellmul(E,P,%d),ellmul(E,Q,%d)),ellmul(E,R,%d)));valuation(Z[1]/(4*B)-1,7)'%(i,j,k)))
        c[v]+=1
    print("  v7(A) :",sorted(c.items()),"  prediction :",pred, flush=True)
