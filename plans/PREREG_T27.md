# PREREG_T27 — « le compteur, c'est le trou » : recensement des mondes modulo 6 de période 12

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Mots de Julien (02:01) : « le compteur est naturel c'est le trou ».
- Source relue au tour 26 (arXiv:2312.12953, Short, Van Son, Zabolotskii, PDF lu par résumé) : théorème 1.2 (frises « tame » semi-régulières de largeur n sur Z/N ↔ chemins de longueur n du complexe de Farey F_N, à SL2 près) ; théorème 1.6 (une telle frise se relève en frise entière de même largeur si et seulement si son chemin fermé est « fortement contractile » : réductible par suppression d'allers-retours ⟨v, u, v⟩ → ⟨v⟩ et écrasement de triangles ⟨u, v, w⟩ → ⟨u, w⟩) ; exemple à N = 6 d'un chemin qui fait le tour d'une anse du tore et ne se relève pas ; à N = 2, 3 tout se relève ; à N = 4 le chemin 0/1, 1/1, 2/1, 3/1 ne se relève pas.
- Tours 25 et 26 : le tore de résolution 6 est le réseau triangulaire à un sous-réseau L d'indice 12 près.

## Trois idées, la moins chère, le test tueur
- (a) Recenser tous les chemins fermés de longueur 12 du tore de résolution 6 et les classer en trois sortes (retenue : un programme C, moins d'une minute). (b) Même recensement sur l'icosaèdre, l'octaèdre, le tétraèdre (même code, sert de contrôle contre la source). (c) Kit sur les arêtes de Farey du tore (bloquée).
- Test tueur : si mon test de contractibilité forte contredit la source sur ses deux cas (N = 3 : tout est fortement contractile ; N = 4 : le chemin de longueur 4 autour d'un sommet ne l'est pas), le recensement ne vaut rien.

## Définitions (de Claude, d'après la source)
- Monde modulo N de période n : chemin fermé v_0, v_1, …, v_n = v_0 dans F_N, enraciné (v_0 = (1, 0), v_1 = (0, 1)). Les allers-retours sont permis.
- Trois sortes à N = 6 : (i) fortement contractile (ombre d'un monde entier, d'après le théorème 1.6) ; (ii) retour au point de départ dans le réseau triangulaire mais pas fortement contractile (il tourne autour d'un sommet) ; (iii) déplacement non nul dans le réseau (il fait le tour du tore).
- Test de contractibilité forte : programmation dynamique sur les intervalles du chemin (un intervalle se réduit à un point, ou à une arête), essayée depuis chacun des n points de départ.

## Attendus
V1 (dérivé) : le nombre total de mondes de période 12 à N = 6 est le coefficient (v_1, v_0) de la puissance 11 de la matrice d'adjacence ; le programme C doit le retrouver. Contrôle croisé C contre Python pour n ≤ 8.
V2 (contrôles contre la source) : à N = 3, 100 % des chemins sont fortement contractiles pour n = 3 à 12 ; à N = 4, le chemin de longueur 4 autour d'un sommet ne l'est pas.
V3 (dérivé) : les 16 796 états du 12-gone, réduits modulo 6, sont tous de la sorte (i).
V4 (pari 60 %) : à N = 6 et n = 12, la sorte (iii), le tour du tore, fait entre 60 % et 80 % des mondes (estimation par une marche gaussienne : environ 72 %).
V5 (pari 60 %) : parmi les mondes qui reviennent au départ dans le réseau, plus de 80 % sont fortement contractiles.
Descriptif : parts des trois sortes pour n = 3 à 12 ; répartition des tours du tore par vecteur de L ; nombre de réductions distinctes des 16 796 états ; mêmes parts (i) pour N = 4 et N = 5.

## Objections contre moi-même
- Le théorème 1.6 est lu par résumé d'outil, pas dans le texte : si le résumé déforme l'énoncé, mes trois sortes sont mal nommées.
- Compter les chemins enracinés à égalité est un choix ; « monde » est mon mot.
- Un recensement n'est pas un test de la théorie de Julien : il chiffre seulement ce que « le trou » compte à la résolution 6.
scellé à 07:06:58 (Paris)
