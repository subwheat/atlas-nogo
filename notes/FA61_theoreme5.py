"""Etape 22, relecture du theoreme 5 de l'etape 21 : test des inegalites deterministes
(13), (14), 2K - N* <= 2b et 2K - C <= 5b sur des groupes artificiels, listes aleatoires
courtes, paires retirees aleatoires. eps = vrai maximum de Fourier de la liste (pas L^-2)."""
import random, cmath, math
random.seed(2105)
def comps(adj):
    col={};nb=[];bi=[]
    for r in adj:
        if r in col: continue
        comp=[r];col[r]=0;odd=False
        for u in comp:
            for v in adj[u]:
                if v not in col: col[v]=1-col[u];comp.append(v)
                elif col[v]==col[u]: odd=True
        (nb if odd else bi).append(comp)
    return nb,bi,col
tests=0; serre=0.0; stats=[]
for N in (101,128,257,360,601):
    chars=[[cmath.exp(2j*math.pi*k*t/N) for t in range(N)] for k in range(1,N)]
    for rep in range(60):
        dens=random.choice([0.05,0.1,0.2,0.4,0.8])
        S=[u for u in range(N) if random.random()<dens]
        if len(S)<2: continue
        m=random.choice([3,5,10,20,40,80])
        T=[random.randrange(N) for _ in range(m)]
        eps=max(abs(sum(ch[t] for t in T))/m for ch in chars)
        # paires retirees : diagonale (meme depart) + fraction aleatoire, symetrique
        frac=random.choice([0,0,0.01,0.05])
        Sset=set(S); ret=set((u,u) for u in S)
        for u in S:
            for v in S:
                if u<v and random.random()<frac: ret.add((u,v));ret.add((v,u))
        cnt=[0]*N
        for u,v in ret: cnt[(u+v)%N]+=1
        D=sum(cnt[t] for t in T)/m
        b=N*eps+math.sqrt(N*D)
        adj={u:set() for u in S}
        for t in set(T):
            for u in S:
                v=(t-u)%N
                if v in Sset and (u,v) not in ret: adj[u].add(v)
        nb,bi,col=comps(adj)
        # (13) et (14) sur des couples U,V sans arete : unions de composantes
        allc=nb+bi; random.shuffle(allc)
        for cut in range(1,len(allc)):
            U=sum(allc[:cut],[]);V=sum(allc[cut:],[])
            conv=sum(1 for t in T for u in U if (t-u)%N in set(V))/m
            assert abs(conv-len(U)*len(V)/N)<=eps*math.sqrt(len(U)*len(V))+1e-9
            assert conv<=D+1e-9 and math.sqrt(len(U)*len(V))<=b+1e-9
            if cut>30: break
        for c in (0,1):
            I=[u for comp in bi for u in comp if col[u]==c]
            assert len(I)<=b+1e-9
        Nst=sum(map(len,nb)); C=max(map(len,nb),default=0)
        assert len(S)-Nst<=2*b+1e-9 and len(S)-C<=5*b+1e-9
        tests+=1; stats.append((len(S)-C)/(5*b))
print("groupes testes",tests,"max de (|S|-C)/(5b)",round(max(stats),3),"mediane",round(sorted(stats)[len(stats)//2],3))
print("CONTROLE_THEOREME5_OK")
