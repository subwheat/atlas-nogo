# PREREG — audit du tour 17, point E3 (« courbure totale ») — 2026-12-10, scellé à 10:31:08 (Paris)

Auteur du plan : Claude. Calcul chez Claude ; Grok a reçu la même question à 10:29 (réplication à l'aveugle, second onglet).

## Origine
Message de Julien de 10:21 (« Mac et Julien réveillés ») suivi d'un texte collé, attribué à Gemini d'après son contenu. Phrase visée, mot pour mot : « Piège à vérifier immédiatement : est-ce une propriété nouvelle, ou une réécriture algébrique tautologique du seuil de qualité q > 1 qui a servi à sélectionner les 169 triplets ? »
Objet audité : E3 du tour 17 (descriptif, sans critère) : D = 3 ln rad(abc) − ln(abc) ; « D < 0 pour 31 des 169 gagnants du papier A ; jamais pour 20 000 témoins ».

## Algèbre faite à la main AVANT tout calcul (10:25 à 10:35)
- A1. D < 0 implique q > 1. Preuve : a < c et b < c, donc abc < c³ ; D < 0 veut dire rad³ < abc ; donc rad³ < c³, rad < c, q = ln c / ln rad > 1. La réciproque est fausse (exemple attendu : tout gagnant avec a = 1 et q < 1,5).
- A2. D est une fonction exacte de q et des tailles : D = ln c · (3/q − 1) − ln(ab).
- A3. D < 0 équivaut à ρ > 3 avec ρ = ln(abc) / ln rad(abc). Ce rapport est tabulé sur la page abc de A. Nitaj (lue par résumé ce matin : « good abc-Szpiro-examples » pour ρ > 4, record 4,41901). Nom classique, pas une grandeur nouvelle.
- Conséquence : le « 0 sur 20 000 témoins » est automatique dès qu'aucun témoin n'est gagnant, et la sortie du tour 17 disait déjà « gagnants (q > 1) : 0 » parmi les témoins.

## Contrôles à lancer
- C1. A2 vérifié sur les 169 (écart < 1e-9), et A1 (les 31 ont q > 1 : trivial), plage des q des 31 et des 138 autres, nombre de gagnants à a = 1.
- C2. Recensement exhaustif de tous les gagnants (a < b, a + b = c, pgcd 1, rad(abc) < c) pour c ≤ 2^20, code C neuf. Par coquille dyadique 2^k < c ≤ 2^(k+1), k = 1 à 19 : gagnants, nombre de D < 0 (comparaison exacte en entiers rad³ < abc), plus petit D, plus grand ρ.
  - Contrôle du code n° 1 : la réunion des coquilles k = 5 à 13 (32 < c ≤ 16384) doit donner 169 gagnants et 31 D < 0, sinon le code est faux et rien n'est lu.
  - Contrôle du code n° 2 : nombres cumulés de gagnants pour c < 10^2, 10^3, 10^4, 10^5, 10^6, à comparer à la table publiée (Wikipédia, à relire en ligne APRÈS le calcul ; je ne mets aucun chiffre de mémoire ici).
- C3 (témoin honnête, descriptif) : la part des gagnants à D < 0 dans les autres coquilles. C'est le seul témoin qui a un sens, puisque D < 0 n'existe que chez les gagnants.

## Pari (faible, 55 %)
Pour chaque coquille k = 13 à 19, la part des gagnants à D < 0 est entre 10 % et 30 %. Raison : 31/169 = 18,3 % sur k = 5 à 13 ; bruit binomial attendu de 3 à 6 points par coquille si la part est constante ; je ne sais pas s'il y a une tendance. Perdu si une seule coquille sort de la plage.

## Ce qui serait une surprise
- Un gagnant à D < 0 avec q ≤ 1 (impossible par A1 : ce serait une erreur de code).
- 169 ou 31 non retrouvés.

## Verdict annoncé avant calcul (lecture de Claude)
Le contraste « 31 sur 169 contre 0 sur 20 000 » n'est pas un signal : le zéro est une conséquence logique de q ≤ 1 chez les témoins. Ce qui reste est une statistique descriptive classique (part des gagnants de rapport ρ > 3).
