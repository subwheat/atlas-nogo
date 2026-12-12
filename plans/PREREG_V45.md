# PREREG V45 : degré modulaire des courbes de Frey, hits contre témoins de même N (11 déc. 2026, avant calcul)
Origine : texte collé par Julien à 00:46 (« méthode congruence », degrés modulaires, régime « explosion de congruence impaire » à N = 2 534) ; correction LMFDB de Julien à 00:53 (9 classes à 2 534) ; GO carte 00:52 (réinstaller PARI, tester).
Données : courbes de V43 (code/v43/v43_resultats.json) : hits semi-stables de rang 0, N ≤ 100 000, et témoins V43 (courbes de Frey de triplets non-hits q′ < 0,85, même N, classe sans hit). On ne garde que les N qui ont au moins un hit ET un témoin.
Mesures (PARI 2.19.1, ellmoddegree, ellperiods sur le modèle minimal) :
 D = ln deg(φ_E) de la courbe de Frey elle-même.
 A = ln Aire(E) (covolume du réseau des périodes).
 P = D + A = ln(deg·Aire), qui ne dépend que de la forme f (Petersson, à la constante de Manin près) : la part « congruence » une fois la période retirée.
Statistique : pour chaque N, moyenne(hits) − moyenne(témoins) ; z = moyenne des écarts / erreur type, sur les N ; plus test du signe.
Paris :
 P1 D plus grand chez les hits, z > 3.
 P2 P sans écart : |z| < 2 (« l'explosion » est la période). Test tueur de la lecture « congruence » : z(P) > 3.
 P3 contrôle : deg·Aire constant sur une classe d'isogénie (écart < 1 % sur ln, au facteur de Manin 2 près) sur 2534 et 210.
Descriptif : 7 + 32761 = 32768 (N = 2 534) : rang de P parmi les courbes du niveau disponibles.
