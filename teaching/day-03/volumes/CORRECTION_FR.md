# Correction privée — J3-AM-02
[DRAFT] Attendus, pas résultats observés de ce parcours.
- S166 : PVC demande namespacée, PV objet cluster représentant stockage, binding entre eux ; Pod références claim, volumeMount chemin conteneur. Statique ou dynamique.
- S167 : local-path/rancher.io/local-path, WaitForFirstConsumer retarde liaison/provisionnement jusqu'à consommateur, topologie, Pending sans Pod normal ici. Ne pas fixer nodeName. Après Pod, délai anormal = diagnostic.
- S168 : RWO un nœud en lecture-écriture, pas nécessairement un Pod ; local-path pas quota/réservation garantie ni HA/replication ; 1Gi demandé ; Delete risque suppression PV/data après suppression du claim, Retain gestion manuelle ; ni backup. Même VM pour trois nodes.
- S169 : gate réel J3-AM-01/J2, cache tags/amd64, zéro PV/PVC, namespace nouveau, confirmation, UID namespace et PVC, phase Pending sans volumeName et aucun PV. 
- S170 : Deployment volumes 1 replica/Recreate, sélecteur dédié, image Catalogue1.0 Never runtime sleep sans serveur ni Service, nonroot10001/fsGroup, readiness test -w, token false, no escalation/drop ALL. Deux volumes/mounts : data-volumes→/data et emptyDir→/temporaire. UID Deployment. 
- S171 : PVC/PV Bound, claimRef exact UID/namespace/nom, SC local-path/RWO/1Gi/Delete, support local/affinité, Pod Ready avec owner RS et Deployment, mêmes labels/montages/image. BOUND_BEFORE contient noms/UIDs et affinité/placement réels, ne pas imposer le nœud illustré.
- S172 : FILES_WRITE deux chaînes égales au marqueur généré, état avant inchangé ; preuve écriture avant suppression. Pas de fichier préexistant ni écrasement. 
- S173 : après relecture des deux fichiers, accord et UID/nom contrôlés, une suppression normale du Pod de test uniquement. Tentative journalisée avant requête ; contrôle/delete par nom non atomique, VM exclusive. Pas de second delete ni force.
- S174 : nom et UID Pod différents, mêmes namespace, PVC/PV nom et UID, Deployment/RS/génération, node et affinité ; FILES_AFTER = marqueur original et EMPTYDIR_ABSENT. Aucune écriture depuis remplacement. PERSISTENCE_FILES_MATCH seulement si toutes preuves conformes. Test de remplacement sur même node, non panne node/VM, non backup/migration/HA. 
- S175 : final contrôle J2 structurel et état/fichiers, J3_AM02_OBJECTS_FILES_MATCH ; conserver namespace cloudshop-volumes, Deployment/Pod, PVC/PV et marqueur/VSESSION. Pas de nouvelle requête métier ; preuve fonctionnelle J2 historique distincte. Prévoir J3-AM-03 namespace cloudshop-storage séparé et vérifier précisément ce volume conservé. Ne plus utiliser garde zéro PV/PVC.
## Diagnostic et retour ciblé
| Symptôme | Conduite |
|---|---|
| Garde/collision/cache/SESSION KO | STOP avant mutation ; lire état réel et vérifier sources/cache, pas de baseline reconstruite |
| Pending sans consommateur | comportement attendu ; après Pod inspecter kubectl describe pvc data-volumes -n cloudshop-volumes, describe Pod réel, events et provisioner |
| Pod Pending ou permissions/ helper image | lire events/logs ciblés sans secret, vérifier image/UID/fsGroup/mounts/affinité ; pas chmod global, pas changement SC/force/pull aveugle |
| Création ou écriture partielle | conserver UID enregistrés et sortie, état réel et données, aucune relance ou écrasement |
| Delete refusé/timeout | garder delete-attempt, examiner Pod UID et RS, aucune deuxième suppression ; ne pas déclarer remplacement si preuve absente |
| Nouveau Pod mauvais UID/PV/node ou fichier manquant | conserver before/after et erreurs, aucun write correctif ; classer PARTIAL/FAIL selon constat |
| Base J2 diffère ou temps insuffisant | STOP avant mutation suivante, diagnostic et plan formateur ; pas reset ni suppression de volume |
Aucun nettoyage nominal ; si récupération nécessaire, décision séparée sur objets exacts/UID avec protection des données, pas de suppression automatique de namespace/PVC/PV. Si l'expérience ne peut pas être menée, expliquer ADV01 comme preuve historique distincte, pas résultat actuel. Relever temps et consommation réels ; les durées des commandes ne mesurent pas disponibilité. 

[C04d] Vérifier mktemp et SESSION avant claim. Pending dépend du mode WaitForFirstConsumer, pas d'un état universel. Preuve après suppression unique : nouvel UID, même claim/PV/affinité et marker, absence fichier emptyDir. Pas de preuve backup ou panne node/VM ; aucun delete PVC/PV. UID lu avant delete n'est pas précondition atomique.
