# TP apprenant — PostgreSQL Primary/Standby (S188–S196)
[DRAFT] 11:05–11:50, 45 min prévues. VM exclusive, terminal B. SESSION GitOps, VSESSION volumes et SSESSION StatefulSet réelles. Aucun secret réel, aucune exposition externe ni promotion. Ne jamais afficher Secret, pgpass, env, conninfo ou logs bruts. STOP sur écart, durée insuffisante ou création partielle ; garder sessions et objets, demander au formateur. Aucun delete PVC/PV/namespace.
## 1 — Préconditions (S188, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/postgresql
DSESSION=$(mktemp -d "$HOME/postgres.XXXXXX") && printf '%s\n' "$DSESSION"
```
STOP si mktemp échoue ; vérifier les trois sessions originales et le kubeconfig dédié régulier non symlink. Puis :
```bash
bash db.sh prepare "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
```
DSESSION privée neuve, garder les autres chemins. Identifier HOST_CAPACITY et DB_PREFLIGHT : inventaire exact des volumes précédents, classe/provisioner, cache image et CIDR réel. Relever RAM/disque. Seuils du script : MemAvailable ≥2GiB et espace libre ≥8GiB sur / et DockerRootDir, garde-fous provisoires, pas dimensionnement. Si DockerRootDir inaccessible, STOP, ne pas changer permissions. Ne pas installer si garde échoue.
## 2 — Créer le Primary (S189, 5 min)
```bash
cat ../kubernetes/postgres-primary.yaml
date -u +%FT%TZ
bash db.sh primary "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
kubectl get sts,pods,pvc,svc -n cloudshop-db
```
Identifier ConfigMap d'init, Service headless, StatefulSet, nodeSelector, image, claim template, rôle et règle HBA. Le CIDR du fichier historique est remplacé dans la copie mémoire par le PodCIDR réel de agent-1 (contrôle non-superposition), jamais à recopier. HBA SCRAM contrôle authentification, pas chiffrement TLS ni isolation réseau complète. Après accord, CREER PRIMARY ; le script crée namespace, Secret avec valeurs générées, puis trois objets via kubectl create -f - (entrée standard). Noter UID, sans afficher le Secret. 
## 3 — Vérifier le Primary (S190, 5 min)
```bash
bash db.sh primary-ready "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
date -u +%FT%TZ
kubectl get pods,pvc -n cloudshop-db -o wide
kubectl get pv
```
Relever PRIMARY_READY, version, rôle, node, claim/PV et IP. Le script effectue notamment les lectures SQL ci-dessous. Elles sont facultatives si déjà effectuées et temps court :
```bash
kubectl exec -n cloudshop-db pg-primary-0 -- psql -X -U postgres -d cloudshop -c "SELECT pg_is_in_recovery();"
kubectl exec -n cloudshop-db pg-primary-0 -- psql -X -U postgres -d cloudshop -c "SHOW wal_level;"
```
exec exécute dans le Pod, -- sépare arguments, -X ignore fichier psqlrc, -U utilisateur, -d base, -c commande SQL. Dans le script -c postgres avant -- sélectionne le conteneur, -w interdit demande de mot de passe, -v ON_ERROR_STOP=1 arrête en cas d'erreur, -Atc sortie non alignée sans en-tête pour contrôle. Les requêtes utilisent le socket local du serveur.
## 4 — Créer le Standby (S191, 5 min)
```bash
cat ../kubernetes/postgres-standby.yaml
date -u +%FT%TZ
bash db.sh standby "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
kubectl get sts,pods,pvc -n cloudshop-db -o wide
```
Identifier initContainer, pg_basebackup -X stream (WAL pendant copie) et -R (config standby), passfile non affiché, staging et PGDATA, nodeSelector agent-1, PVC distinct. Confirmer CREER STANDBY après accord. Ne pas supprimer un bootstrap partiel.
## 5 — Observer le flux (S192, 5 min)
```bash
bash db.sh streaming "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
date -u +%FT%TZ
kubectl get pods,pvc,svc -n cloudshop-db -o wide
kubectl get pv
```
Relever DB_STREAMING et WAL_SENDER / WAL_RECEIVER. Lectures SQL facultatives si temps, uniquement colonnes publiques ci-dessous, pas SELECT * de pg_stat_wal_receiver :
```bash
kubectl exec -n cloudshop-db pg-primary-0 -- psql -X -U postgres -d cloudshop -c "SELECT application_name,client_addr,state,sync_state FROM pg_stat_replication;"
kubectl exec -n cloudshop-db pg-standby-0 -- psql -X -U postgres -d cloudshop -c "SELECT status,sender_host,sender_port FROM pg_stat_wal_receiver;"
```
Comparer IP client au Standby réel, rôle, état et mode. Les vues ne prouvent pas à elles seules la visibilité d'une donnée. 
## 6 — Écrire une nouvelle donnée (S193, 5 min)
Prédire ce qui se passe après COMMIT et si le Standby n'a pas encore rejoué le WAL.
```bash
bash db.sh write "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
```
Après contrôle de table absente et accord, confirmer ECRIRE PRIMARY. Le script affiche SQL PRIMARY exact : BEGIN, CREATE TABLE public.replication_probe (marker text PRIMARY KEY), INSERT de marqueur unique, COMMIT, puis SELECT de contrôle. Noter PRIMARY_MARKER réel ; ne pas rejouer le SQL manuellement ni utiliser un exemple. 
## 7 — Lire (S194, 5 min)
```bash
bash db.sh read "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
date -u +%FT%TZ
```
Lire SQL STANDBY exact, comparer le contenu de PRIMARY_MARKER et STANDBY_MARKER ; le script attend par SELECT seulement. Relever REPLICATION_DATA_MATCH uniquement si affiché. Aucune écriture corrective sur le Standby. Le marqueur nouveau après streaming distingue réplication de la copie initiale ; ne pas inventer une durée de lag ni promettre zéro perte.
## 8 — Interpréter (S195, 5 min)
```bash
bash db.sh inspect "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
```
Noter ROLES et expliquer recovery/read_only. Deux replicas suffisent-ils pour configurer une réplication ? Qu'est-ce qu'un commit asynchrone ? La lecture immédiate est-elle garantie ? Existe-t-il un failover automatique dans ce lab ?
## 9 — Conserver (S196, 5 min)
```bash
bash db.sh final "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"
free -h
df -h /
```
Relever DB_RETAINED et J3_AM04_REPLICATION_MATCH seulement si réellement observés. Conserver tous les workloads, les cinq couples PVC/PV (3×1Gi + 2×2Gi = 7Gi demandés, non occupation disque), les quatre sessions et les fichiers de preuve ; tunnel fermé. 
| Observation | Valeur réelle |
|---|---|
| Garde / CIDR / cache / RAM / disque | |
| UID namespace et objets Primary, Pod/PVC/PV, node/IP, heure | |
| Version/recovery/role Primary et HBA | |
| UID objets Standby, Pod/PVC/PV, node/IP, heure | |
| WAL_SENDER / WAL_RECEIVER, rôles, heure streaming | |
| SQL PRIMARY / marqueur écrit et relu, heure | |
| SQL STANDBY / marqueur lu, résultat / durée | |
| ROLES, inventaire final, mémoire/disque, durée/écart | |
Ne pas assimiler le temps des commandes au lag ou à la disponibilité ; noter seulement ce qui a été réellement mesuré.
