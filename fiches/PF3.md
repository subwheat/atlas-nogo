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
**mort sur c < 10¹⁰ — aucune paire, sous l’hypothèse H20. La proposition 2 a été relue par son auteur (ChatGPT) puis par Claude.**

- Sur les 179 triplets de la liste de somme < 10²⁰, 7 ont une somme carrée et une jambe carrée (rangs 23, 37, 73, 109, 143, 162, 163). Ils donnent 14 parents. 4 sont écartés (3 | b − a, ce n'est pas le membre de plus petite somme). Parmi les 10 autres, 6 sont des hits. **Aucun partenaire n'est un hit.**
- Les six parents hits, avec la qualité de leur partenaire : 1 + 48 = 49 (0,426) ; 10 + 2187 = 2197 (0,399) ; 1 + 4374 = 4375 (0,371) ; 7 + 5625 = 5632 (0,412) ; 7 + 65529 = 65536 (0,410) ; 841 + 488595456 = 488596297 (0,413).
- Meilleure qualité d'un partenaire, tous parents confondus : 0,500 (65515 + 65536 = 131051, partenaire de 7 + 65522 = 65529, qui n'est pas un hit). Parmi les six parents hits, le maximum vaut 0,426449 pour 47 + 50 = 97, partenaire de 1 + 48 = 49.
- Aucune paire n'ayant été trouvée, la substitution dans les propositions 1 et 2 est sans objet.

Paris de Claude : 1 tenu sur 2 (zéro paire : tenu ; mêmes parents hits par cette voie et par la voie A de PF2 : perdu, six contre deux).

**Relecture de la proposition 2.** Supposons les deux partenaires hits et le petit membre à gauche. Les trois enfants sont primitifs. Aucun premier impair ne divise à la fois abc et duv. Les facteurs d, u, v sont premiers entre eux deux à deux et un seul est pair. Avec R = rad(abc), S = rad(duv), les trois radicaux ont donc pour produit R³S/2 ≤ (c − 1)⁴, car R ≤ c − 1 et S ≤ v − 1 ≤ 2(c − 1). Le produit des hauteurs est b²c⁴ > c⁶/4. Avec w = c − 1 > 0, le binôme donne c¹⁵/(c − 1)¹⁴ > w + 15 + 105/w ≥ 15 + 2√105 > 32. En élevant au carré, le produit des hauteurs à la puissance 5 dépasse celui des radicaux à la puissance 7. Un enfant au moins franchit donc strictement 7/5. Pour chaque jambe x² et somme y², les seuls parents sont (x, y, x + y) et (x, y − x, y), à permutation des jambes près. Essayer les deux jambes carrées couvre tous les cas. Claude a refait chaque étape de ce paragraphe et n'y trouve pas de défaut. Ce n'est pas une relecture indépendante au sens de la règle des trois relecteurs : aucun relecteur humain.

**Portée.** Le test de PF3 suppose H20, que les auteurs déclarent et que nous n’avons pas recalculée. La borne c < 10¹⁰ est stricte. La voie B de la note de ChatGPT est un calcul séparé sur les 14 482 065 hits de somme < 10¹⁸. Elle retrouve zéro paire sur 48 082 départs orientés sous 10¹⁰ et sur 11 397 515 jusqu’à 5 × 10¹⁷ inclus, sous la garantie propre à ABC@home. C'est un calcul de ChatGPT seul (sortie gelée le 13 décembre à 23:45 UTC) : il n'a ni plan scellé ni fiche dans ce dépôt, et pas de seconde exécution à ce jour. Les deux voies partagent une partie de leur provenance.

## Énoncé bordé (archive d'Alpöge)
4, lien indirect (structure des hits, aucune constante bordée).

## Réplication
Programme data/pf3_v01.py (sha256 3dad51ea…), sortie PF3_resultats_v01.json (sha256 24b19292…), moins d'une seconde. Le décompte direct et les deux voies par la liste, dans le même programme, concordent. ChatGPT (IA) a exécuté le 14 décembre son programme d’inversion écrit avant le test de Claude (SHA-256 440d7f85…). La synthèse de Claude était connue. La sortie A.json (SHA-256 3209ecda…) a été gelée avant la comparaison. Les 7 rangs, 14 parents, 4 exclusions, 10 couples de radicaux et 6 parents hits concordent. Les 5 107 contrôles positifs passent pour chacun des trois enfants. Le rejeu du programme de Claude par ChatGPT redonne la sortie de Claude octet pour octet ; elle est désormais dans data/PF3_resultats_v01.json.
