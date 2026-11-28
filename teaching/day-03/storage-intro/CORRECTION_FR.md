# Correction privée — J3-AM-01
[DRAFT] Attendus, pas résultats actuels.
- S163 : le nombre de Pods Ready ne prouve ni disponibilité métier continue ni conservation des fichiers. Les exercices précédents restent distincts des nouvelles preuves ; DB future séparée de CloudShop.
- S164 : couche modifiable conteneur non mécanisme de persistance après remplacement ; emptyDir lié au Pod, contenu conservé lors d'un crash/restart du conteneur dans le même Pod, supprimé quand le Pod est retiré ; un nouveau Pod a un emptyDir neuf. Le volume persistant accessible via même PVC peut conserver le fichier après remplacement, sous conditions d'existence/accessibilité ; ne pas assimiler à sauvegarde, réplication, HA ou partage simultané. Delete peut supprimer le volume et son stockage associé après suppression du claim. Les trois nœuds k3d sont sur une VM. ADV01 historique même PV et node, UID différent, marker PVC présent et emptyDir absent ; pas preuve du TP à venir.
- S165 : SESSION GitOps réelle, garde J2 structurelle et identités (strict même snapshot) conformes, pas de changement de ressources. Attendu scénario neuf stockage : local-path default, rancher.io/local-path, WaitForFirstConsumer, Delete, aucun PV/PVC, namespaces cloudshop-storage/cloudshop-db absents, provisioner 1/1 et génération observée. Le script ne vérifie pas toutes les classes ni la capacité garantie, ne prouve pas création ou écriture. free/df valeurs réelles non préremplies ; pas somme des trois nodes.
## Diagnostic
| Écart | Conduite |
|---|---|
| SESSION absente ou état J2 différent | retrouver chemin réel, comparer UID/restarts/état ; documenter changement nocturne, ne pas fabriquer baseline ; diagnostic avant mutation |
| StorageClass différente ou provisioner indisponible | get/describe ciblés et events/logs pertinents sans secrets ; ne pas installer un autre provisioner ou changer default |
| PV/PVC ou namespace déjà présent | conserver et identifier propriétaire, données et origine ; ne rien supprimer ; accord/plan séparé avant suite |
| RAM/disque préoccupants ou temps dépassé | relever mesures, ne pas poursuivre nouvelle charge avant diagnostic ; revoir timing PREP/CLASS en répétition |
Si inventaire conforme, J3_STORAGE_INVENTORY_MATCH seulement ; preuve de préconditions, non PASS persistance. Aucune réparation automatique.

[C04d] Contrôle kubeconfig/guard avant API, SESSION GitOps originale. Un écart UID/restarts nocturne doit être diagnostiqué même si légitime. Aucune baseline fabriquée. Inventaire 0 PV/PVC attendu au début seulement, pas règle universelle ; vérifier helper local-path, espace DockerRootDir et seuils cumulés avant mutation. Structure logging requise, verdict transport distinct.
