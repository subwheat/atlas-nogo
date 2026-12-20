#!/usr/bin/env python3
"""Plan PREREG_SIGNAL_MEET : essais (depart, p), H/8 < p <= H, rang >= 5.
Ecrit evenements_H.csv (un vrai par ligne), cases_H.npy (attendu par case),
departs_H.csv (lambda par depart), premiers_H.csv (essais et vrais par premier)."""
import sys, csv
from math import gcd, isqrt, log
import numpy as np
from multiprocessing import Pool
from FA59_energie import power_trace, gen_trace, deps, primes, lucasU

def quart(x):
    return np.minimum((4*x).astype(np.int64),3)

def classes_depart(V,H):
    c=np.array([t[2] for t in V],dtype=np.int64); d=np.array([t[3] for t in V],dtype=np.int64)
    D1=quart(c/H); D2=quart(2.0*d*d/(c*c)); D3a=(c%3)*3+(d%3); D3b=(c%7)*7+(d%7)
    return c,d,D1,D2,D3a,D3b
# case sonde : sigma (2) x rang (4) x parite (2) -> 16 ; l'octave se deduit de p
def init(H_):
    global H,V,c,d
    H=H_; V=deps(H); c=np.array([t[2] for t in V],dtype=np.int64); d=np.array([t[3] for t in V],dtype=np.int64)

def powmod(b,e,p):
    r=np.ones_like(b)
    b=b%p
    while e:
        if e&1: r=r*b%p
        b=b*b%p; e>>=1
    return r

def un_premier(p):
    P=p*p; M=len(c)
    mask=(c%p!=0)&((c*c-d*d)%p!=0)
    z=(2*d%p)*powmod(c,p-2,p)%p
    sonde=np.full(M,-1,dtype=np.int64)   # case sonde par depart, -1 = pas d'essai
    ev=[]; couv=0
    lp=log(p)
    for si,sigma in enumerate((1,-1)):
        N=p-sigma
        zg=gen_trace(p,N); w=power_trace(zg,p,P)
        T2=[2,w]
        for j in range(2,N//2+1): T2.append((w*T2[-1]-T2[-2])%P)
        assert T2[-1]==P-2
        T2=np.array(T2,dtype=np.int64); y=T2%p
        idx=np.full(p,-1,dtype=np.int64); idx[y[1:N//2]]=np.arange(1,N//2)
        jj=idx[z]; sel=mask&(jj>=0); couv+=int(sel.sum())
        js=np.where(sel,jj,1)
        n=N//np.gcd(N,2*js)
        valid=sel&(n>=5)
        th=np.log(n)/lp
        rb=np.where(th<0.5,0,np.where(th<0.75,1,np.where(th<0.95,2,3)))
        cell=si*8+rb*2+(n%2)
        sonde=np.where(valid,cell,sonde)
        vrai=valid&((c*T2[js]-2*d)%P==0)
        for i in np.nonzero(vrai)[0]:
            i=int(i); ni=int(n[i])
            assert lucasU(V[i][2],V[i][3],ni,p**3)%P==0
            ev.append((H,p,sigma,ni,i,V[i][2],V[i][3],V[i][0],V[i][1],int(jj[i]),int(cell[i])))
    assert couv==int(mask.sum())
    return p,sonde.astype(np.int8),ev

if __name__=='__main__':
    H=int(sys.argv[1]); init(H)
    c_,d_,D1,D2,D3a,D3b=classes_depart(V,H)
    M=len(V)
    ps=primes(H//8,H)
    E=np.zeros((M,16,3))            # attendu par depart x case sonde x octave
    lam=np.zeros(M); lam2=np.zeros(M)
    evs=[]; prem=[]
    with Pool(4,initializer=init,initargs=(H,)) as pool:
        for p,sonde,ev in pool.imap(un_premier,ps,chunksize=8):
            o=0 if p<=H//4 else (1 if p<=H//2 else 2)
            ok=sonde>=0; ii=np.nonzero(ok)[0]
            np.add.at(E[:,:,o],(ii,sonde[ii].astype(np.int64)),1.0/p)
            lam[ii]+=1.0/p; lam2[ii]+=1.0/(p*p)
            evs+=[e+(o,) for e in ev]; prem.append((p,int(ok.sum()),len(ev)))
    np.save(f'cases_{H}.npy',E)
    with open(f'evenements_{H}.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow("H p sigma n i c d q m j sonde octave".split()); w.writerows(evs)
    with open(f'departs_{H}.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow("i c d q m D1 D2 D3a D3b lam lam2".split())
        for i in range(M): w.writerow([i,V[i][2],V[i][3],V[i][0],V[i][1],int(D1[i]),int(D2[i]),int(D3a[i]),int(D3b[i]),repr(lam[i]),repr(lam2[i])])
    with open(f'premiers_{H}.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow("p essais vrais".split()); w.writerows(prem)
    print("FIN",H,M,len(ps),len(evs),round(lam.sum(),2),flush=True)
