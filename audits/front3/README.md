# Front 3 : audit du préprint spectral d'OpenAI, et une application sous [S]

Déposé le 20 décembre 2026.

English: [README.en.md](README.en.md). Le certificat et la note v1.1 ont aussi une traduction anglaise (`.en`). Les textes français sont les originaux.

## Ce que contient ce dossier

- `audit/` : le certificat de clôture du Front 3 (18 décembre 2026) et son rapport d'intégrité.
- `papier/v1.1/` : la note « Lucas et hauteurs spectrales », 9 pages, avec son statut écrit en page 1.
- `papier/v1.0/` : la version du 18 décembre telle qu'elle a été scellée, avec ses scripts de contrôle et les deux feuilles de relecture.

## Le préprint audité

[S] OpenAI, *Absolute spectral height inequalities on the projective line*, 14 décembre 2026, 207 p., dépôt `openai/math`. SHA-256 du PDF : `ceb103a5340739235684658f612f1eeebae88ffa1ba492c72710cf0fd58598b1`. Le PDF n'est pas recopié ici.

L'audit suit aussi la chaîne dont [S] dépend : [42], [40], [39], [38] et [OGeometry] (titres et empreintes dans le certificat, § 2).

## Verdict de l'audit

« Validé sous boîtes noires identifiées », sans constat bloquant, sans circularité, et sans que ERH, RH ou GRH entrent comme hypothèses dans les preuves.

## Ce que l'audit ne dit pas

Cet audit n'est pas une validation de [S]. Ses limites :

- Il a été mené par des modèles de langage. Aucun relecteur humain n'est nommé.
- Il n'y a pas de formalisation en Lean.
- La couverture mot pour mot est inégale : 100 % de [40], 99,99 % de [42], 86 % de [S] (99,87 % des §§ 5 à 10), 53 % de [39], 2 % de [38].
- Les §§ 1 à 4 de [S] ne sont audités que par extraits. C'est là que se trouvent le théorème 3.3 et le corollaire 3.5, dont la note du dossier `papier/` se sert.
- 97 blocs et 2 178 calculs C++ de [42] sont admis sur leurs journaux, sans être relancés.
- 13 scripts des premiers lots n'étaient plus sur disque à la clôture.
- La seconde passe, adverse, ne porte que sur 4 nœuds.
- Les 43 rapports de lot ne sont pas dans ce dossier. Le certificat en donne les empreintes.

## Pourquoi demander plus

Le théorème 2.1 de [S] est très fort. D'après notre note d'audit du 15 décembre, pris avec des marques signées, il entraînerait l'hypothèse de Riemann pour les fonctions L des caractères quadratiques. C'est une conséquence, pas une hypothèse de [S]. Un maillon de cette déduction (un calcul p-adique) n'a pas été certifié séparément. [S] cite d'ailleurs [43], un préprint d'OpenAI sur l'hypothèse de Riemann étendue.

Un énoncé de cette force appelle une vérification bien plus lourde que la nôtre : relecture par des spécialistes, ou formalisation.

## La note « Lucas et hauteurs spectrales »

Statut : **sous [S], audité au Front 3 (certificat joint)**. Tous ses résultats sont conditionnels à [S]. Elle est postérieure à l'audit, elle n'a pas été relue de façon indépendante et elle n'est pas formalisée.

Seule la constante du rang 8 (page 7) et les contrôles finis ne dépendent pas de [S]. On les rejoue ainsi, dans `papier/v1.0/` :

    sha256sum -c SHA256.txt
    python3 -B verifier_spectral.py > nouveau.txt
    diff -u Controles.txt nouveau.txt

Rejoué le 20 décembre 2026 : sortie identique.

## Auteur et licence

Julien Tournier, chercheur indépendant, France. ORCID 0009-0004-6298-7303.

Textes : CC BY 4.0. Code : MIT. Le préprint [S] appartient à ses auteurs.
