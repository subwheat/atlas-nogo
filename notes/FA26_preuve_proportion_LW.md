# Proportion exacte des Lucas–Wieferich modulo p^k (v2, 12 déc. 2026, après relecture à l'aveugle de Grok)
Rédaction de Claude ; relue à l'aveugle par Grok (« la preuve tient avec de légères retouches ») ; quatre retouches intégrées ; récurrence mod p^k de Grok vérifiée par Claude (preuve et exhaustif).

Cadre. P, Q entiers ; U_0 = 0, U_1 = 1, U_{n+1} = P U_n − Q U_{n−1} ; D = P² − 4Q ; U_n = F_n(P,Q) avec F_n ∈ Z[P,Q].
p premier impair, (P,Q) admissible si p ∤ QD (condition qui ne dépend que de (P,Q) mod p). LW : p² | U_τ.

Théorème. Pour toute classe admissible (P₀,Q₀) mod p et tout k ≥ 2, exactement p^{k−1} des p^{2(k−1)} relèvements de (P₀,Q₀) mod p^k
vérifient p^k | U_τ. Donc, sur les (P,Q) admissibles mod p^k, la proportion vaut exactement p^{−(k−1)} ; pour k = 2 : 1/p (LW).
Corollaire. Pour (P,Q) uniforme parmi les admissibles (p-adiquement), E[r_p − 1] = Σ_{k≥2} p^{−(k−1)} = 1/(p − 1).

Étape 0 (existence de τ ; p ∤ τ). Soient α, β les racines de x² − P₀x + Q₀ dans F_{p²} : non nulles (p ∤ Q), distinctes (p ∤ D).
On pose G_n(a,b) = Σ_{i=0}^{n−1} a^i b^{n−1−i}, donc (a − b)G_n = a^n − b^n. Par récurrence sur n, G_{n+1} = (a+b)G_n − ab·G_{n−1},
d'où G_n(a,b) = F_n(a+b, ab) identiquement dans Z[a,b]. On évalue par le morphisme Z[a,b] → F_{p²}, (a,b) ↦ (α,β), qui envoie
(a+b, ab) sur (P₀,Q₀) mod p : U_n ≡ (α^n − β^n)/(α − β). Donc p | U_n ⇔ (α/β)^n = 1. Ainsi τ existe, c'est l'ordre de α/β
dans F_{p²}^*, et {n : p | U_n} = τZ. Avec ε = (D/p) : si ε = 1, α, β ∈ F_p^* ; si ε = −1, β = α^p et α^{p+1} = Q₀ = β^{p+1}.
Dans les deux cas τ | p − ε, donc p ∤ τ.

Étape 1 (Taylor, récurrence en j). Soit (P_j,Q_j) mod p^j, relevant (P₀,Q₀), avec p^j | F_τ(P_j,Q_j), j ≥ 1. Pour s, t entiers,
F_τ(P_j + p^j s, Q_j + p^j t) ≡ F_τ(P_j,Q_j) + p^j (s F_P + t F_Q)(P_j,Q_j) (mod p^{j+1}), car 2j ≥ j + 1.
Après division par p^j : F_τ(P_j,Q_j)/p^j + s F_P(P₀,Q₀) + t F_Q(P₀,Q₀) ≡ 0 (mod p). C'est une équation affine en (s,t) ∈ (Z/p)².

Étape 2 (le gradient ne s'annule pas). En dérivant G = F_τ(a+b, ab) en a : G_a = F_P + b·F_Q. En dérivant (a − b)G = a^τ − b^τ en a :
G + (a − b)G_a = τ a^{τ−1}. En (α,β) : G(α,β) = 0, donc (α − β)G_a(α,β) = τ α^{τ−1} ≠ 0 (p ∤ τ, α ≠ 0, α ≠ β).
Donc F_P(P₀,Q₀) + β F_Q(P₀,Q₀) ≠ 0 dans F_{p²}, et (F_P, F_Q)(P₀,Q₀) ≢ (0,0) mod p.

Conclusion. Chaque solution mod p^j a exactement p relèvements solutions mod p^{j+1} (sur p²). La classe mod p est elle-même solution
(j = 1). Par récurrence : p^{k−1} solutions mod p^k sur p^{2(k−1)} relèvements. Les fibres des (p − 1)² classes admissibles mod p
partitionnent les admissibles mod p^k, d'où la proportion. □

Remarques (hors théorème ; dues à la relecture de Grok, vérifiées par Claude à l'exhaustif, fichier chk3.out).
- p | D (p impair, p ∤ Q) : α = β, U_n ≡ n α^{n−1}, τ = p. Pour p ≥ 5, 2^{p−1}U_p = Σ_k C(p,2k+1) P^{p−1−2k} D^k ≡ p·P^{p−1} ≢ 0 mod p² (les termes k ≥ 1 sont divisibles par p², car p | D et p | C(p,2k+1)) : 0 relèvement LW
  (exhaustif : p = 5, 7, 11, k = 2, 3 : 0). Pour p = 3 : 4U_3 = 3P² + D, et 9 | U_3 ⇔ D ≡ 6 (mod 9) : proportion 1/3 par accident
  (exhaustif : 1/3 mod 9, 1/9 mod 27). La preuve casse à l'étape 0 (p | τ) et à l'étape 2 (α = β).
- p = 2 (Q impair) : τ = 2 si P pair (4 | P), τ = 3 si P impair (4 | P² − Q ⇔ Q ≡ 1 mod 4) : proportion 1/2 (exhaustif : 1/2 mod 4, 1/4 mod 8).
- Exhaustif du cas principal : proportion p^{−(k−1)} exacte pour p = 3, 5, 7 (k = 2, 3) et p = 11 (k = 2), plus p ≤ 61 (k = 2).
- Littérature (lu le 12 déc. 2026) : CONNU. Riasat, arXiv 2611.20650, Th. 1.3 et Cor. 5.1 (Q fixé, P dans un disque p-adique : unique racine de Hensel, v_p(U_τ(x,Q)) = v_p(x − û), fréquence 1/p dite explicitement). Notre énoncé à deux variables en est un corollaire immédiat ; même preuve par la dérivée. Voir aussi McIntosh–Roettger, Math. Comp. 76 (2007), Th. 1(v).
