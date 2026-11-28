# Correction privée — J3-AM-03
[DRAFT] Attendus, pas constatés dans le parcours actuel.
S176 : StatefulSet crée des Pods avec ordinal et identité réseau/stockage stables ; remplacement = nouvel UID, IP éventuellement nouvelle ; OrderedReady pour création initiale, pas séparation des nodes. Deployment/RS avec noms générés. S177 : headless clusterIP None sans VIP, EndpointSlices/DNS du cluster vers IP de Pods ; serviceName et FQDN exact par ordinal, DNS peut être en cache, pas garantie de disponibilité. S178 : data-stockage-0 et data-stockage-1, deux PVC/PV distincts, /data propre à chaque Pod. Retain du StatefulSet ≠ reclaim Delete du PV ; pas suppression PVC. RWO un node, 1Gi demandé pas quota, pas HA/replication/failover.
| Phase | Critères attendus |
|---|---|
| S179 create | garde J2, volume J3-AM02 et fichier inchangés, inventaire un couple connu, classe/provisioner/cache ; namespaces storage/db absents ; UID namespace, Service, StatefulSet enregistrés séparément |
| S180 bound | STATEFUL_BEFORE, 2/2 Ready, ordinal/hostname/subdomain/owner, même revision courante/update ; 2 PVC et PV Bound distincts, exact claimRef, RWO/local-path/1Gi/Delete, affinité ; Service headless et deux endpoints IPv4 Ready exacts ; inventaire total 3 couples par UID et ancien volume conservé |
| S181 write | 2 FILE avec marqueurs distincts UUID par ordinal, absence fichiers avant écriture ; 2 DNS_HTTP depuis l'autre Pod, FQDN exact, IP actuelle, HTTP200, marqueur propre à cible ; written.json seulement si toutes preuves |
| S182 replace | fichiers relus, ancienne preuve vérifiée, confirmation et contrôle cible, delete-attempt UID, suppression normale unique de stockage-0 ; pas de force |
| S183 final | même nom stockage-0, UID différent, mêmes PVC/PV nom/UID/node/affinité ; stockage-1 inchangé y compris IP et restarts, UID/génération/revision STS/Service inchangés ; fichiers et DNS_HTTP avant/après identiques par ordinal, IP DNS correspond à la nouvelle IP observée, volume précédent et base inchangés ; STATEFUL_IDENTITY_FILES_DNS_MATCH |
IP de 0 peut être identique ; ne pas exiger une nouvelle IP. Pas de mesure de continuité, pas preuve de réplication de données, ni migration PV ou HA. 3 PVC/PV 1Gi conservés et 3Gi demandés non réservés. 
## Diagnostic
| Écart | Conduite |
|---|---|
| Garde / sessions / inventaire | STOP ; comparer preuves et UID, ne pas reconstruire baseline ni effacer PVC |
| 0 Pending / 1 absent | OrderedReady peut attendre 0 ; inspecter describe Pod/PVC, events et provisioner, image helper/cache, fsGroup et espace ; pas chmod global |
| DNS / HTTP | comparer endpoint hostname/UID/IP, serviceName, cluster domain, CoreDNS, readiness et cache ; lire à nouveau uniquement sur décision du formateur, ne pas relancer write/delete/final aveuglément |
| write partiel / delete timeout | garder journal, identités et fichier, ne pas écrire à nouveau ni supprimer un autre Pod |
| autre Pod ou ancien volume changé | STOP et diagnostic ; ne pas annoncer réussite, aucun reset |
Si temps insuffisant, conserver état réel, enseigner avec ADV01 historique (un seul replica) explicitement étiqueté, aucun PASS nouveau. Aucun cleanup nominal ; retour ciblé seulement sur décision séparée et protection des données. Relever temps et consommation réelle, ne pas assimiler durée à downtime. 

[C04d] SSESSION privée réussie, UID/noms enregistrés et retenus. Retain STS ≠ reclaim Delete du PV ; deux fichiers distincts = isolation de volumes, pas réplication ni garantie de placement distinct. Pas de perte node/VM testée, pas de suppression de données. Reprendre uniquement état réel conforme.
