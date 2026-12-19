import csv,sys
from math import log
from collections import Counter
print("H groupes sommets K_total grp_K>=1 grp_K>=2 grp_K>=3 Kmax max(K/n) denses(K>n/L^2) C_tout>0 | attendu_K att_K>=2 | W2_mesure W2_modele")
for H in map(int,sys.argv[1:]):
    R=list(csv.DictReader(open(f'chiffres_{H}.csv')))
    L=log(H); NH={4096:408,32768:3259,65536:6509,131072:12997,262144:26016}.get(H)
    g=len(R); m=sum(int(r['m']) for r in R); K=[int(r['K']) for r in R]
    h=Counter(K)
    dens=sum(1 for r in R if int(r['K'])>int(r['n'])/L**2)
    mx=max(int(r['K'])/int(r['n']) for r in R)
    C=sum(1 for r in R if int(r['C_tout'])>0)
    bad=[r for r in R if int(r['K'])>=3 and int(r['C_tout'])!=2*int(r['K'])]
    # temoin : chiffres non nuls. Nombre moyen, par chiffre non nul, de multiplicite >=1, >=2, >=3
    e1=sum(int(r['m'])/int(r['p']) for r in R)
    occ2=sum((int(r['a2'])+int(r['a3'])+int(r['a4plus']))/(int(r['p'])-1) for r in R)
    occ3=sum((int(r['a3'])+int(r['a4plus']))/(int(r['p'])-1) for r in R)
    occ1=sum((int(r['a1'])+int(r['a2'])+int(r['a3'])+int(r['a4plus']))/(int(r['p'])-1) for r in R)
    w=lambda r:log(int(r['p']))/((int(r['n'])//(2 if int(r['n'])%2==0 else 1))*NH)
    W2=sum(w(r)*int(r['K']) for r in R); Wm=sum(w(r)*int(r['m'])/int(r['p']) for r in R)
    print(H,g,m,sum(K),g-h[0],sum(v for k,v in h.items() if k>=2),sum(v for k,v in h.items() if k>=3),max(K),round(mx,5),dens,C,"|",round(e1,1),"| temoin non nul >=1,>=2,>=3:",round(occ1,1),round(occ2,2),round(occ3,3),"|","%.3e %.3e"%(W2,Wm), "ecarts lemme:",len(bad), dict(sorted(h.items())))
