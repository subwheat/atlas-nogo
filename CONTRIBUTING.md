# Contribuer à l'atlas

Une contribution = une pull request qui ajoute une fiche (ou corrige un verdict).

Obligatoire :
1. **Plan scellé avant le calcul.** Déposez le plan dans `plans/PREREG_<ID>.md` : question, données, témoin, statistique, seuils de verdict (vivant / indéterminé / mort) écrits avant tout résultat. Donnez son SHA-256 et, si possible, une trace datée (commit, dépôt public) antérieure au calcul.
2. **Témoin.** Un témoin ou un modèle nul qui pourrait tuer l'idée.
3. **Réplication.** Une seconde exécution indépendante (autre personne, autre code ou autre modèle), qui concorde ou dont l'écart est expliqué.
4. **Énoncé bordé.** Le numéro de l'énoncé de l'archive d'Alpöge concerné, ou « — ».
5. Lancez `python3 tools/build_site.py` : il refuse une empreinte fausse.

Un verdict « mort » ne dit que ce que le plan pouvait voir. Écrivez la portée exacte (taille d'effet détectable, domaine).
