# ATLAS · Lucas et hauteurs spectrales · 18 décembre 2026

Nouvelle note de recherche v1.0, après le gel de la V2.6. Aucune modification du manuscrit gelé. Les preuves proposées reposent sur des résultats énoncés dans [S]. Les calculs finis testent l'arithmétique. La preuve du préprint et la nouvelle application ont des périmètres différents.

## Lecture et contrôle

- Pages 1 à 7. Le corollaire 3.5 de [S] suffit. Le résultat essentiel est (1), une somme de maxima sur les directions, uniforme en n. Les conséquences sont le comptage des grands carrés au rang 8, la moyenne par rang et la sommation sur une fenêtre croissante. Les calculs de la page 7 établissent aussi l'encadrement de la série C8 indépendamment de [S].
- Pages 8 et 9. Variante reposant sur le théorème 3.3 et la séparation (2.7) de [S]. Le contrôle de (4) est distinct de celui de (1). À chaque puissance la fenêtre agrandie concerne le poids tronqué à partir de cette puissance.
- Les relectures internes ciblées des pages 1 à 7 et de l'argument de la page 8 n'ont relevé aucune objection bloquante. Les précisions sur les cartes, l'anneau quotient et les normalisations ont été incorporées. La dernière page est une conséquence ajoutée après ces contrôles. Aucune validation indépendante externe ou Lean de cette note n'est revendiquée.
- Pour une relecture aveugle, transmettre d'abord uniquement la feuille A et [S]. Attendre la sauvegarde du premier retour avant de transmettre la feuille B et la note. Les deux feuilles sont incluses ici pour l'organisateur.
- La somme observée au-delà de la fenêtre en rang reste ouverte. La conjecture abc et la convergence pour une ligne individuelle ne sont pas déduites.

## Sources

[S] OpenAI, [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/blob/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf), 14 décembre 2026, 207 p. PDF de référence SHA-256
`ceb103a5340739235684658f612f1eeebae88ffa1ba492c72710cf0fd58598b1`. Le PDF de référence est externe à l'archive.

[7] ATLAS, Le rang 7 sur la fibre 7 de Lucas, V2.6, pp. 2 et 12, source SHA-256
`8787ea4b94dc05534fbb25614f3b5e5ed00d5800658de49b7bc52edea5a2bc19`. Les deux modules de contrôle repris de cette version sont inchangés.

## Rejeu

Avec Python 3.9 ou plus récent, sans paquet supplémentaire. Le test par PGCD pour les 78 494 premiers utilise des entiers Python et peut prendre une minute. La vérification des empreintes précède toute recompilation. Les métadonnées du PDF peuvent changer.

```sh
shasum -a 256 -c SHA256.txt
python3 -B verifier_spectral.py > nouveau.txt
diff -u Controles.txt nouveau.txt
mkdir -p compilation
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=compilation ATLAS_Lucas_Spectral_v1.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=compilation ATLAS_Lucas_Spectral_v1.tex
```
