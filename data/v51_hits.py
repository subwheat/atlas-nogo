# V51 : recensement exact des hits rad(abc) < c, pgcd 1, a < b, c dans [C0, C1].
# Méthode : min(rad a, rad b) < sqrt(c / rad c) ; on énumère m (= a ou b) de petit radical, on teste le partenaire.
import numpy as np, sys, math, time
C0 = int(sys.argv[1]); C1 = int(sys.argv[2]); out = sys.argv[3]
X = C1
rad = np.ones(X+1, dtype=np.int64)
isp = np.ones(X+1, dtype=bool); isp[:2] = False
for p in range(2, X+1):
    if isp[p]:
        if p*p <= X: isp[p*p::p] = False
        rad[p::p] *= p
order = np.argsort(rad[1:], kind='stable') + 1          # entiers triés par radical
rsorted = rad[order]
t0 = time.time(); H = []
for c in range(max(3, C0), C1+1):
    rc = int(rad[c]); t = c // rc
    if t < 2: continue
    # rad(a) rad(b) < c/rc  <=>  rad(a) rad(b) * rc < c
    s = math.isqrt((c - 1)//rc) + 1          # tout min(rad a, rad b) vérifie rad <= isqrt((c-1)/rc)
    k = np.searchsorted(rsorted, s, side='left')
    m = order[:k]; m = m[m < c]
    if len(m) == 0: continue
    p = c - m
    ok = (rad[m] * rad[p] * rc < c)
    m = m[ok]; p = p[ok]
    a = np.minimum(m, p); b = np.maximum(m, p)
    keep = (a < b)
    for x, y in set(zip(a[keep].tolist(), b[keep].tolist())):
        if math.gcd(x, y) == 1: H.append((x, y, c))
H.sort(key=lambda z: (z[2], z[0]))
with open(out, 'w') as f:
    f.write(f"# a b c rad(abc)  (hits rad(abc) < c, {C0} <= c <= {C1}, pgcd 1, a < b ; {len(H)} triplets)\n")
    for x, y, c in H: f.write(f"{x} {y} {c} {int(rad[x]*rad[y]*rad[c])}\n")
print(len(H), 'temps', round(time.time()-t0, 1))
