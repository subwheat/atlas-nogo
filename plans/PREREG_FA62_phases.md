# Phases du premier terme : paris écrits avant le calcul (20 déc. 2026, Claude)

Demande de Julien (11 h 37) : « creuse les phases du premier terme ».

## Définition
Départ (c, d), point S₀ de E_n : y² = x³ − n²x (n = 7D). Premier p de bonne réduction, p ∤ 2ncduw.
N = ordre de S₀ modulo p ; Π = N si N est pair, 2N sinon. Les futurs 1 + Π·i (i modulo p) ont le même état
modulo p que le départ, donc le même rang r. La phase i* est l'unique i modulo p pour lequel le futur (1 + Π·i)·S₀
est un vrai accord (p² | U_r). On la note dans ]−p/2, p/2]. Vrai accord du départ présent ⇔ i* = 0.
Calcul : a(i) = U_r(z_i)/p modulo p est affine en i ; i* = −a(0)/(a(1) − a(0)).

## Données
H = 2^15, les 3 259 départs de la tranche, tous les premiers H/8 < p ≤ H, rang r ≥ 5 (les essais du plan scellé
du 19 déc.), cas dégénérés écartés et comptés (p | c, pente nulle).

## Paris (ma prédiction : rien d'anormal, les quatre tiennent)
- P1. Les phases i*/p sont uniformes : χ² à 20 cases, p-valeur > 0,01.
- P2. Le nombre de phases nulles est égal au nombre de vrais accords du même ensemble d'essais (identité), et
  vaut Σ 1/p à 3 écarts-types près.
- P3. Petites phases : le nombre d'essais avec |i*| ≤ 10 vaut Σ 21/p à 3 écarts-types près (« le bon futur
  n'arrive pas plus tôt que le hasard »).
- P4. Pour un même départ, les phases en deux premiers consécutifs ne sont pas corrélées :
  |corrélation de i*/p| < 3/√(nombre de paires).
Un pari perdu est rapporté tel quel. Aucune autre statistique n'est regardée sans être dite exploratoire.

## Contrôle à part (énoncé démontré, pas un pari)
Corps Q(√−22), courbe E_154, points S = S(13, 9) et S′ = S(19, 3). Pour p < 300 : quand m·S ≡ ± m′·S′ modulo p,
les positions m* et m′* des vrais accords dans les deux classes vérifient m*·e(S) ≡ ± m′*·e(S′) modulo p,
où e est le quotient de Fermat elliptique, e(S) = t(L·S)/(pL), L = nombre de points de la courbe modulo p.
