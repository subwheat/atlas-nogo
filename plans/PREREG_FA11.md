# PREREG FA11 — le pont Farey : les fractions continues de 2θ/π

Scellé le 2026-12-12 à 09:24 (Paris), avant le calcul. Demande de Julien (09:23).

## Objet
β = 2θ/π, θ = arctan √7. Sur la ligne dyadique, le terme d'angle A_n = −log|sin(π·n·β mod 1)| a ses records aux dénominateurs q_k des réduites de β (exploratoire de T8). La taille d'un pic est réglée par le quotient partiel suivant a_(k+1).

## Hypothèses
- Pont (contrôle) : en n = q_k, A_n = log q_k + log a_(k+1) − log π + r_k avec |r_k| ≤ 1,1 (encadrement classique de ‖q_k β‖ ; à vérifier, non relu).
- H_Bad : β est mal approchable (quotients bornés). Alors l'angle ne dépasse jamais log n + C : la partie « angle » de abc sur la ligne serait optimale, et c'est une question de Farey pure.
- H_typ : β se comporte comme un réel typique (loi de Gauss–Kuzmin, quotients non bornés).

## Calcul
2 000 quotients partiels de β (mpmath, 5 000 chiffres, contrôle par recalcul à 6 000 chiffres). Test du χ² à la loi de Gauss–Kuzmin (classes 1 à 10 et > 10). Contrôle du pont sur toutes les réduites avec q_k ≤ 10^30.

## Critères
- Pont : SURVIT si |r_k| ≤ 1,1 pour toutes les réduites testées, sinon TUÉ.
- H_Bad : « tuée en pratique » si max a_k ≥ 1 000 parmi les 2 000 (une preuve est impossible avec des données finies).
- H_typ : SURVIT si p(χ²) > 0,01, TUÉE sinon.
Pari de Claude : pont SURVIT, H_Bad tuée en pratique, H_typ SURVIT.
