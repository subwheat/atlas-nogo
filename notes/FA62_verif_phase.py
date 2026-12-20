# Verification directe : le futur (1 + Pi*i*).S0 est un vrai accord, et ses voisins i* +- 1 ne le sont pas.
import sys, csv, numpy as np
from math import isqrt
from FA62_phases import mult, add, lucasU, sqfree
import random
random.seed(22)
def mult_sur(k, S, n2, M, p):
    R = mult(k, S, n2, M, p); j = 0
    while R is None and j < 400:
        a = random.randrange(2, k - 2)
        A = mult(a, S, n2, M, p); B = mult(k - a, S, n2, M, p)
        if A is not None and B is not None: R = add(A, B, n2, M, p)
        j += 1
    return R
a = np.load(sys.argv[1]); deps = [(int(r['c']), int(r['d'])) for r in csv.DictReader(open(sys.argv[2]))]
rng = np.random.default_rng(22); sel = rng.choice(len(a), size=int(sys.argv[3]), replace=False)
ok = tot = saut = 0
for idx, p, r, ist, Pi in a[sel].tolist():
    c, d = deps[idx]; u = isqrt((c*c - 2*d*d)//7); D = sqfree(c*c - d*d); w = isqrt((c*c - d*d)//D); n = 7*D
    M = p*p; n2 = n*n % M
    S = (n*(c*c - d*d) * pow(d*d, -1, M) % M, n*n*u*c*w * pow(d**3, -1, M) % M)
    res = []
    for i in (ist - 1, ist, ist + 1):
        m = 1 + Pi * (i % p)
        P = S if m == 1 else mult_sur(m, S, n2, M, p)
        if P is None: res = None; break
        s = (P[0] * pow(n, -1, M) + 1) % M
        rho = c * pow(d, -1, M) % M; rho = (rho - (rho*rho - s) * pow(2*rho, -1, M)) % M
        res.append(lucasU(r, 2 * pow(rho, -1, M) % M, M) == 0)
    if res is None: saut += 1; continue
    tot += 1; ok += res == [False, True, False]
print(f"{ok} verifications reussies sur {tot} essais tires au hasard ({saut} essais non calculables par ce script : ordre N trop petit)")
print("CONTROLE_PHASE_OK" if ok == tot else "CONTROLE_PHASE_ECHEC")
