# PREREG_T28 — le compteur du trou compte-t-il des points ? Zoom d'ordre p sur le tore de résolution 6

Rédigé par Claude, 2026-12-10, avant le calcul du test. ÉCART DÉCLARÉ : Mac injoignable depuis 03:09, ni objections ni réplication de Grok.

## Origine
- Mots de Julien (02:01) : « le compteur est naturel c'est le trou ».
- Tours 25 à 27 : à la résolution 6 le pavage de Farey replié est un tore ; un chemin fermé y a un compteur, son déplacement dans le réseau triangulaire, qui tombe dans le sous-réseau L d'indice 12 (base (−4, 2), (−2, −2)).
- Tour 15 : « couture à zoom entier » ; les jumeaux de Frey du papier A sont des zooms purs.
- Cap : réconcilier l'arithmétique (Farey, abc) et la géométrie.

## Trois idées, la moins chère, le test tueur
- (a) Recenser les mondes de la résolution 7 (trois anses) : descriptif, quelques minutes.
- (b) RETENUE. Agir sur le compteur du tore de résolution 6 par un zoom d'ordre p (les p + 1 façons de grossir d'un facteur p en respectant la résolution 6) et comparer au nombre de solutions de y² = x³ + 1 modulo p. Un script Python, quelques secondes.
- (c) Faire agir la règle du pupate sur les mondes modulo 6 : pas de définition prête.
- Test tueur de (b) : si le zoom d'ordre 7 ne multiplie pas le compteur par −4, ou celui d'ordre 13 par 2, ou celui d'ordre 19 par 8, mon dictionnaire (compteur du trou = ce que la théorie des formes modulaires appelle un symbole modulaire) est faux ou mal programmé.

## Définitions (de Claude)
- Développement φ : chaque sommet a/b du pavage de Farey entier reçoit un point du réseau triangulaire. φ(1/0) = (0, 0) ; le long d'une arête de Farey u → w, on avance de la direction que le tour 25 attache au couple (u modulo 6, w modulo 6). Pour atteindre a/b je suis ses réduites (fractions continues) depuis 1/0.
- Γ(6) : matrices entières de déterminant 1 congrues à l'identité modulo 6. Compteur de γ : ℓ(γ) = φ(γ·(1/0)) − φ(1/0).
- Zoom d'ordre p (p premier, ni 2 ni 3) : les p + 1 matrices entières β de déterminant p congrues à (1, 0 ; 0, p) modulo 6, une par classe (1, j ; 0, p) avec j = 0 à p − 1, et (p, 0 ; 0, 1), à gauche près par Γ(6). Z_p(γ) = somme sur ces β de φ(β γ·(1/0)) − φ(β·(1/0)).
- En langage classique : Z_p est l'opérateur de Hecke T_p sur l'homologie de la courbe modulaire X(6).

## Valeurs attendues, calculées avant le test (t28_attendus.py, 07:41, rien de mémoire)
- PARI : l'espace des formes paraboliques de poids 2 et de niveau 36 est de dimension 1 (0 pour le caractère impair) ; ses coefficients sont ceux de la courbe y² = x³ + 1 (conducteur 36, j = 0) jusqu'à n = 60.
- Comptage par force brute des points de y² = x³ + 1 modulo p, a_p = p + 1 − nombre de points : a_5 = 0 ; a_7 = −4 ; a_11 = 0 ; a_13 = 2 ; a_17 = 0 ; a_19 = 8 ; a_23 = 0 ; a_29 = 0 ; a_31 = −4 ; a_37 = −10. PARI concorde.
- Dérivation de Claude (pas un énoncé lu) : Γ(6) est conjugué à Γ_0(36) ∩ Γ_1(6) ; le seul caractère pair modulo 6 est trivial ; donc les formes de poids 2 pour Γ(6) sont celles de niveau 36, et le zoom d'ordre p doit multiplier le compteur par a_p.

## Attendus
Z0 (contrôles internes, dérivés) : pour γ dans Γ(6), φ(γx) − φ(x) ne dépend pas du sommet x et tombe dans L ; ℓ(γ₁γ₂) = ℓ(γ₁) + ℓ(γ₂) ; le sommet −7/24 (bout du chemin de quiddité 2, 4, 2, 4 du tour 27 bis) a φ = (2, 2).
Z1 (dérivé de la théorie, test tueur) : Z_p(γ) = a_p · ℓ(γ) pour p = 5, 7, 11, 13, 17, 19, 23, 29, 31, 37 et pour 20 éléments γ de Γ(6) tirés au hasard (graine fixée), dont au moins deux de compteurs indépendants.
Z2 (descriptif) : Z_p(γ) tombe-t-il toujours dans L ?

## Paris
- Z1 exact partout (65 %). Risque : mes conventions (gauche ou droite, signe, classe modulo 6 des β).
- Si Z1 est vrai à une rotation du réseau ou à un signe près, je le dirai tel quel : ce ne sera pas « tenu ».

## Objections contre moi-même
- Si Z1 tient, ce n'est pas une découverte : c'est la théorie d'Eichler et Shimura, que je n'ai pas relue dans un texte ; le calcul vérifie seulement mon dictionnaire sur l'objet de Julien.
- y² = x³ + 1 n'est pas une courbe de Frey (conducteur 36, réduction additive en 3) : aucun lien direct avec abc.
- « Zoom » est mon mot pour l'opérateur de Hecke ; le rapprocher du « zoom » de Julien est une lecture.
scellé à 07:41:58 (Paris)
