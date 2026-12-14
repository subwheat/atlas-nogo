from cypari import pari
from math import gcd,lcm
fam=[(159221137,173,59,3,[(167,84),(727,364)]),(28605457,83,19,5,[]),(13578577,61,3,13,[]),(6316897,71,23,9,[]),(132756977,123,29,11,[])]
for B,c,d,h,qs in fam:
    pari('B=%d;E=ellinit([0,-8*B,0,8*B^2,0]);P=[8*B*%d^2/%d^2,8*B^2*%d/%d^3];E13=ellinit(E,13);P13=P*Mod(1,13);'%(B,d,c,d,c))
    v={n:int(pari('valuation(ellmul(E,P,%d)[1]/(4*B)-1,7)'%n)) for n in range(1,56,2)}
    assert all(x>=1 for x in v.values())
    bad=sorted(n for n in v if v[n]>=2)
    ok28=sorted(set(min(n%28,28-n%28) for n in bad)); per28=all((v[n]>=2)==(min(n%28,28-n%28) in ok28) for n in v)
    x13={n:int(pari('my(Z=ellmul(E13,P13,%d));if(#Z<2,kronecker(-2,13),kronecker(lift(-(Z[1]/(4*B)-1)),13))'%n)) for n in range(1,14,2)}
    mot="".join('+' if x13[n]==1 else '-' for n in range(1,14,2))
    # loi limite sur n impair, pgcd(n,6)=1, modulo 84 : classes equiprobables
    cl=[n for n in range(1,85,2) if gcd(n,6)==1]
    def risk(n): return min(n%28,28-n%28) in ok28
    res={}
    for s in (1,-1):
        S=[n for n in cl if x13[n%14 if n%14 in x13 else 14-n%14 if (14-n%14) in x13 else n%14]==s]
        r=sum(risk(n) for n in S)
        # sur une classe a risque : une orientation sur deux donne 49|A... ici n fixe l'orientation ; 49|A puis effacement 7/8
        res[s]=(len(S),r)
    print("B=%d | 49|A ssi n=±%s mod 28 (annonce ±%d, periodique:%s) | mot %s | X13=+ : %d classes dont %d a risque ; X13=- : %d dont %d"%(B,ok28,h,per28,mot,res[1][0],res[1][1],res[-1][0],res[-1][1]))
    for q,o in qs:
        pari('Eq=ellinit(E,%d);Pq=P*Mod(1,%d)'%(q,q))
        hit=[n for n in range(1,o*3+1,2) if gcd(n,6)==1 and int(pari('my(Z=ellmul(Eq,Pq,%d));#Z==2&&Z[1]==Mod(4*B,%d)'%(n,q)))]
        print("   q=%d : ordre de P %s ; q|A pour n mod %d dans %s ; a risque (49|A) : %s ; X13 : %s"%(q,pari('ellorder(Eq,Pq)'),o,sorted(set(n%o for n in hit)),sorted(set(risk(n) for n in hit)),sorted(set(x13[n%14] if n%14 in x13 else x13[14-n%14] for n in hit))))
