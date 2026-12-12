# PREREG FA22 — Piste 1 : W en moyenne sur les lignes (D < 0)
Scellé le 2026-12-12 à 16:21 (Paris), avant tout calcul. Demande de Julien : « yes les deux » (12 déc. 15:52).

## Question
FA17 : sur une ligne de Lucas imaginaire, la moyenne de l'excès est finie ⇔ W(P,Q) = Σ_{p LW} (r_p − 1) log p / τ'_p < ∞.
Peut-on borner W en moyenne sur les lignes (P,Q) de hauteur ≤ X, premier par premier, et où exactement cela casse-t-il ?

## Conventions
Lignes : P ≥ 1, Q ≥ 1, D = P² − 4Q < 0, pgcd(P,Q) = 1 (P et −P donnent le même W). Premiers p ∤ 2QD.
τ_p = rang d'apparition, τ'_p = τ_p / pgcd(τ_p, 2), r_p = v_p(U_τ). LW : r_p ≥ 2.

## Partie A — local (exhaustif, mod p²), 3 ≤ p ≤ 61
Pour chaque p, sur les (P,Q) ∈ (Z/p²)² avec p ∤ QD :
- ℓ_p = proportion LW ; e_p = moyenne de 1_LW · log p / τ'_p.
- Structure : dans chaque classe (P₀,Q₀) mod p, nombre de relèvements LW parmi p² (attendu : 0, p, ou p² si le gradient de U_τ s'annule mod p).
Prédictions (Claude, avant calcul) : p·ℓ_p ≈ 1 (entre 0,8 et 1,2 pour p ≥ 11) ; classes dégénérées (p² relèvements) : aucune ou très rares ;
e_p ≈ ℓ_p · E[log p / τ'_p], donc Σ e_p converge (terme ≈ d(p²−1) log p / p²).

## Partie B — boîte de lignes
Toutes les lignes avec Q ≤ 200 (conventions ci-dessus). Pour chaque ligne et chaque p ≤ Y, Y = 10⁶ : τ_p exact, r_p via U_τ mod p³.
M(Y) = moyenne sur la boîte de W_{≤Y}, pour Y = 10³, 10⁴, 10⁵, 10⁶.
Prédiction locale : ΔM_pred = Σ_{10⁴ < p ≤ 10⁶} e_p^heur, avec e_p^heur = (1/p) · moyenne sur la boîte de log p / τ'_p (calculée sur les mêmes lignes).

## Critère de mort (scellé)
La piste « moyenne bornée, premier par premier » MEURT numériquement si l'incrément observé M(10⁶) − M(10⁴) dépasse
2 · ΔM_pred + 3 erreurs-types (erreur-type sur les lignes). Elle SURVIT sinon. Indécise si ΔM_pred n'est pas calculable.
Partie A : MEURT si p·ℓ_p sort de [0,5 ; 2] pour un p ≥ 11.

## Partie C — mathématique (sans test)
Écrire, avec étiquettes PROUVÉ / CITÉ / SPÉCULATION :
(1) la structure linéaire des relèvements mod p² ; (2) la borne de comptage dans la boîte pour p ≤ X^{1/2} ; (3) l'endroit exact où elle casse (p > X^{1/2}) ;
(4) ce qui survit : densité des lignes avec W_{≤√X} > T, au plus C/T (si (2) tient) ; (5) pourquoi la queue p > √X reste le mur.
Pari de Claude : A et B SURVIVENT ; la partie C donne un énoncé tronqué démontrable, et rien de plus sans hypothèse.
