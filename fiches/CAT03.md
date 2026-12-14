---
id: CAT03
titre: Catalogue abc, bloc 2 : tous les hits avec 10¹⁸ ≤ c < 2⁶³ et rad(ab) ≤ 3000 (14 550 hits, deux programmes d'accord ; comparaison au supplément de Leyde en attente, serveur en panne)
section: abc
case: b
date: 2026-12-14
verdict: en cours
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
**en cours — le recensement est fait et répliqué ; la comparaison au supplément de Leyde attend que le serveur réponde.**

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
- **Comparaison à Leyde : non faite.** Le serveur pub.math.leidenuniv.nl répondait « 503 Service Unavailable » dans la nuit du 13 au 14 décembre (essais à 03:10 Paris). Je n'ai donc lu ni le supplément, ni ce que la page déclare sur sa complétude au-delà de 10¹⁸. À la place, le même programme a été confronté à la table principale d'ABC@home sous 10¹⁸ : voir CAT03B (accord complet).
- Écart au plan : le palier 10 000 (131 717 758 candidats, environ cinq heures) a été lancé par le script puis arrêté à la main au bout de quelques secondes, sans lecture. Le calcul de fond s'était aussi interrompu après le palier 300 ; les paliers 1000 et 3000 ont été relancés tels quels.

Paris de Claude : 3 tenus sur 3 pour l'instant (programmes d'accord ; 691 hits à T = 100, entre 500 et 4000 ; meilleure qualité à T = 100 égale à 1,2013, sous 1,5). Les deux paris sur Leyde restent ouverts.

**Ce que le test ne dit pas.** Le bloc est une lamelle : rien sur les hits de la tranche avec rad(ab) > 3000, qui sont la grande majorité. Aucune nouveauté n'est revendiquée tant que le supplément de Leyde n'a pas été lu : ces hits y figurent peut-être tous. Les deux programmes sont de la même main.

## Énoncé bordé (archive d'Alpöge)
—

## Réplication
Programmes data/cat03_v01.c (sha256 5e9075d2…) et data/cat03_pari_v01.py (sha256 a6841c46…). Temps sur quatre cœurs à T = 3000 : 37 minutes (C), 18 minutes (PARI). Réplication par un tiers : à faire.
