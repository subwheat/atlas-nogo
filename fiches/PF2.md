---
id: PF2
titre: Un hit abc et son partenaire de Farey peuvent-ils être tous deux des hits pour une plus petite somme entre 10⁶ et 5·10⁸ ? (aucune paire : décompte direct jusqu'à 3·10⁷, puis par la liste de de Smit jusqu'à 5·10⁸)
section: abc
case: b
date: 2026-12-14
verdict: mort
enonce: 4 (indirect)
---

## Question
Suite de FA49 (zéro paire pour c ≤ 10⁶). Existe-t-il une paire {t, F(t)} de hits, F(a, b, c) = (b − a, 2a + b, a + 2b) / pgcd(b − a, 3), dont la plus petite somme c vérifie 10⁶ < c < 5·10⁸ ? Le plan s'appuie sur un lemme : si t et F(t) sont deux hits et c ≥ 256, l'un des trois « enfants » de degré 2 de t a une qualité > 1,4 et une somme < 4c², donc figure dans la liste des triplets de qualité > 1,4 de somme < 10¹⁸, si cette liste est complète.

## Plan scellé
- Fichier : plans/PREREG_PF2.md (reçu sous le nom PREREG_PF2_v01.md, déposé octet pour octet)
- Empreinte SHA-256 : b83afebdb5b9961fc4847f4b0d079295e6d9e3f28d1694effd8aacb84b2172ca
- Auteur du plan, du lemme et du programme de contrôle : un autre Claude (fil « espace de Cantor », projet TENSOIDS). Scellé sur demande de Julien.
- Programme de contrôle algébrique joint : data/pf2_controles_v01.py (empreinte dans data/SHA256SUMS, identique à celle que porte le plan). Il n'a pas été réexécuté au dépôt.

## Témoin
Les trois témoins du plan passent. Contrôle positif de la voie A : les 5 096 hits de V51 avec c ≥ 256 et 3 ∤ b − a sont tous retrouvés depuis leurs trois enfants. Accord avec FA49 : les deux voies sont vides jusqu'à 10⁶. Accord des deux voies : mêmes paires (aucune) sur 256 ≤ c ≤ 3·10⁷.

## Verdict
**mort — aucune paire. Sans condition jusqu'à 3·10⁷ (décompte direct) ; jusqu'à 5·10⁸ sous l'hypothèse H.**

- Voie B (décompte direct, méthode de FA49) : 5 529 hits de V51 (c ≤ 29 984 768), dont 5 107 avec 3 ∤ b − a. **Zéro partenaire hit.** Parmi ces départs, 32 + 28561 = 28593 donne le meilleur partenaire, 28529 + 28625 = 57154, de qualité 0,44632.
- Voie A (par la liste) : sur les 160 triplets de la liste de somme < 10¹⁸, 7 ont la forme d'un enfant (somme carrée et une jambe carrée ; rangs 23, 37, 73, 109, 143, 162, 163). Ils donnent 14 parents. 3 sont écartés (3 | b − a). Parmi les 11 autres, 2 sont des hits : 10 + 2187 = 2197 (q = 1,290) et 841 + 244297728 = 244298569 (q = 1,089). **Aucun partenaire n'est un hit** ; le meilleur a la qualité 0,501 (1 + 73 = 74, partenaire de 24 + 25 = 49).
- Liste : data/desmit_q14_241.txt, 241 lignes validées (a + b = c, pgcd 1, qualité recalculée à 10⁻⁴ de l'affichée). Écart au plan : le site de Leyde répondait « 503 » dans la nuit du 13 au 14 décembre ; la liste vient d'une capture HTML du 19 mai 2026 de la même page, fournie par Julien (voir la fiche PF3).
- Exécution : le plan prévoyait un programme pf2.py. Les deux voies ont été exécutées par data/pf3_v01.py, qui reprend les fonctions de data/pf2_controles_v01.py, en même temps que le test de PF3.

Paris de Claude : 3 tenus sur 3 (zéro paire ; 7 lignes de forme « enfant », entre 2 et 30 ; au moins un parent reconstruit est un hit).

Relecture du lemme au dépôt (Claude, fil « dynamique quadratique », à la main, sans calcul) : les trois points et le corollaire tiennent, aucun défaut bloquant. Vérifié : les trois identités, le pgcd et la parité de N et T, rad(E_i) = R·r_i/κ_i dans les deux cas de parité, la copremière deux à deux de b − a, 2a + b, a + 2b quand 3 ∤ b − a, les deux minorations (κ = 2 donne B(c), κ = 1 la dépasse de (ln 2)(ln c)/4 + (ln 2)²/4 en produits en croix), B(256) = 7/5, 4·(5·10⁸)² = 10¹⁸, et les quatre formes de parents de la voie A. Cette relecture n'est pas indépendante au sens de la règle des trois relecteurs.

**Ce que le test ne dit pas.** Au-delà de 3·10⁷, le zéro dépend de l'hypothèse H du plan (la liste de B. de Smit contient tous les triplets de qualité > 1,4 et de somme < 10¹⁸). La page de de Smit et la thèse de Palenstijn la déclarent (voir PF3) ; elle n'est pas vérifiée ici. Rien au-delà de 5·10⁸ par ce plan : PF3 porte la fenêtre à 10¹⁰.

## Énoncé bordé (archive d'Alpöge)
4, lien indirect (structure des hits, aucune constante bordée).

## Réplication
Programme data/pf3_v01.py (sha256 3dad51ea…), sortie PF3_resultats_v01.json (sha256 24b19292…), moins d'une seconde. Les deux voies du même programme concordent sur leur fenêtre commune. ChatGPT (IA) a répliqué PF2 le 14 décembre après avoir reçu la synthèse de Claude. Un second code réduit les deux jambes candidates par leur pgcd. Il retrouve les 14 parents, les 3 exclusions et les 11 couples de radicaux, dont deux parents hits. Pour la voie directe, un nouveau crible depuis les entiers de 1 à 30 000 000 restitue les 5 529 lignes de V51 à l’octet près hors en-tête. Les 5 107 départs orientés ont été vérifiés. Aucune paire. Les 5 096 départs de somme au moins 256 sont tous retrouvés depuis chacun de leurs trois enfants.
