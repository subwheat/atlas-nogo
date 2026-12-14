---
id: PF3
titre: Un hit abc et son partenaire de Farey peuvent-ils être tous deux des hits pour une plus petite somme < 10¹⁰ ? (aucune paire, si la liste de de Smit est complète jusqu'à vingt chiffres)
section: abc
case: b
date: 2026-12-14
verdict: mort
enonce: 4 (indirect)
---

## Question
Suite de FA49 et de PF2. C'est le test A de la note de ChatGPT « Deux partenaires imposent un enfant fort » (13 décembre 2026). Sa proposition 2 : si t = (a, b, c) et son partenaire F(t) = (d, u, v), d = b − a, u = a + c, v = b + c, sont deux hits, l'un des trois enfants par différences de carrés (a², cd, b²), (a², bu, c²), (b², av, c²) a une qualité > 7/5. Leurs sommes sont au plus c². Si la liste des triplets de qualité > 1,4 est complète jusqu'à vingt chiffres, toute paire de plus petite somme c < 10¹⁰ y laisse donc un enfant. Existe-t-il une telle paire ?

## Plan scellé
- Fichier : plans/PREREG_PF3.md
- Empreinte SHA-256 : d6f27129c715fe3f71593702f90ab4d0b34d9c18ec4a7543221f6cbe8829309e
- Scellé le 14 décembre 2026 à 00:31 (Paris) sous le nom PREREG_FA54.md (commit 8a8af3c, branche claude/fa53-farey-enfant-degre-2), avant l'ouverture de la liste. Là où le plan écrit PREREG_FA53.md, lire le plan de PF2 : même fichier, même empreinte.
- Propositions et protocole : ChatGPT (IA). Plan et programme : Claude (fil « espace de Cantor »), sans avoir vu les programmes de ChatGPT.
- Liste et programmes figés et poussés avant l'exécution (commit 7446522, 14 décembre, 01:08).

## Données
- data/desmit_q14_241.txt : les 241 triplets de la table « The 241 known triples with q>1.4 » de B. de Smit (dernière mise à jour affichée : 2 mars 2019), décodés par data/pf3_liste_v01.py depuis une capture HTML du 19 mai 2026 (sha256 bd87bee7e43747f9c09a5e0c64f52f54d5918fd03bcdf52b329c217e0aac7319). Une seconde copie de la page (NumberDB) donne la même liste. La transcription de ChatGPT, faite de son côté, coïncide sur les 241 lignes.
- Écart au plan : il prévoyait une copie prise sur le site. Le serveur de Leyde répondait « 503 » dans la nuit du 13 au 14 décembre. Julien a fourni la capture archivée, récupérée par ChatGPT.
- Validation : 241 lignes, a + b = c, pgcd 1, qualité recalculée à 10⁻⁴ de l'affichée, rangs contigus. Ligne 80, le facteur noté BIG vaut 2 489 197 589 (premier). Ligne 241, la qualité affichée 1,4000 vaut 1,40004. 179 sommes < 10²⁰, 160 < 10¹⁸.
- Complétude (hypothèse H20). La page de de Smit écrit, à propos d'un calcul de Jeroen Demeyer de juin 2007 : « the list of good triples up to 20 digits is now complete ». La thèse de Palenstijn (Radicals in Arithmetic, 2014, p. 94) rapporte le même calcul : tous les triplets de qualité au moins 1,4 avec c ≤ 2⁶⁷ ≈ 1,4·10²⁰. Thèse lue par extraction automatique.

## Témoin
1. Contrôle positif : les 5 107 hits de V51 avec 3 ∤ b − a sont tous retrouvés depuis leurs trois enfants par différences de carrés.
2. Concordance : aucune paire pour c ≤ 10⁶ (FA49) ; mêmes paires (aucune) que le décompte direct jusqu'à 3·10⁷ et que la voie A de PF2 jusqu'à 5·10⁸.
3. Liste validée ligne à ligne.

## Verdict
**mort sur c < 10¹⁰ — aucune paire, sous l'hypothèse H20 et sous réserve de relecture de la proposition 2.**

- Sur les 179 triplets de la liste de somme < 10²⁰, 7 ont une somme carrée et une jambe carrée (rangs 23, 37, 73, 109, 143, 162, 163). Ils donnent 14 parents. 4 sont écartés (3 | b − a, ce n'est pas le membre de plus petite somme). Parmi les 10 autres, 6 sont des hits. **Aucun partenaire n'est un hit.**
- Les six parents hits, avec la qualité de leur partenaire : 1 + 48 = 49 (0,426) ; 10 + 2187 = 2197 (0,399) ; 1 + 4374 = 4375 (0,371) ; 7 + 5625 = 5632 (0,412) ; 7 + 65529 = 65536 (0,410) ; 841 + 488595456 = 488596297 (0,413).
- Meilleure qualité d'un partenaire, tous parents confondus : 0,500 (65515 + 65536 = 131051, partenaire de 7 + 65522 = 65529, qui n'est pas un hit).
- Aucune paire n'ayant été trouvée, la substitution dans les propositions 1 et 2 est sans objet.

Paris de Claude : 1 tenu sur 2 (zéro paire : tenu ; mêmes parents hits par cette voie et par la voie A de PF2 : perdu, six contre deux).

**Ce que le test ne dit pas.** Rien au-delà de 10¹⁰. La complétude de la liste jusqu'à vingt chiffres est déclarée par ses auteurs, pas vérifiée ici. Les preuves de la note de ChatGPT n'ont pas été relues ligne à ligne : seuls les contrôles algébriques du plan ont été faits (114 094 triplets jusqu'à c = 1000, 200 triplets au hasard jusqu'à 10¹⁰). Le test B de la note (table complète d'ABC@home, jusqu'à 5·10¹⁷) n'est pas exécuté.

## Énoncé bordé (archive d'Alpöge)
4, lien indirect (structure des hits, aucune constante bordée).

## Réplication
Programme data/pf3_v01.py (sha256 3dad51ea…), sortie PF3_resultats_v01.json (sha256 24b19292…), moins d'une seconde. Le décompte direct et les deux voies par la liste, dans le même programme, concordent. Seconde exécution indépendante : à faire (programmes de ChatGPT, annoncés prêts et non exécutés au 14 décembre, 01:06).
