import sys, numpy as np
from scipy.stats import chi2, norm
a = np.load(sys.argv[1]); idx, p, r, ist, Pi = a.T
ps, cnt = np.unique(p, return_counts=True)
print("chi2 global selon le nombre de cases (p-valeur haute, p-valeur basse) :")
for B in (4, 5, 8, 10, 12, 16, 20, 25, 32, 50, 64, 100):
    obs = np.bincount((ist * B) // p, minlength=B).astype(float); att = np.zeros(B)
    for q, m in zip(ps.tolist(), cnt.tolist()): att += np.bincount((np.arange(q) * B) // q, minlength=B) * (m / q)
    X = float(((obs - att)**2 / att).sum())
    print(f"  {B:4d} cases : chi2 = {X:7.2f}  haut {chi2.sf(X, B - 1):.4f}  bas {chi2.cdf(X, B - 1):.4f}")
# dispersion a premier fixe : somme des chi2 par premier (10 cases)
B = 10; o = np.argsort(p, kind='stable'); ps_, st = np.unique(p[o], return_index=True); st = list(st) + [len(p)]
tot = 0.0; dof = 0
io = ist[o]
for j, q in enumerate(ps_.tolist()):
    v = io[st[j]:st[j + 1]]; m = len(v)
    att = np.bincount((np.arange(q) * B) // q, minlength=B) * (m / q)
    obs = np.bincount((v * B) // q, minlength=B)
    tot += float(((obs - att)**2 / att).sum()); dof += B - 1
print(f"somme des chi2 par premier (10 cases) : {tot:.1f} pour {dof} degres ; ecart {(tot - dof)/np.sqrt(2*dof):+.2f} sigma")
# dispersion a depart fixe
o = np.argsort(idx, kind='stable'); ids, st = np.unique(idx[o], return_index=True); st = list(st) + [len(p)]
tot = 0.0; dof = 0; uo = (ist[o] * B) // p[o]
for j in range(len(ids)):
    obs = np.bincount(uo[st[j]:st[j + 1]], minlength=B); m = obs.sum()
    tot += float(((obs - m / B)**2 / (m / B)).sum()); dof += B - 1
print(f"somme des chi2 par depart (10 cases) : {tot:.1f} pour {dof} degres ; ecart {(tot - dof)/np.sqrt(2*dof):+.2f} sigma")
