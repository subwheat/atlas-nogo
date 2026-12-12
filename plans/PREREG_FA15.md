# PREREG FA15 — les premiers gênants (Lucas–Wieferich) ont-ils des rangs anormalement petits ?

Scellé le 2026-12-12 à 11:24 (Paris), avant le calcul. Demande de Julien (11:19, « oui », chantier 1 de son message de 11:17). Déjà vus avant ce plan : 96 479 sur (1, 2), 65 519 sur (2, 3), 13 799 (rang 184) sur (6, 11).

## Question
Un premier p est « gênant » (Lucas–Wieferich) sur une ligne si p² divise U_z, z = z(p) son rang. Son poids dans l'excès moyen vaut à peu près log p / z, donc tout tient à l'indice k = (p − (D/p)) / z. Les premiers gênants ont-ils des indices k plus grands (rangs plus petits) que les premiers ordinaires de la même ligne ? Existe-t-il un verrou ou une répulsion ?

## Lignes
Les 25 lignes imaginaires de FA13 et les lignes réelles de FA14 (D non carré).

## Calcul
Premiers gênants p ≤ 10^8 par ligne (programme lwgen : U_(p − (D/p)) modulo p², p ∤ 2QD), avec z et k exacts (PARI).
Nul par ligne : loi empirique de k sur tous les premiers p ≤ 10^6 de la ligne (p ∤ 2QD).
Statistique : T = Σ log k sur tous les premiers gênants de toutes les lignes ; loi nulle par 100 000 tirages Monte-Carlo (pour chaque premier gênant, un k tiré dans la loi nulle de sa ligne).

## Critère
VIVANT (« verrou ou répulsion ») si la p-valeur bilatérale de T est < 0,01.
TUÉE (« les rangs des premiers gênants sont ceux de premiers ordinaires ») sinon.
Exploratoire : même test par sous-famille (imaginaires/réelles, Q), nombre de premiers gênants contre λ = Σ 1/p.
Pari de Claude : TUÉE.
