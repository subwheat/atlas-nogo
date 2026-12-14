"""Contrôle autonome de la note v3 sous Python 3.9 ou supérieur.

On énumère les carrés et on calcule #E(F_p), puis on divise cet ordre.
Le programme n'importe pas verifier_102.py et n'a aucun fichier d'entrée.
Les comparaisons de hauteur sont entières. Pas de calcul de c(nP).
"""
from math import gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Réactiver les assertions Python.")

B = 104977
C = 32113
M_attendu = int(
    "7433367694552716071364655373912688245582896"
    "1184824398970376541391923687229415608188440"
    "59447273764893132376809920800136982621000"
)

def premier(p):
    return p > 1 and not any(p % d == 0 for d in range(2, isqrt(p)+1))

def facteurs(n):
    for d in range(2, isqrt(n)+1):
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
    if n > 1:
        yield n

def carres(p):
    return {i*i % p for i in range(1, (p+1)//2)}

def liste(seuil):
    ret = []
    p = seuil
    while len(ret) < 64:
        p += 1
        if not premier(p) or (19*2701*587*1477*B*C) % p == 0:
            continue
        r = carres(p)
        if (-2*C) % p not in r and (-2*B) % p not in r:
            ret.append(p)
    return ret

def local(p):
    # Coordonnée translatée x = U - 8B/3, équation y² = x³ + a x + b.
    assert premier(p) and p >= 5 and B % p and 19 % p
    decalage = 8*B*pow(3,-1,p) % p
    a = -40*B**2*pow(3,-1,p) % p
    b = -448*B**3*pow(27,-1,p) % p
    P = ((72*B*pow(361,-1,p)-decalage) % p, 24*B**2*pow(19,-3,p) % p)
    f = lambda x: (x**3+a*x+b) % p
    assert P[1]**2 % p == f(P[0])
    r = carres(p)
    def signe(x):
        return 0 if x % p == 0 else (1 if x % p in r else -1)
    taille = p+1+sum(signe(f(i)) for i in range(p))
    def ajouter(H,K):
        if H is None: return K
        if K is None: return H
        x,y = H
        z,w = K
        if x == z:
            if (y+w) % p == 0: return None
            m = (3*x*x+a)*pow(2*y,-1,p) % p
        else:
            m = (y-w)*pow(x-z,-1,p) % p
        u = (m*m-x-z) % p
        v = (m*(x-u)-y) % p
        assert f(u) == v*v % p
        return u,v
    def multiple(k):
        H = None
        for bit in bin(k)[2:]:
            H = ajouter(H,H)
            if bit == '1':
                H = ajouter(H,P)
        return None if H is None else ((H[0]+decalage) % p, H[1])
    d = taille
    assert multiple(d) is None
    for q in facteurs(taille):
        while d % q == 0 and multiple(d//q) is None:
            d //= q
    assert multiple(d) is None
    assert all(multiple(d//q) is not None for q in facteurs(d))
    def lecture(T):
        return signe((T[0]-4*B)*pow(4*B,-1,p))
    return d,multiple,lecture

def controle_hauteur(n):
    a,b = 72,361
    for j,k in enumerate((10,40,163,653,2612,10448),1):
        a,b = (a*a-8*b*b)**2, 4*a*b*(a*a-8*a*b+8*b*b)
        g = gcd(a,b)
        assert g == (64 if j==1 else 1)
        a,b = a//g,b//g
        H = max(abs(a),abs(b))
        assert 10**k <= H < 10**(k+1)
        print("Duplication",j,"partie entière de log10(H)",k)
    assert 10447*n*n > 8192*(7046*10**250+1)
    assert 10450*n*n < 8192*(7049*10**250-2)
    print("Chiffres de c(nP) strictement entre 7,046 et 7,049 fois 10^253")

def main():
    assert 2*3**2-19**2 == -7**3
    assert 2*7**6-19**4 == B
    assert B == 113*929 and premier(113) and premier(929)
    L1,L2 = liste(1200),liste(2000)
    L = sorted(set(L1+L2))
    assert len(L)==102 and L[:64]==L1 and L[38:]==L2
    assert [L[0],L[38],L[63],L[-1]] == [1231,2063,2797,4127]
    T = {p:local(p) for p in L}
    M = lcm(6, *(T[p][0] for p in L))
    assert M == M_attendu and len(str(M)) == 127
    n = M+1
    print("rang premier ordre_de_P")
    for j,p in enumerate(L,1):
        d,mul,lecture = T[p]
        assert mul(1) == mul(n) and lecture(mul(n)) in (-1,1)
        print(j,p,d)
    print("M =",M)
    print("n =",n)
    d,mul,_ = local(5)
    assert d==3 and mul(n)==mul(1)==(4,4)
    d,mul,lecture = local(157)
    assert d==158 and n%d==115 and 157 not in L
    assert mul(1)==(128,34) and mul(n)==(23,150)
    assert (lecture(mul(1)),lecture(mul(n))) == (-1,1)
    print("p = 157, ordre",d,"indice",n%d,"points",mul(1),mul(n),"signes -1 +1")
    controle_hauteur(n)
    print("Toutes les vérifications finies du témoin ont réussi.")

if __name__ == "__main__":
    main()

