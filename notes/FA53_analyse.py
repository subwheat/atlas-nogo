import json,sys,collections,math
o=json.load(open(sys.argv[1])); Lmax=float(sys.argv[2])
o=[x for x in o if x['vsign']==1]
print("departs",len(o),"dont 5|d:",sum(x['d5'] for x in o), "A>0:",sum(x['sgn'] for x in o))
import statistics
dd=[x['h']-2*x['logc'] for x in o]; print("h_pari - 2 log c : min %.2f max %.2f"%(min(dd),max(dd)))
print("signatures distinctes (40 premiers):",len(set(tuple(x['sig']) for x in o)), "avec un zero:",sum(0 in x['sig'] for x in o))
K=6
print("L  N(h<=L)  N/L^1.5  | freq des mots sur (3,7,11) dans la coquille")
words=collections.Counter(tuple(x['sig'][:3]) for x in o)
top=[w for w,_ in words.most_common(6)]
print("mots:",top, "nb mots realises",len(words))
prev=0
for k in range(1,K+1):
    L=Lmax*k/K
    S=[x for x in o if x['h']<=L]; sh=[x for x in S if x['h']>Lmax*(k-1)/K]
    c=collections.Counter(tuple(x['sig'][:3]) for x in S)
    print("%6.0f %5d %.5f |"%(L,len(S),len(S)/L**1.5)," ".join("%.3f"%(c[w]/len(S)) for w in top))
# compatibilite : meme S1 possible seulement si accord partout ou les deux sont non nuls
n=0
sg=[x['sig'] for x in o]
import itertools
for i in range(len(sg)):
    a=sg[i]
    for j in range(i):
        b=sg[j]
        if all(u==v or u==0 or v==0 for u,v in zip(a,b)): n+=1
print("paires compatibles avec une meme premiere trace:",n,"sur",len(sg)*(len(sg)-1)//2)
