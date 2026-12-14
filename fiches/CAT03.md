---
id: CAT03
titre: Catalogue abc, bloc 2 : tous les hits avec 10¹⁸ ≤ c < 2⁶³ et rad(ab) ≤ 3000 (14 550 hits, deux programmes d'accord ; 4 447 d'entre eux ne sont pas dans le supplément de Leyde)
section: abc
case: b
date: 2026-12-14
verdict: vrai (peut-être neuf)
enonce: —
---

## Question
Au-delà de 10¹⁸, la table d'ABC@home n'est plus annoncée complète. L'atlas peut-il y publier un bloc dont la couverture est garantie ? Chantier CAT-03 de la note de ChatGPT (IA) « Un catalogue indépendant pour l'Atlas abc » (14 déc. 2026, § 4) : recenser tous les hits (a + b = c, pgcd 1, a < b, rad(abc) < c) avec 10¹⁸ ≤ c < 2⁶³ et rad(ab) ≤ T, puis les comparer au supplément de Leyde (pages de B. de Smit).

## Plan scellé
- Fichier : plans/PREREG_CAT03.md (14 déc. 2026, 01:33 Paris)
- Empreinte SHA-256 : db0457a654540e685810b51668b2422e8e0ef71bfa76c62487a860afee4474de

Scellé avant l'exécution. Seuls les nombres de candidats avaient été comptés, pour estimer le coût.

## Témoin
Réplique indépendante sur tout le domaine de chaque palier : autre programme (Python), autre énumération, radical de c par PARI avec primalité prouvée. Avant scellement, le radical du programme C avait été comparé à PARI sur 30 000 entiers difficiles (0 désaccord).

## Verdict
**vrai (peut-être neuf) — 14 550 hits recensés et répliqués ; le supplément de Leyde en contient 10 103 et aucun autre ; 4 447 hits vérifiés n'y figurent pas.**

| Palier T | Couples (a, b) candidats | Hits | Les deux programmes |
|---|---|---|---|
| 100 | 61 050 | 691 | identiques |
| 300 | 590 840 | 2 265 | identiques |
| 1000 | 4 239 207 | 6 644 | identiques |
| 3000 | 24 463 969 | 14 550 | identiques |

- Méthode : pour chaque m sans carré ≤ T et chaque partage de ses facteurs premiers entre a et b, on engendre tous les a et b de ces supports exacts, puis on teste m·rad(a + b) < a + b en entiers exacts. Chaque couple du domaine est vu une fois et une seule. Les paliers sont emboîtés (vérifié).
- Fichier publié : data/cat03_lamelle_T3000.txt (colonnes a, b, c, rad(abc), rad(ab) ; sha256 dcf07067…f1b1). Les paliers inférieurs s'en déduisent par la dernière colonne.
- Meilleures qualités du bloc : 1,3587 pour 3³·5⁶ + 2¹³·31¹⁰ = 7³·11⁷·631·1591969 ; 1,3492 pour 2²¹ + 3¹⁵·11⁸·37² = 5³·7²·31⁵·1637·14669. Aucune qualité au-dessus de 1,4 ; 20 au-dessus de 1,2 ; 492 au-dessus de 1,1. Le terme a vaut 1 dans 630 hits.
- Garantie annexe (note, § 4, vérifiée) : pour un hit, rad(ab) < c / rad(c). Le bloc contient donc tous les hits de la tranche avec c / rad(c) ≤ 3001.
- **Comparaison à Leyde (14 déc., vers 09:45 Paris, après le gel).** Le supplément big_triples.gz (9 345 651 lignes « c a », 10¹⁸ ≤ c < 2⁶³, sha256 a7e6b9c7…9c2b) a été téléchargé du serveur de Leyde par ChatGPT dans la nuit et déposé sur le Mac de Julien. Il contient 10 103 lignes avec rad(ab) ≤ 3000. Elles sont **toutes** dans notre liste (contrôle positif du plan : passé). À l'inverse, **4 447 de nos 14 550 hits sont absents du supplément** (131 sur 691 au seuil 100 ; 484 sur 2 265 à 300 ; 1 559 sur 6 644 à 1000). Fichier data/cat03_absents_du_supplement.txt (sha256 a4a5cbc9…d002).
- Doubles contrôles exigés par le plan : (a) chacun des 4 447 triplets est revérifié à part par PARI (somme, pgcd, radicaux, rad < c) ; (b) recherche directe des clés « c a » et « c b » dans le fichier brut du supplément, sans passer par notre filtre : 0 absent retrouvé, 10 103 présents retrouvés ; le fichier a le nombre de lignes et l'empreinte consignés au téléchargement ; (c) **la déclaration de la page de Leyde n'a pas pu être lue** : le serveur répond « 503 » depuis la nuit du 13 au 14 décembre (derniers essais 03:30 et 09:00 Paris).
- Lecture : sur cette lamelle, le supplément est incomplet, d'environ 30 %, sans seuil visible (les absents se répartissent sur toute la tranche de c et sur toutes les tailles de radicaux ; le meilleur absent a une qualité 1,2559 : 2³·5·13⁸ + 17¹⁵ = 3⁸·31·5821²·415343). Cela ne contredit personne tant que la page n'a pas été relue : la préface de la thèse de Palenstijn n'annonce la complétude d'ABC@home que pour c < 10¹⁸, et sous 10¹⁸ notre programme retrouve exactement la table (CAT03B).
- Lot complémentaire de ChatGPT (CAT04N, sa fiche à venir) : au seuil 100, les hits de la tranche avec rad(ac) ≤ 100 ou rad(bc) ≤ 100 et rad(ab) > 100. Recompté par Claude avec un programme à part (Python et PARI, 61 238 candidats) : 904 hits, le même ensemble que le sien. Avec nos 691, cela fait **1 595 hits avec min(rad(ab), rad(ac), rad(bc)) ≤ 100**.
- Écart au plan : le palier 10 000 (131 717 758 candidats, environ cinq heures) a été lancé par le script puis arrêté à la main au bout de quelques secondes, sans lecture. Le calcul de fond s'était aussi interrompu après le palier 300 ; les paliers 1000 et 3000 ont été relancés tels quels.

Paris de Claude : 3 tenus sur 3 (programmes d'accord ; 691 hits à T = 100, entre 500 et 4000 ; meilleure qualité à T = 100 égale à 1,2013, sous 1,5). Les deux paris sur la déclaration de la page de Leyde restent ouverts, la page étant illisible.

**Ce que le test ne dit pas.** Le bloc est une lamelle : rien sur les hits de la tranche avec rad(ab) > 3000, qui sont la grande majorité. « Peut-être neuf » veut dire : absents du supplément de Leyde, rien de plus. Aucune autre table n'a été consultée, et ces triplets sont peut-être connus ailleurs. Les deux programmes sont de la même main.

## Énoncé bordé (archive d'Alpöge)
—

## Réplication
Programmes data/cat03_v01.c (sha256 5e9075d2…) et data/cat03_pari_v01.py (sha256 a6841c46…). Temps sur quatre cœurs à T = 3000 : 37 minutes (C), 18 minutes (PARI). Réplication par un tiers : à faire.
