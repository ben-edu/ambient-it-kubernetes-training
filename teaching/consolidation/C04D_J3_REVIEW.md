# C04d — revue pédagogique J3 (28/11/2026)
[REVIEWED_DRAFT] Base 7552f76f1b13428aa6d3621954c0186a1ea4af3e. 10 blocs, S163–S248 (86 IDs), 12 rubriques. 60 sources consultées (storyboards/TP/PREP et sections ciblées oral FR/FA/corrections), 10 générateurs examinés par en-têtes et scènes ciblées ; pas revue exhaustive de chaque phrase ni nouveau rendu. Jour 3 : 84T/126P matin, 84T/126P après-midi, 420 min = 168T/252P prévues. Global : 499T/761P (39.60%/60.40%) sur 1260 min, non mesurées ; administration/QCM/satisfaction comptés dans enveloppe T, pas pratique ni enseignement effectif. TIMETABLE inchangé. 33 blocs, 248 slides et 44 rubriques traçables au niveau documentaire, pas 44 validées. 
## Couverture documentaire
| ID | Support / activité | Critère observable et limite |
|---|---|---|
| J3-01 | S163–175 | classe, Pending→Bound, nouveau Pod, même PV/PVC/node, fichier persistant et absence emptyDir ; pas perte node/VM/backup |
| J3-02 | S176–183 | deux ordinals, mêmes noms/DNS et PVC distincts, nouveau UID et marqueurs ; pas réplication par StatefulSet |
| J3-03 | S184–196 | PostgreSQL primary/standby, WAL streaming async et nouvelle transaction visible après bootstrap ; pas failover/HA/lag/TLS prouvé |
| J3-04 | S201/S225–228 | instrumentation/SDK/OTLP/Collector/Operator/backend, prédiction ; app non instrumentée |
| J3-05 | S197–200/S204–206 | événement réel, Metrics API et unités, trace conceptuelle ; absence de trace_id métier |
| J3-06 | S202–206 | stratégie labels/contexte, cardinalité, rétention/alertes/sécurité ; pas système alerting déployé |
| J3-07 | S207–215 | installation J2 conservée, 2 marqueurs source/central sur nodes distincts ou PARTIAL, aucun nouveau Fluentd |
| J3-08 | S216–224 | trois cibles up=1, compteur API/Argo et rate si disponible ; ni métriques métier ni kubelet, TSDB emptyDir |
| J3-09 | S225–233 | CRD/Operator/Collector, vrai GET, 2 spans client manuels, même trace ID/parent dans debug ; pas trace métier interservices ni stockage |
| J3-10 | S234–240 | une datasource Prometheus et trois panneaux, API + lecture réelle navigateur distinctes ; PARTIAL logs/traces non visibles dans Grafana |
| J3-11 | S241–244 | rôles API/contrôleurs/scheduler/kubelet/runtime/dataplane, sélection/endpoint ; mode proxy réel à vérifier |
| J3-12 | S243–246 | hypothèses et lectures/événements ciblés, état réel et exemples historiques séparés ; pas panne provoquée ni preuve exhaustive |
## Corrections et continuité
- S165 garde avant API, reprendre SESSION GitOps originale et état J2 strict, ne pas remplacer baseline en cas de changement nocturne. Structure Fluentd/GitOps requise ; preuve transport PARTIAL distincte. Local-path helper réel et image/cache à vérifier en PREP, aucun pull caché. 
- S169/179/188/210/219/229/236 : mktemp réussi avant suite, chemins distincts et notes ; fichier kubeconfig existant/non symlink. Pas de nouveaux dossiers pour masquer des preuves. 
- S166–183 : RWO un nœud, pas nécessairement un Pod ; local-path 1 VM/3 nodes logiques, pas HA. Retain du StatefulSet concerne conservation PVC, reclaim Delete du PV reste dangereux si claim supprimé. Ne jamais supprimer PVC/PV/namespace. 
- S184–196 : deux StatefulSets un replica, agents distincts logiques, 2Gi chacun ; SQL preuve rôle/streaming/marker après bootstrap. HBA SCRAM et CIDR réel ≠ TLS prouvé, colonnes SQL ciblées sans conninfo. Garde DB si manque, suite nominale bloquée. 5 couples 7Gi demandés (3×1Gi + 2×2Gi), pas quota ni occupation disque. 
- S205 Metrics API distincte de Prometheus ; absence ≠ zéro. S207 envoi émargement 13h, reprise 13h30. Fluentd globs ≠ contrôle d'accès hostPath root ; logs fictifs, aucune modification scope. NO_MATCH_IN_WINDOW ≠ perte certaine. S216 trois targets statiques, CA/SA dédié /metrics, pas CPU Pods ni ventes, retention 6h/512MB et emptyDir 1Gi, pas backup. S232 OTLP accepté ≠ debug export ≠ backend query ; deux spans client, pas propagation traceparent. 
- S234–240 : 3 panneaux d'une source métriques. J3-10 PARTIAL, API et navigateur séparés. Voir [extension](C04D_GRAFANA_EXTENSION.md) A/C03 inchangé et B/Loki+Tempo isolé, conditionnel, aucun ajout d'image ni déploiement. Trace métier et lien exact logs↔trace nécessitent nouvelle instrumentation/sonde, ne pas l'inventer. Login hors partage et enregistrement ou NON OBSERVE. Ne pas modifier CM/flag/UID strict.
- S246 : 8 sessions et état cumulatif conservés ; marqueur J3_PM05_CHAIN_RETURNED n'est pas PASS global. Verdicts logs/traces/navigateur séparés. Aucun nouveau baseline, pas de mutation workload. S247–248 : proposition 16:48 QCM 5, satisfaction avant 17h, lien envoyé16h, QCM court/long/original à arbitrer C04e ; aucun envoi ni note. 
## Ressources, timings, sécurité
| Étape | Seuil/source ou risque à mesurer |
|---|---|
| C03 | import 13 images future × 3, 30Gi libres provisoires ; aucune importation cachée ; vérifier droits DockerRootDir et helper local-path |
| J3 stockage | 1Gi puis 3Gi, puis 7Gi demandés ; PV locaux non quota, usage disque réel et scheduling/provisioner/permissions à mesurer |
| DB | db.capacity() MemAvailable≥2GiB, / et DockerRootDir≥8GiB ; délais indicatifs 180+60 et 240+60, gates cumulées ; pas capacité de VM garantie |
| Prometheus | avant create 3GiB RAM/8GiB disque, final via db.capacity 2GiB/8GiB ; poll 180/90/60s + lectures |
| OTel | avant 3GiB/8GiB, final 2GiB/8GiB ; cert-manager 3 waits120s, dry-run60s, Operator180s, Collector dry60s/ready120s et export60s indicatifs ; créneau 25min risque important |
| Grafana | 2GiB/8GiB ; readiness180s indicative, API, tunnel/login et gates précédents ; 25 min non prouvées |
| Diagnostic | répétition de chaîne et API Grafana, 5min strict avant QCM ; si temps insuffisant ne pas lancer, noter PARTIAL |
Tous délais d'attente et seuils = garde-fous, pas durée réelle/sizing. Mesurer RAM/disque hôte aux transitions et pics, consommation workloads, stockage et temps gates cumulatifs ; VM unique et 3 nodes logiques ne multiplient pas ressources. Aucun test de performance ou disponibilité continue. Ne pas accélérer en retirant contrôles. 
[Fiche commandes](../day-03/COMMANDS_J3_FR.md), [gate réseau C04c](C04C_NETWORK_GATE.md), [dépendances C03](C03_DEPENDENCIES.md).
## Rendu, limites et suite
10 générateurs J3 consultés, pin base c62c342f81d921df38350999dda21dd4a2d93d77 concordant avec base restaurée C04c. S207/234/235 modifiés en source ; nouveau rendu non fait, comme S61/64/67/74 C04b et S90/112/119/120 C04c. Rendus historiques par blocs non preuve actuelle ; revue globale et Windows/file:// ouverts. 
Aucun nouveau PASS, accès VM, installation/cache/import ou mutation de labs, ZIP C03/TIMETABLE. Aucun backend Loki/Tempo installé ou testé. Snapshot fournisseur non confirmé. QCM et validation orale FR non approuvés. 
NEXT C04e : synthèse 44 rubriques, limites/priorités et choix HPA/LB/versions/Grafana/GitOps/trace métier, QCM/temps/pause, SRC-03 et rendu, préparation des gates C05/C06 ; ne pas confondre couverture documentaire avec validation. 
