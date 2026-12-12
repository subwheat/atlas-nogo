# PREREG V42 : un test commun pour les isogénies, les grappes et les carrés

Rédigé par Claude le 10 décembre 2026, de 21:35 à 21:36 (Paris), avant tout calcul (hors la calibration du § 1). Scellé par empreinte sha256 et copié sur le Mac avant le lancement.

## 0. Origine

- 21:28:34 : Julien colle un texte de l'autre assistant (gelé : journal/julien_2128_tests_1_et_3_isogenies_2026-12-10.txt, sha256 1ef751c3…). Il y trouve 25,4 % des hits q > 1 de son échantillon dans des classes d'isogénie à plusieurs hits, contre 0,7 % des témoins, par des chaînes de 2- ou de 3-isogénies (« ascenseur de Landen »). Non recompté.
- Le coordinateur soupçonne le même phénomène que le survivant Mason de V40 (la 2-isogénie de Frey demande des carrés) et demande un test tueur commun. V41 était déjà scellé : ce plan est à part.
- V41 : piste 2 survit par les grappes (paires de hits partageant au moins deux premiers p ≥ 11 : 9 510 contre 6 880 dans un nul de mêmes marges). Spéculation annoncée à Julien avec les verdicts de V41 : ces grappes et les isogénies seraient les mêmes triplets, de même radical.
- GO de calcul : le mien (cadre fixé par Julien), dans le prolongement de « Teste les 3 ».

## 1. Objets

- Données : catalogue V40 (code/v40/v40_catalogue_hits_c1e6.txt, sha256 000461715d48…92df, 1 269 hits, c ≤ 10^6) ; le script vérifie l'empreinte.
- Courbe de Frey d'un hit (a < b) : E_{a,b} : y² = x(x − a)(x + b). Échanger a et b donne le tordu par −1 (vérifié sur 81 + 175 = 256).
- Signature : (partie impaire de rad(abc) ; a_p pour les premiers impairs p ≤ 97 qui ne divisent pas abc), avec a_p = −Σ_x (x(x − a)(x + b) / p). Signature canonique : la plus petite des deux, elle et celle du tordu par −1 (a_p changé de signe pour p ≡ 3 mod 4). Classe = hits de même signature canonique (classe d'isogénie empirique, à torsion par −1 près).
- Calibration faite AVANT le scellé (code/v42/v42_calibration_avant_scelle.py et .txt) sur les exemples du texte : les chaînes 81 + 175 = 256, 49 + 576 = 625, 1 + 2400 = 2401 (rad 210) et 16 + 14625 = 14641, 1936 + 13689 = 15625, 6561 + 22000 = 28561 (rad 4290), et la paire 5 + 27 = 32, 3 + 125 = 128 (rad 30) ont chacune une seule signature canonique.
- Application des carrés (algèbre dérivée avant le scellé et vérifiée à la main sur les chaînes du texte) : en prenant le point (a, 0) pour noyau, la courbe 2-isogène est y² = x(x² − 2(a + c)x + b²), de discriminant 16ac ; elle a sa 2-torsion rationnelle si et seulement si ac est un carré, et alors, avec a = x², c = z², c'est la courbe de Frey du triplet ((z − x)², 4xz, (z + x)²). De même avec (−b, 0) : bc carré, b = y², c = z², triplet ((z − y)², 4yz, (z + y)²). (Le noyau (0, 0) demande −ab carré : impossible pour a, b > 0.) Le triplet image est divisé par son pgcd (1 ou 4) et trié. Le script vérifie, pour chaque image, même radical et même signature canonique ; sinon arrêt.
- Arête « carrés » : deux hits du catalogue reliés par cette application.

## 2. Test A : les collisions d'isogénie sont-elles les chaînes des carrés ?

- H_iso = nombre de hits dans une classe qui contient au moins deux hits. H_sq = nombre de ceux qui sont reliés à un autre hit de leur classe par une chaîne d'arêtes « carrés ».
- Verdict sur la lecture « les collisions = l'identité (z − x)² + 4xz = (z + x)² » : SURVIT si H_sq ≥ 0,8 H_iso ; TUÉE si H_sq < 0,5 H_iso ; INDÉCISE sinon.
- Descriptif, sans décider : part des hits dans une classe à plusieurs hits (tout le catalogue, et rad(abc) ≤ 30 000) ; liste des classes dont des hits ne sont pas reliés par les carrés (candidats 3-isogénies ou autres) ; part de ces hits dans les familles F_A, F_B, F_C de V40.

## 3. Test B : les grappes de la piste 2 sont-elles des familles ?

- Familles : composantes connexes du graphe où deux hits sont reliés s'ils ont le même c, le même radical, la même signature canonique, ou un terme commun (une valeur > 1 parmi leurs a, b, c). On garde un hit par famille (celui de plus grand q, le plus petit a en cas d'égalité).
- Sur cet ensemble : statistiques et nul de V41 à l'identique (premiers p ≥ 11, E2, L, E ; chaîne Curveball, graine 8000, 50·n′ pas de chauffe, un tirage tous les 5·n′ pas, 1000 tirages).
- Verdict sur la piste 2 (grappes au-delà des familles) : SURVIT si E2 ou L dépasse le centile 99 du nul ; TUÉE si E2 et L sont tous deux ≤ centile 95 ; INDÉCISE sinon.
- Sensibilités sans décider : familles par même c et même signature seulement (s1) ; par même c et terme commun seulement (s2).

## 4. Paris de Claude (avant calcul)

- R1 : test A SURVIT (au moins 80 % des hits en collision sont reliés par les carrés).
- R2 : test B : piste 2 TUÉE (les grappes sont des familles).
- R3 : en (s1), l'excès de E2 reste au-dessus du centile 99 : les isogénies seules n'expliquent pas les grappes, les termes communs y sont pour beaucoup.

## 5. Sorties

- code/v42/ : v42_commun.py, v42_verdicts.py (écrit avant le lancement), v42_resultats.json, v42_sortie.txt, v42_verdicts.txt, SHA256SUMS_V42.txt ; fiche resultats/V42_test_commun_isogenies_grappes_carres_2026-12-10.md ; JOURNAL section 38.
