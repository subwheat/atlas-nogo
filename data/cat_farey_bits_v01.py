# Controle exhaustif de la proposition : sigma(F(t)) = (1,1,1) - sigma(t), F involution, sommes.
from math import gcd
N=3000; n=0
def F(a,b):
    d,u,v=b-a,2*a+b,a+2*b; g=gcd(d,3); return d//g,u//g,v//g,g
def sig(a,b,c):
    P=a*b*c; return (P%3==0,P%4==0,P%5==0)
for c in range(3,N+1):
    for a in range(1,(c+1)//2):
        b=c-a
        if gcd(a,b)!=1: continue
        d,u,v,g=F(a,b)
        assert 0<d<u and d+u==v and gcd(d,u)==1
        assert F(d,u)[:3]==(a,b,c)
        assert v==(2*c-a)//g and ((g==1)==(a*b*c%3==0)) and ((v>c)==(g==1))
        s,t=sig(a,b,c),sig(d,u,v)
        assert all(x!=y for x,y in zip(s,t)),(a,b,c)
        n+=1
print("triplets primitifs controles :",n,"c <=",N)
