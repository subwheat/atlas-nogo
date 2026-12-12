# PREREG_T27bis, ajout — deux contrôles hors du plan initial (écrits après avoir vu W3 pour n = 3 à 8)

Rédigé par Claude, 2026-12-10. Vu avant d'écrire : W3 est EXACT pour n = 3 à 8 dès la borne 6 (ensembles égaux, effectifs 2, 15, 60, 338, 1 666, 8 991). Pas encore vu : tout ce qui suit (le résultat du lancement de chronométrage à n = 9 a été coupé à l'affichage avant ses derniers champs).

## W3 étendu (hors plan initial)
- Même force brute pour n = 9, 10, 11, 12 avec la seule borne abordable à n = 12 : B = 6 (13^10 feuilles, réparties sur 4 cœurs par la première entrée).
- Mêmes verdicts que W3 : ÉCHEC si une réduction sort de ma sorte (i) ; EXACT si égalité ; NON CONCLUANT si inclusion stricte (à partir de n = 9, un éventail centré à l'intérieur demande une entrée n − 2 > 6 : il peut manquer des relèvements).
- Effectifs attendus de ma sorte (i), tour 27 : 47 420 ; 257 046 ; 1 393 700 ; 7 639 558.
- Pari (45 %) : égalité aux quatre périodes.

## W5 (hors plan initial) : la définition exécutée à la lettre
- Pour chaque chemin fermé enraciné de F_N (N = 4, 5, 6 ; n = 3 à 12), trois verdicts :
  - D : mon test du tour 27 (programmation dynamique sur les intervalles, n départs) ;
  - L : la définition du texte, à la lettre et à extrémités fixées : le chemin ⟨v_0, …, v_n = v_0⟩, exploration de toutes les suites de (E1) et (E2) sur des triplets consécutifs, succès si on atteint ⟨v_0⟩ ;
  - C : la même exploration sur le chemin vu comme un cycle (les triplets peuvent chevaucher le point de départ).
- ÉCHEC si D ≠ L pour un seul chemin : le recensement du tour 27 serait à refaire avec L.
- Si L ≠ C pour un chemin : mon argument « le point de départ ne compte pas » est faux ; c'est L, la version du texte, qui fait foi.
- Pari (90 %) : aucun désaccord.
- À N = 6 et n = 11, 12, si le temps manque, L et C ne sont lancés que sur les chemins de déplacement nul (les autres ne peuvent pas se réduire à un point : (E1) et (E2) ne changent pas le déplacement) ; ce sera dit.
scellé à 07:23:31 (Paris)
