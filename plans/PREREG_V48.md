# PREREG V48 : réseau de Mordell–Weil des courbes de Frey de rang 1 (11 déc. 2026, avant calcul)

Origine : idée 3 de V47 (« Lattice is all you need », message de Julien du 11 déc. 14:04 Paris). Julien, 14:40 (relayé) :
« Oui lance ». Écrit par Claude. Pas de Grok ni de Gemini (non demandé).

## Idée (SPÉCULATION)
Le réseau de Mordell–Weil E(Q)/torsion, muni de la hauteur de Néron–Tate, est le seul réseau « global » d'une courbe de Frey
(V47 : la forme des réseaux à l'infini et en p est locale). Folle : à conducteur égal, les hits de rang 1 ont un régulateur
R = ĥ(générateur) anormalement PETIT (réseau de Mordell–Weil plus dense) que les témoins.

## Données
- Hits : catalogue exact V40 (1 269 hits, c ≤ 10^6, sha256 00046171…). Courbe de Frey comme V43 (y² = x(x − a)(x + b) ou son
  tordu par −1, plus petit conducteur, modèle minimal). Gardés : semi-stables, N ≤ 100 000, signe −1, rang analytique 1
  (ellanalyticrank) ; un hit par classe d'isogénie (le premier dans l'ordre du catalogue).
- Témoins : énumération de V43 (triplets c′ ≤ 32 100, rad ∈ {N, 2N}, q′ < 0,85), même N qu'un hit retenu, semi-stables, signe −1,
  rang analytique 1, classe sans courbe de hit (classe PARI ou signature a_p, p impair ≤ 97) ; un témoin par classe (le premier
  dans l'ordre c′ puis a′).

## Mesures (PARI 2.19.1, 4 processus)
Point de Heegner (ellheegner, 120 s au plus par courbe, sinon courbe écartée et comptée), saturé aux premiers ≤ 100
(ellsaturation) ; R = ellheight(E, générateur) ; ellbsd(E) ; Sha_an = L′(E,1)/(ellbsd·R). Courbes dont Sha_an n'est pas un carré
entier à 10⁻³ près : écartées et comptées.

## Statistique et critère tueur
Niveaux N ayant au moins un hit et un témoin mesurés. Écart D_N = moyenne(ln R, hits) − moyenne(ln R, témoins).
z = moyenne(D_N) / (écart type / √n) ; test du signe (bilatéral) en complément.
- SURVIT si z < −3 ; TUÉE si z > −2 ; INDÉCISE sinon (et INDÉCISE si moins de 10 niveaux).
- Secondaire (descriptif, même statistique) : ln L′(E,1), ln ellbsd, ln ω₁, ln ∏c_p, ln Sha_an, ln T, ln(R / ln|Δ_min|), ln|Δ_min|.
- Si plus de 10 % des courbes d'un groupe sont écartées (alarme, erreur, Sha), le signaler comme biais possible.

## Paris de Claude (avant calcul, SPÉCULATIONS)
- P1 : idée 3 TUÉE ; R plutôt PLUS GRAND chez les hits (z > +2). Raison : BSD au rang 1, L′ = (Ω·∏c/T²)·R·Sha ; V45 a montré une
  période bien plus petite chez les hits à N égal ; si L′ est ordinaire, R·Sha·∏c doit compenser.
- P2 : ln ω₁ nettement plus petit chez les hits (z < −3) et ln ∏c_p plus grand (z > +3).
- P3 : Sha_an carré pour au moins 95 % des courbes.

## Test de fumée (déclaré)
Avant d'écrire ce plan, temps mesurés sur 4 hits de rang 1 (N = 2 442, 6 006, 5 538, 52 206) : ellheegner 0,05 à 9 s ; R vus :
1,47 ; 2,55 ; 23,4 ; 0,60 ; Sha_an = 1. Aucun témoin regardé.

## Fichiers
code/v48/v48_mw.py, ce PREREG, SHA256_AVANT_LANCEMENT_V48.txt ; sorties v48_sortie.txt, v48_resultats.json.
