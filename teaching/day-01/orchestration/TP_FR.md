# Fiche apprenant — Observer avant d'orchestrer (S39)
[DRAFT] 13:45–13:50. Sur votre VM de formation, après les TP Docker du matin. Objectif : relever l'état réel avant de définir l'état souhaité. Aucune modification.
```bash
docker ps --filter label=training.cloudshop=true \
  --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}'
```
docker ps liste les conteneurs en cours d'exécution. --filter sélectionne les conteneurs portant le label du laboratoire ; --format affiche le nom, l'image et le statut.
Si permission refusée, prévenir le formateur. Si aucun résultat ou résultat inattendu, noter l'observation, ne pas recréer de conteneur. Ne pas arrêter le registre ni les conteneurs du matin.
### À compléter
- Nom(s) de conteneur(s) du service Commandes : …
- Version(s) de l'image utilisée : …
- Nombre d'instances Commandes actives : …
- Si l'objectif est de trois instances conformes à cette version, quelle est la différence avec l'état observé ?
- Citer une tâche supplémentaire si ces instances doivent être placées sur plusieurs nœuds.
Utiliser le nombre effectivement observé, non le nombre de toutes les lignes. Comparer avec un voisin, puis attendre la correction. Garder la VM telle quelle pour la création du cluster.

