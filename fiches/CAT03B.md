---
id: CAT03B
titre: Catalogue abc, contrôle : les hits de c < 10¹⁸ avec rad(ab) ≤ 1000 trouvés par notre programme sont-ils exactement ceux de la table d'ABC@home ? (oui, 32 816 des deux côtés)
section: abc
case: b
date: 2026-12-14
verdict: vrai (connu)
enonce: —
---

## Question
Le supplément de Leyde étant hors d'atteinte (serveur en panne), que vaut le programme de CAT03 là où la réponse est connue ? Sous 10¹⁸, ABC@home annonce une table complète. On y compare la même lamelle : tous les hits avec 3 ≤ c < 10¹⁸ et rad(ab) ≤ 1000.

## Plan scellé
- Fichier : plans/PREREG_CAT03B.md (14 déc. 2026, 03:15 Paris)
- Empreinte SHA-256 : 67718a82f81b1af549941da949fda9ad2cdc1c2f4149f5b2cf364585ed5f2595

Scellé avant le calcul. La sortie de notre programme a été gelée (empreinte prise) avant l'extraction de la table.

## Témoin
La sortie restreinte à c ≤ 3·10⁷ doit être l'ensemble des lignes de V51 avec rad(ab) ≤ 1000.

## Verdict
**vrai (connu) — les deux ensembles sont égaux : 32 816 triplets de chaque côté, aucun manque dans aucun sens.**

- Notre programme (data/cat03_v01.c, inchangé) : 18 458 446 couples candidats, 32 816 hits. Fichier data/cat03b_lamelle_T1000_sous1e18.txt (sha256 9161e859…48d5).
- Table d'ABC@home : abctriples_below_1018.gz (sha256 8d40b46d…912c, vérifiée à la lecture), 14 482 065 lignes ; 32 816 ont rad(ab) ≤ 1000 (data/cat03b_filtre_v01.c).
- Témoin V51 : 1 388 lignes des deux côtés, identiques.
- Lecture : la table d'ABC@home est confirmée sur cette lamelle par une méthode sans rapport avec la sienne, et le programme de CAT03 est validé sur un domaine où la réponse est connue. La meilleure qualité de la lamelle est celle du triplet de Reyssat, 2 + 3¹⁰·109 = 23⁵ (1,6299).

Paris de Claude : 2 tenus sur 2.

**Ce que le test ne dit pas.** Rien au-delà de 10¹⁸. La lamelle ne représente que 32 816 des 14 482 065 lignes de la table. La déclaration de complétude d'ABC@home n'a pas été relue sur la page de Leyde (serveur en panne) ; elle est rapportée par la préface de la thèse de Palenstijn, vue par résumé automatique. Le fichier de la table vient du Mac de Julien, où ChatGPT l'avait déposé pour la voie B des partenaires de Farey.

## Énoncé bordé (archive d'Alpöge)
—

## Réplication
Compiler data/cat03_v01.c, lancer « cat03 1000 k 64 3 1000000000000000000 » pour k de 0 à 63, réunir et trier. Une douzaine de minutes sur quatre cœurs.
