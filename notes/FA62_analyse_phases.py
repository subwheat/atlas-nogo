# Depouillement des paris P1 a P4 de PARIS_PHASES.md.
import sys, numpy as np
from scipy.stats import chi2
a = np.load(sys.argv[1]); idx, p, r, ist, Pi = a.T
T = len(a); print(f"essais : {T}")
# P2
z = int((ist == 0).sum()); E = float((1/p).sum()); sd = float(np.sqrt(((1/p)*(1 - 1/p)).sum()))
print(f"P2. phases nulles (= vrais accords) : {z} ; attendu {E:.1f} ; ecart {(z - E)/sd:+.2f} sigma -> {'TENU' if abs(z - E) < 3*sd else 'PERDU'}")
# P1 : 20 cases de i*/p, attendu exact par premier
B = 20; obs = np.bincount((ist * B) // p, minlength=B).astype(float)
att = np.zeros(B)
ps, cnt = np.unique(p, return_counts=True)
for q, m in zip(ps.tolist(), cnt.tolist()):
    att += np.bincount((np.arange(q) * B) // q, minlength=B) * (m / q)
X = float(((obs - att)**2 / att).sum()); pv = float(chi2.sf(X, B - 1))
print(f"P1. uniformite de i*/p, 20 cases : chi2 = {X:.2f}, p-valeur = {pv:.3f} -> {'TENU' if pv > 0.01 else 'PERDU'}")
print("    ecarts relatifs par case (en milliemes) :", " ".join(f"{1000*(o - e)/e:+.2f}" for o, e in zip(obs, att)))
# P3 : petites phases
c = np.where(ist > p // 2, ist - p, ist)
pet = int((np.abs(c) <= 10).sum()); E3 = float((21/p).sum()); sd3 = float(np.sqrt(((21/p)*(1 - 21/p)).sum()))
print(f"P3. |i*| <= 10 : {pet} ; attendu {E3:.1f} ; ecart {(pet - E3)/sd3:+.2f} sigma -> {'TENU' if abs(pet - E3) < 3*sd3 else 'PERDU'}")
print("    detail i* = -10..10 :", " ".join(str(int((c == k).sum())) for k in range(-10, 11)), f"(attendu {E:.1f} chacun)")
# P4 : meme depart, premiers consecutifs
o = np.lexsort((p, idx)); i2, p2, u = idx[o], p[o], (ist[o] / p[o])
m = i2[1:] == i2[:-1]
x, y = u[:-1][m], u[1:][m]
rho = float(np.corrcoef(x, y)[0, 1]); seuil = 3/np.sqrt(len(x))
print(f"P4. correlation entre premiers consecutifs : {rho:+.5f} sur {len(x)} paires ; seuil {seuil:.5f} -> {'TENU' if abs(rho) < seuil else 'PERDU'}")
