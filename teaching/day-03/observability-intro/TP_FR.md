# TP apprenant — Observer sans modifier (S203–S206)
[DRAFT] 12:14–12:30 (16 min prévues). VM exclusive, terminal B. SESSION GitOps, VSESSION volumes, SSESSION StatefulSet et DSESSION PostgreSQL réelles, état J3-AM-04 conservé. Pas de nouvelle ressource, requête HTTP métier, écriture de fichier dans Pod, mutation SQL, installation, port-forward ou suppression. Les commandes de contrôle lisent SQL/fichiers avec exec ; elles peuvent produire une activité normale. Ne pas afficher Secret, conninfo, pgpass ni env. 
## 1 — Vérifier l'état (S203, 4 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/observability-intro
date -u +%FT%TZ
bash ../postgresql/db.sh final "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
```
Ne pas recréer les sessions ni baseline. Vérifier kubeconfig dédié existant/non symlink, quatre chemins exacts ; aucune nouvelle lecture API si garde échoue. final est le mode de lecture du contrôle précédent : garde J2, identités des anciens volumes/DB, fichiers, SQL SELECT, streaming, marge hôte. Relever J2_END_OBJECTS_MATCH et J3_AM04_REPLICATION_MATCH uniquement s'ils apparaissent. STOP si écart, temps insuffisant ou commande en échec ; garder sorties, appeler formateur.
## 2 — Retrouver un événement existant (S204, 4 min)
Prédire ce que l'on peut prouver en comparant un événement source et receiver.
```bash
bash observe.sh logs "$SESSION"
```
Le script sélectionne le Pod Catalogue et le receiver réellement présents, lit les 100 dernières lignes source avec kubectl logs -c catalogue --timestamps --tail=100 (c choisit le conteneur, timestamps affiche l'heure, tail limite le nombre de lignes), et les 1000 dernières du receiver. Compare source_path avec UID du Pod, horodatage CRI et champs JSON. Aucune requête HTTP nouvelle. 
Si MATCHED_LOG apparaît, noter source_timestamp, node/pod/receiver, component/version/instance, method/path/status/duration_ms, nombre de copies dans la fenêtre. Sinon NO_MATCH_IN_WINDOW signifie absence de correspondance dans les fenêtres lues ; ne pas provoquer de trafic ni déclarer une panne. STOP sur erreur de garde/lecture. Comparer à vos notes du TP J2 (preuves historiques de la classe distinctes).
## 3 — Observer les métriques (S205, 4 min)
```bash
date -u +%FT%TZ
bash observe.sh metrics "$SESSION"
```
Le script affiche puis exécute kubectl top nodes, kubectl top pods -n cloudshop et kubectl top pods -n cloudshop-db. -n sélectionne namespace. Lire CPU et mémoire, unités et noms ; noter l'heure de lecture, un Pod applicatif et un Pod DB si disponibles. METRICS_QUERIES_OK=n/3 indique seulement le nombre de commandes sorties sans erreur. Vérifier les lignes, notant METRIC_QUERY_UNAVAILABLE et les Pods sans mesure. Pas de conversion d'une absence en zéro ; pas de somme des capacités nodes logiques. kubectl top utilise Metrics API (metrics-server si disponible), pas Prometheus ; une lecture instantanée n'est ni une série temporelle historique ni mesure de ventes. 
## 4 — Relier les signaux (S206, 4 min)
Compléter la fiche avec OBSERVÉ / PARTIEL / NON OBSERVÉ et preuve/limite. Aucun log ou chiffre d'exemple n'est une preuve.
| Signal / état | Valeur ou preuve réelle | Statut / limite |
|---|---|---|
| État J2/DB et stockage, temps du contrôle | | |
| Log : timestamp UTC, source/node/receiver, champs HTTP | | |
| Copies dans fenêtre ou absence de match | | |
| CPU/RAM node et Pod CloudShop, heure/unité | | |
| CPU/RAM Pod PostgreSQL, heure/unité, disponibilité | | |
| Trace distribuée CloudShop | | |
| Question de diagnostic : HTTP503 hypothétique, information supplémentaire requise | | |
Questions : un Pod Ready suffit-il ? Le log /health correspond-il à une commande ? Une mesure top est-elle un historique ? Deux logs proches constituent-ils une trace ? Quel signal ou outil manque ? Conserver intégralement cluster, cache, workloads/5 PVC/PV, données et quatre sessions, tunnel fermé ; reprise 13:30 avec recontrôle. Aucune installation pendant la pause. Émargement envoyé 13h, reprise 13h30. Si DB ou stockage gate KO, poursuivre seulement explication documentaire ; pas de nouvelle mutation avant retour contrôlé.
