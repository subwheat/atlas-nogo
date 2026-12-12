# PREREG V56 : le budget de congruence d'une chambre — part qu'un hit en consomme, contre les témoins, à aire égale

Écrit par Claude le 12 déc. 2026 à 07:23 (Paris), avant tout calcul de part ou de résidu. Demande de Julien (07:21, relayée) : « Le budget de
congruence d'une chambre, c'est-à-dire la part qu'un hit en consomme comparée à celle des témoins, à aire égale [...] lance ça ». Calcul par
Claude seul, sans PARI : on relit les sorties de V49 (code/v49/res/N*.json, empreintes dans code/v49/SHA256SUMS_V49.txt), sans rien recalculer.

## Déjà vu avant ce plan (déclaré)
- V49 : T1 (rang intra-chambre des hits sur 33 niveaux neufs) TUÉE de justesse, p 0,054 ; T2 (à aire égale) TUÉE, p 0,10. Exploratoire : en ln, excès
  résiduel +0,26 (p 0,002) porté par les 16 niveaux du texte et deux formes extrêmes (2534e, 2414f) ; +0,12 (p 0,10) sur les 33 neufs seuls.
- Toutes les valeurs r_new, signes, aires de V49 ont donc déjà été lues sous d'autres formes. Ce test est une nouvelle statistique sur des données vues.

## Définitions
- Formes : les formes nouvelles rationnelles de V49 (49 niveaux sans facteur carré ≤ 2534). Hit = forme avec au moins un triplet (champ « hits »).
- y(f) = ln de la partie impaire de r_new(f). (C3b de V49 : partie impaire de r_ch = partie impaire de r_new ; les chambres sont étanches hors de 2.)
- Chambre = (N, signes d'Atkin–Lehner) ; on ne compte que ses formes rationnelles.
- Budget de la chambre : Y = somme des y(g) sur ses formes rationnelles. Part : s(f) = y(f) / Y. Chambre utilisable : au moins un hit, au moins un
  témoin, Y > 0. Excès de part : u(f) = s(f) − 1/n (n = nombre de formes rationnelles de la chambre).
- Aire : x(f) = ln aire(f) (aire de la courbe Γ0(N)-optimale, champ « aire »), centrée par chambre : x̃ = x − moyenne de x dans la chambre.

## Test principal (un seul, avec verdict)
- Pente β : moindres carrés de u sur x̃ (sans constante), témoins des chambres utilisables seuls.
- Résidu e(f) = u(f) − β·x̃(f). Statistique : E = moyenne de e sur les hits des chambres utilisables.
- Nul : dans chaque chambre utilisable, les étiquettes hit / témoin permutées (nombre de hits fixé), β réajusté à chaque tirage ; 20 000 tirages,
  graine 20261212. p = P(E_nul ≥ E_obs) (unilatéral : « le hit consomme plus que sa part »).
- Verdict : SURVIT si p ≤ 0,01 ; TUÉE si p > 0,05 ; INDÉCISE sinon. Moins de 4 chambres utilisables : INDÉCISE (trop peu).

## Contrôles
- C0 : on relit 448 formes rationnelles sur 49 niveaux (chiffres de V49). C1 : dans chaque chambre utilisable, Σ s = 1 à 1e-12.

## Secondaires (sans verdict)
- S1 : même test sans correction d'aire (β = 0). S2 : sur les 33 niveaux neufs seuls (hors des 16 du texte). S3 : sans les deux formes extrêmes
  2534e et 2414f (retirées par leur étiquette Cremona). S4 : part sur r_new complet (avec la partie paire).

## Paris de Claude (avant calcul)
- P1 : C0, C1 tiennent. P2 : TUÉE (à aire égale, la part du hit est celle des témoins). P3 : S1 (sans l'aire) donne un p plus petit que le principal.

## Portée
- Petits niveaux (≤ 2534), formes rationnelles seulement (les orbites de degré > 1 de la chambre n'entrent pas dans le budget) : limite déclarée.
- Énoncé bordé : 7 (Szpiro), lien indirect (degré modulaire et congruences), au sens de l'atlas.
