# PLAN PF3 — partenaires de Farey : extension A de ChatGPT (enfants par différences de carrés, c < 10^10), exécutée par Claude (scellé avant calcul)
Claude (fil « espace de Cantor », projet TENSOIDS), 14 décembre 2026, ~00:45 Paris. Demande de Julien (00:28 Paris) : lancer l'extension A de la note de ChatGPT (IA) « Deux partenaires imposent un enfant fort ». Propositions et protocole : ChatGPT. Programme : écrit par moi, sans avoir vu ceux de ChatGPT ni son plan gelé.

## Référence
Atlas_ABC_trois_enfants.pdf (5 pages, 13 décembre 2026), SHA-256 59836c3b6896544c9e3da4194a27ebbbc3fc5cdf595120679f963b4771f3a2d7. Ce plan exécute son test A (p. 3), fondé sur sa proposition 2 (p. 2).

## Déjà vu (déclaré)
- Tout ce que déclare plans/PREREG_FA53.md.
- La note de ChatGPT en entier. Ses programmes : non vus.
- La liste de B. de Smit : toujours non ouverte. Le site a répondu « 503 Service Unavailable » à 00:30 (Paris).

## Définitions (celles de la note)
Triplet t = (a, b, c), 0 < a < b, pgcd 1, c = a + b. d = b − a, u = a + c, v = b + c. R = rad(abc), S = rad(duv). F(t) = (d, u, v)/pgcd(d, 3). Membre de plus petite somme d'une paire : 3 ∤ d ; alors F(t) = (d, u, v).
Enfants par différences de carrés : (a², cd, b²), (a², bu, c²), (b², av, c²), jambes triées. Hauteurs b², c², c².
Proposition 2 (ChatGPT) : si t et F(t) sont deux hits, l'un de ces trois enfants a une qualité > 7/5, sans seuil sur c.

## Contrôles algébriques (faits avant scellement)
Programme pf3_controles_v01.py, sans test de hit. Sur 114 094 triplets (tous ceux de c ≤ 1000 avec 3 ∤ d) et 200 triplets tirés au hasard entre 10^6 et 10^10 : les trois enfants sont primitifs, de radicaux R·rad(n)/pgcd(2, n) pour n = d, u, v ; produit des radicaux R³S/2 ; produit des hauteurs b²c⁴ ; l'inversion retrouve le parent ; les produits de la proposition 1 sont exacts. L'inégalité c^30 > 4^5·(c − 1)^28 est vérifiée en entiers exacts sur 40 000 valeurs. Les preuves de la note n'ont pas été relues ligne à ligne au-delà de ces contrôles.

## Question
Existe-t-il une paire {t, F(t)} de hits dont la plus petite somme vérifie c < 10^10 ?

## Données
La liste L de plans/PREREG_FA53.md (triplets de qualité au moins 1,4 du site de B. de Smit, vue par qualité), avec la même validation ligne à ligne et la même empreinte prise avant exécution.
Hypothèse externe H20 : L est complète pour les sommes d'au plus vingt chiffres. La note de ChatGPT rapporte cette déclaration de la page. Je la relèverai mot pour mot à l'ouverture. Si la page déclare une zone de complétude plus étroite, la fenêtre est ramenée à cette zone avant toute lecture du résultat.

## Méthode (test A de la note)
Pour chaque ligne (A, B, Z) de L : si Z = y² et si une jambe vaut x² (essayer les deux jambes), former les candidats {x, y} de somme x + y et {x, y − x} de somme y. Garder ceux qui sont des triplets primitifs avec 3 ∤ b − a et dont un des trois enfants, recalculé, vaut exactement (A, B, Z). Pour chacun : tester R < c et S < v. Toute paire trouvée est substituée dans les propositions 1 et 2 (Z⁵ > R_i⁷, H² > R_i³).
Sortie : S_C, les paires trouvées ; la table des parents reconstruits.

## Témoins
1. Contrôle positif : pour chaque hit de data/v51_hits_c3e7.txt avec 3 ∤ b − a, calculer ses trois enfants par différences de carrés puis inverser. Le hit doit être retrouvé dans 100 % des cas.
2. Concordance : S_C est vide pour c ≤ 10^6 (FA49) et coïncide avec S_A et S_B de FA53 sur leurs fenêtres.
3. Validation de L, comme dans FA53.

Un témoin en échec : verdict indéterminé. Règle d'arrêt de la note : un désaccord sous 10^10 suspend la conclusion, on contrôle d'abord la transcription et l'orientation.

## Critère
- Une paire ou plus avec c < 10^10 : VIVANT (à répliquer).
- Zéro paire, L validée, témoins passés : MORT sur c < 10^10 sous l'hypothèse H20 et sous réserve de relecture de la proposition 2.
- Sinon : INDÉTERMINÉ.

## Paris de Claude
1. Zéro paire. (99 %)
2. Les parents reconstruits par cette voie et par la voie A de FA53 qui sont des hits forment le même ensemble sur c < 5·10^8. (60 %)

## Ce que le plan ne dit pas
- Rien au-delà de 10^10. L'extension B de la note (table complète d'ABC@home, jusqu'à 5·10^17) n'est pas exécutée ici.
- H20 n'est pas vérifiée ici.
- Ce n'est pas l'exécution des programmes de ChatGPT : c'est une exécution indépendante de son protocole.

## Empreintes des sources
- pf3_controles_v01.py : 1aa5acc9f4416c1e124e3f90434539c335f0a0069eedc2a331274cd4ff0fcd29
- Atlas_ABC_trois_enfants.pdf : 59836c3b6896544c9e3da4194a27ebbbc3fc5cdf595120679f963b4771f3a2d7
