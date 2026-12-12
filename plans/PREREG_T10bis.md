# PREREG T10 bis : les 66 triplets écartés du tour 10 (les meilleurs hits), avec un témoin qui tourne les rôles de a et c

Écrit par Claude le 12 déc. 2026 à 07:22 (Paris), avant tout calcul de témoin. Demande de Julien (07:21, relayée) : « Les 66 meilleurs hits
jamais testés en T10 [...] lance ça ». Calcul par Claude seul, Python pur ; réutilise code/t10/fastgeo.py (geo) et code/t10/abc_t10.py
(strata_primary, convolve, hypergeom, p_two_sided) sans les modifier.

## Déjà vu avant ce plan (déclaré, important)
- T10 étape B a déjà publié le n_tri des 66 écartés : n_tri = 1 pour 53, = 2 pour 12, = 3 pour 1 ; a = 1 pour 34 d'entre eux. Médiane de q : 1,1127.
- Post hoc T10 (seuil 1 témoin) : 133 gardés, 36 encore écartés (34 avec a = 1, plus (2, 245) et (3, 128)).
- Ce test n'est donc PAS aveugle sur les triplets. La seule grandeur nouvelle est la fréquence de n_tri = 2 chez les témoins.

## Les 66 triplets
- Exactement les triplets « écartés » de la règle principale de T10 (strates de même c, fenêtre a' dans [a/√2, a√2], moins de 10 témoins),
  recalculés avec strata_primary sur papier_A/bundle_v1.0/data/hits_169_frey.csv (sha256 7db5b3c8…ec12). Contrôle C0 : on retrouve 66, dont 34 a = 1.

## Groupe A1 (a = 1) : pas de test, un fait
- Pour x = 1/c : 1/c est voisin de 0/1 dans le graphe de Farey (|1·1 − 0·c| = 1) et d'aucun autre sommet du triangle {0/1, 1/1, 1/0} si c ≥ 3,
  donc d_tri = 1 et n_tri = 1 pour tout c. Contrôle C1 : geo(1, c, 'tri') = (1, 1) pour tous les c de 3 à 20 000.
- Conséquence écrite d'avance : pour a = 1 la sonde n_tri est aveugle par construction ; aucun témoin ne peut différer. Verdict de ce groupe :
  « mort par construction » (la sonde ne peut rien voir), pas « pas d'effet ».

## Groupe R (a ≥ 2, 32 triplets attendus) : le test
- Témoin tourné : même a, c' entier avec c² ≤ 2c'² et c'² ≤ 2c², pgcd(a, c') = 1, c' > 2a, c' ≠ c. (Fenêtre de T10 appliquée à c au lieu de a.)
- Strates : par valeur de a, fusion des fenêtres qui se chevauchent (comme T10). Strate gardée si elle a au moins 10 témoins.
- Statistique principale (une seule) : T = nombre de triplets gardés de R avec n_tri(a/c) = 2. Loi nulle : hypergéométrique par strate, convolution
  exacte ; p bilatéral = min(1, 2·min(P(T ≤ t), P(T ≥ t))).
- Issues : « signal » si p < 0,01 ; « mort » si p ≥ 0,05 ; sinon « non tranché ». Un « mort » ne vaut qu'au-dessus de l'écart détectable.
- Étape A (avant de lire T) : nombre de strates et de triplets gardés ; fréquence de n_tri = 2 chez les témoins seuls ; écart minimal δ détectable
  à 80 % (même méthode que T10).

## Descriptif (sans verdict)
- Mêmes calculs pour n_tri = 1 et n_tri ≥ 3. Fenêtre élargie à un facteur 2 (c/2 ≤ c' ≤ 2c). Triplets encore écartés, avec leur q.

## Pari de Claude (avant calcul)
- P1 : C0 et C1 tiennent. P2 : groupe R « mort ». P3 : la fréquence témoin de n_tri = 2 dépasse 0,2.

## Portée
- Même avec un « signal », 32 triplets sur une coquille c ≤ 16 384 : une association, à refaire sur le catalogue c ≤ 10^6 avant toute phrase.
- Énoncé bordé : 4 (abc sur Q), au sens de l'atlas : ce que la sonde voit ou ne voit pas, rien sur l'énoncé.
