# PREREG_T27bis — le théorème lu dans le texte, et deux contrôles de plus pour le tour 27

Rédigé par Claude, 2026-12-10, avant tout calcul. ÉCART DÉCLARÉ : Mac injoignable, ni objections ni réplication de Grok.

## Origine
- Limite du tour 27 : le théorème 1.6 d'arXiv:2312.12953 n'était lu que par résumé d'outil.
- Fait à 07:19 à 07:20 : texte extrait de la version 3 (29 mars 2025), pages 1, 4, 5, 7, 10 à 13, 21, 37 à 41, rendu par l'outil alphaXiv (pages brutes, pas un résumé), lu par Claude.
- Ce que le texte dit (mes mots, à partir de ma lecture) :
  - Complexe de Farey F_N : sommets = paires unimodulaires de Z/N au signe près ; arête si ad − bc = ±1 ; faces = triangles. F_2 à F_6 : triangle, tétraèdre, octaèdre, icosaèdre, triangulation du tore hexagonal (page 5).
  - Théorème 1.2 (page 10) : chemins de longueur n entre sommets équivalents de F_N, à SL2 près ↔ frises « tame » semi-régulières de largeur n.
  - « Fortement contractile » (page 12) : réductible à un point par (E1) ⟨v, u, v⟩ → ⟨v⟩ et (E2) ⟨u, v, w⟩ → ⟨u, w⟩ avec u, v, w deux à deux adjacents. Le texte précise que ce n'est PAS « homotope à zéro » : on ne peut qu'enlever des arêtes.
  - Théorème 1.6 (page 13) : une frise tame semi-régulière sur Z/N se relève en frise tame entière de même largeur si et seulement si tout chemin correspondant est fermé et fortement contractile.
  - Preuve (pages 39 à 41) : lemme 12.7 (tout chemin fermé de F_Z est fortement contractile), 12.8 (son image dans F_N l'est donc), 12.9 (réciproque : un chemin fermé fortement contractile de F_N se relève en chemin fermé de F_Z), 12.10 (chemin fermé ⟺ avant-dernière ligne toute en 1 ou toute en −1).
  - Exemples : Z/2 et Z/3, tout se relève ; Z/4, le chemin 0/1, 1/1, 2/1, 3/1, 0/1 n'est pas fortement contractile ; Z/6, la frise de quiddité 2, 4, 2, 4 (largeur 4) a un chemin qui fait une fois le tour de l'anse du tore et ne se relève pas (figure 1.10) ; Z/5, la frise de la figure 1.8 correspond au chemin 2/0, 2/3, 1/2, 0/1, 4/0 entre sommets équivalents mais différents (figure 1.9) et ne se relève pas ; dans F_6 il existe un chemin homotope à zéro et non fortement contractile (figure 1.11).
- Conséquences pour le tour 27, vues à la lecture, avant calcul :
  - mon usage du théorème est conforme au texte ;
  - mon test essaie les n points de départ ; le texte travaille à point de départ fixé. Les deux reviennent au même : la propriété « se relève » ne dépend pas du point de départ (argument de Claude à partir des lemmes 12.8 et 12.9, pas un énoncé du texte) ;
  - à N = 4 et N = 6 les seules unités sont ±1 : tous les chemins entre sommets équivalents sont fermés, le recensement y est complet. À N = 5 il manque les chemins qui finissent à l'antipode (déjà écrit en limite).

## Contrôles
W1 (contre le texte) : à N = 6, le chemin de quiddité (2, 4, 2, 4), longueur 4, doit être fermé, de déplacement non nul dans le réseau (sorte iii, tour du tore) et non fortement contractile pour mon test. Sinon : mon programme ou ma lecture est faux.
W2 (contre le texte) : à N = 5, le chemin 2/0, 2/3, 1/2, 0/1, 4/0 a ses quatre arêtes valides, et son arrivée est l'antipode de son départ (2 fois le départ), pas le départ.
W3 (seconde méthode pour la sorte i, indépendante de mon test) : pour n = 3 à 8, je liste par force brute les chemins fermés de F_Z de longueur n dont les entrées libres c_1, …, c_(n−2) sont dans [−B, B], et je les réduis modulo 6. D'après le lemme 12.8 (sens facile), ces réductions sont toutes des ombres.
  - ÉCHEC si une de ces réductions n'est pas dans ma sorte (i) : mon test rejetterait une ombre vraie.
  - EXACT à la période n si, pour un B, l'ensemble des réductions est égal à ma sorte (i) : alors mon test n'accepte rien à tort à cette période.
  - NON CONCLUANT si l'inclusion reste stricte pour tous les B essayés (B = 6, 9, 12).
  - Les effectifs de ma sorte (i), recomptés par ce nouveau programme à partir des quiddités, doivent redonner ceux du tour 27 : 2, 15, 60, 338, 1 666, 8 991 (n = 3 à 8).
W4 (descriptif) : les 2 chemins de la sorte (ii) à n = 6 sont-ils les deux hexagones autour d'un sommet ?

## Paris
- W3 : égalité pour tout n de 3 à 8 avec B = 12 (pari 70 %) ; déjà avec B = 6 (pari 55 %).
- W4 : oui (pari 85 %).

## Objections contre moi-même
- W3 ne contrôle que n ≤ 8 ; la période 12 du tour 27 reste portée par le même code, non par une seconde méthode.
- La force brute bornée peut manquer des relèvements à grandes entrées : une inclusion stricte ne réfute rien.
scellé à 07:20:58 (Paris)
