# Fiche participant — commandes du jour 3 (C04d, DRAFT)
VM dédiée, kubeconfig privé existant, session originale, garde réussie. Ne pas copier toute cette fiche : les TP ont les cibles, dossiers, ordre et confirmations exacts. Aucun PVC/PV/namespace supprimé, aucun Secret affiché, pas de promotion PostgreSQL ni publication réseau.
| Commande / option | Rôle |
|---|---|
| kubectl get storageclass / get pv / get pvc -A | classe de stockage, volumes de portée cluster, demandes par namespace ; -A tous namespaces |
| kubectl get deployment/local-path-provisioner -n kube-system | observer provisioner, pas preuve création de volume |
| free -h ; df -h / | RAM et occupation du FS racine VM, unités lisibles ; DockerRootDir peut être ailleurs |
| mktemp -d "$HOME/volumes.XXXXXX" | dossier privé neuf ; STOP si échec, conserver chemin exact, ne pas recréer baseline |
| bash volume.sh claim/deploy/bound "$SESSION" "$VSESSION" | modes distincts : create claim, Deployment consommateur, vérifier binding ; Pending attendu seulement classe WaitForFirstConsumer |
| kubectl describe pv NOM_REEL | détails claimRef, node affinity, capacité, policy ; remplacer nom par nom réellement relevé |
| bash volume.sh write/replace/verify/final ... | écrit deux marqueurs identiques, supprime un seul Pod après confirmation, lit sans réécrire puis conserve |
| kubectl exec -n ... NOM_REEL -c test -- sh -ec ... | exécute commande préparée dans le conteneur test ; -- sépare arguments, -e stop erreur, -c chaîne ; suivre script, ne pas rejouer |
| kubectl delete pod NOM_REEL -n ... --timeout=90s | suppression normale ciblée une fois via script, délai attente ; pas delete PVC/PV |
| bash stateful.sh create/bound/write/replace/final ... | modes TP ordonnés ; 2 ordinals, 2 PVC, marqueurs distincts, DNS/HTTP, stockage-0 une fois |
| kubectl get sts,pods,pvc,svc -n cloudshop-storage -o wide | StatefulSet, Pods, claims, Services, détails IP/node ; -o wide |
| bash db.sh prepare/primary/primary-ready/standby/streaming ... | étapes ordonnées, UID/cache/capacité/CIDR et rôle/transport WAL, aucun Secret imprimé |
| psql -X -U postgres -d cloudshop -c "SELECT pg_is_in_recovery();" | lecture locale, -X ignore psqlrc, -U rôle, -d base, -c SQL ; false Primary, true Standby attendu |
| SELECT application_name,client_addr,state,sync_state FROM pg_stat_replication; | colonnes publiques de la vue Primary, streaming/async ; pas SELECT * |
| SELECT status,sender_host,sender_port FROM pg_stat_wal_receiver; | lecture Standby ciblée ; ne pas afficher conninfo |
| bash db.sh write/read/inspect/final ... | transaction unique après streaming, SELECT des deux, rôles, gate ; jamais répéter write ni écrire Standby |
| bash observe.sh logs/metrics "$SESSION" | lire fenêtres logs source/receiver ou Metrics API via top ; pas nouveau trafic |
| kubectl top nodes / top pods -n cloudshop | CPU/RAM récents si Metrics API disponible, pas Prometheus ni historique |
| bash collect.sh plan/emit/collect/final | 5 sessions exportées, émission GET404 unique fictive après accord, compare source/central, verdict distinct |
| kubectl logs ... --timestamps --since=10m --tail=1000 | borne période/lignes et heure, lecture ; utiliser cible exacte TP, aucun dump secret |
| bash prom.sh prepare/create/ready/targets/samples/final | 6 sessions, cache/UID, 3 cibles statiques, query réelle, rétention éphémère |
| up | PromQL : état dernier scrape (1/0/absence), pas santé métier |
| sum(apiserver_request_total) | somme des compteurs API, pas débit ni commandes |
| sum(rate(apiserver_request_total[1m])) | débit moyen estimé par seconde sur 1m, resets gérés ; résultat vide ≠ 0 |
| argocd_app_info{name="cloudshop-gitops"} | série de l'application Argo, labels sync/health ; pas preuve historique selfHeal |
| bash otel.sh prepare/install/collector/trace/final | 7 sessions, bundles locaux pinned, CRD/webhook/Collector, 2 spans client de test via GET réel, pas instrumentation métier |
| kubectl create --dry-run=server -f - | validation admission côté API avec entrée standard, pas persistance ; ne pas contourner TLS/admission |
| bash graf.sh prepare/create/ready/api/view/final | 8 sessions, Grafana métriques seules, API et navigateur séparés, tunnel 127.0.0.1:13000 temporaire |
| bash diagnostic.sh inspect/events/final | lecture ciblée et retour gate cumulatif si temps ; pas panne provoquée ni preuve exhaustive |
| ss -lntH 'sport = :13000' | vérifier port local, ne tuer aucun listener inconnu |
Les modes avec slash et ... ne sont pas des commandes à copier. Les chemins SESSION, VSESSION, SSESSION, DSESSION, LSESSION, MSESSION, TSESSION, GSESSION restent privés et distincts. Aucun fichier password, pgpass, kubeconfig, Secret, conninfo, Authorization ou preuve brute non relue ne doit être transmis. Pas de nouvelle mutation si garde ou temps échoue. 
