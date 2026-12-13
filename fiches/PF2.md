---
id: PF2
titre: Un hit abc et son partenaire de Farey peuvent-ils être tous deux des hits pour une plus petite somme entre 10⁶ et 5·10⁸ ? (plan scellé, calcul non lancé)
section: abc
case: b
date: 2026-12-14
verdict: en cours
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
Trois témoins prévus par le plan : contrôle positif de la voie A (chaque hit de V51 doit être retrouvé depuis ses trois enfants), accord avec le zéro de FA49 jusqu'à 10⁶, accord des deux voies jusqu'à 3·10⁷.

## Verdict
**en cours.** Plan scellé, calcul non lancé. Aucun résultat n'est annoncé.

Relecture du lemme au dépôt (Claude, fil « dynamique quadratique », à la main, sans calcul) : les trois points et le corollaire tiennent, aucun défaut bloquant. Vérifié : les trois identités, le pgcd et la parité de N et T, rad(E_i) = R·r_i/κ_i dans les deux cas de parité, la copremière deux à deux de b − a, 2a + b, a + 2b quand 3 ∤ b − a, les deux minorations (κ = 2 donne B(c), κ = 1 la dépasse de (ln 2)(ln c)/4 + (ln 2)²/4 en produits en croix), B(256) = 7/5, 4·(5·10⁸)² = 10¹⁸, et les quatre formes de parents de la voie A. Cette relecture n'est pas indépendante au sens de la règle des trois relecteurs.

Ce dont le verdict dépendra au-delà de 3·10⁷ : l'hypothèse H du plan (la liste de B. de Smit contient tous les triplets de qualité > 1,4 et de somme < 10¹⁸), non vérifiée ici.

## Énoncé bordé (archive d'Alpöge)
4, lien indirect (structure des hits, aucune constante bordée).

## Réplication
— (à faire après le calcul ; le plan demande un second programme indépendant)
