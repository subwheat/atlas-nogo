# Exploratoire (hors paris) : motif alterne des ecarts par case ?
import sys, numpy as np
from scipy.stats import chi2
a = np.load(sys.argv[1]); idx, p, r, ist, Pi = a.T
ps, cnt = np.unique(p, return_counts=True)
for B in (10, 40, 200):
    obs = np.bincount((ist * B) // p, minlength=B).astype(float); att = np.zeros(B)
    for q, m in zip(ps.tolist(), cnt.tolist()): att += np.bincount((np.arange(q) * B) // q, minlength=B) * (m / q)
    dv = (obs - att) / np.sqrt(att); X = float((dv**2).sum())
    print(f"{B} cases : chi2 = {X:.1f}, p = {chi2.sf(X, B - 1):.3f}, autocorrelation des ecarts au pas 1 = {np.corrcoef(dv[:-1], dv[1:])[0, 1]:+.3f} (bruit ~ {1/np.sqrt(B):.3f})")
# phase selon la parite de l'ordre N (Pi = N ou 2N) et selon i* pair / impair
print("i* pair :", int((ist % 2 == 0).sum()), " impair :", int((ist % 2 == 1).sum()), " attendu pair :", float(((p + 1) / (2 * p)).sum()))
