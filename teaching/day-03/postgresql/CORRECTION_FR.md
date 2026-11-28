# Correction privée — J3-AM-04
[DRAFT] Attendus, pas constatés dans le parcours actuel.
- S184 : deux instances avec deux StatefulSets d'un replica, deux PVC/PV distincts, deux nodes logiques d'une VM. Primary écrit/lit, hot Standby lit en recovery. PostgreSQL gère réplication, pas StatefulSet. CloudShop métier indépendant.
- S185 : pg_basebackup copie initiale physique, -X stream inclut WAL nécessaire, -R crée standby.signal/config ; flux WAL ultérieur sender→receiver/replay. Marqueur écrit après bootstrap/streaming pour distinguer copie initiale et nouvelles modifications.
- S186 : async, COMMIT n'attend pas confirmation Standby, visibilité différée et perte possible lors de perte du Primary avant réplication, pas failover/HA/backup, pas mesure du lag.
- S187 : recovery f/t, transport sender/receiver streaming async, preuve donnée post-bootstrap, aucune écriture Standby.
| Phase | Critères attendus |
|---|---|
| S188 | SESSION/VSESSION/SSESSION réelles et preuves précédentes intactes, 3 couples exacts, namespace DB absent, cache lock/amd64, PodCIDR IPv4 réel non chevauchant, capacité ≥2GiB disponible et ≥8GiB libre racine/DockerRootDir provisoire, DB_PREFLIGHT |
| S189 | confirmation, UID namespace/Secret/CM/Service/STS consignés, aucun secret affiché ; CIDR réel injecté, Retain STS et SA false dans copie mémoire ; primary agent0 |
| S190 | PRIMARY_READY : Pod Ready owner, PV/PVC Bound 2Gi RWO local-path/Delete, endpoint exact, inventaire 4 couples ; version_num170012, recovery f, wal_level replica, replicator login+replication, une règle HBA SCRAM sans erreur (pas contrôle exhaustif du fichier) |
| S191 | confirmation, Service/STS standby créés, initContainer copie initiale avec passfile RAM et staging, PVC indépendant agent1 ; pas d'effacement partiel |
| S192 | DB_STREAMING : 5 couples exacts, primary inchangé, deux PV distincts, f/t, on côté standby, WAL_SENDER cloudshop-standby/IP observée/streaming/async ; WAL_RECEIVER streaming/FQDN Primary/5432 |
| S193 | table absente avant, confirmation, transaction unique Primary après bootstrap, marker UUID, SELECT réel et PRIMARY_MARKER ; aucun insert standby |
| S194 | mêmes valeurs exactes sur deux serveurs, état et vues conformes, REPLICATION_DATA_MATCH, pas réécriture |
| S195 | ROLES f/t/on, aucune promotion ; délai et risque async, pas backup/HA |
| S196 | J3_AM04_REPLICATION_MATCH, relecture base J2/anciens fichiers et identités/DB/donnée et marge ; 5 PVC/PV 7Gi demandés, garder tout |
## Diagnostic
| Écart | Conduite ciblée (lecture seule avant décision) |
|---|---|
| Garde / capacité / cache | STOP ; noter free -h, df -h / et chemin DockerRootDir, vérifier lock/store/cache helper local-path, pas pull ou installation aveugle |
| Primary ou Standby Pending/Init | kubectl get pods,pvc -n cloudshop-db -o wide ; kubectl describe pvc data-pg-primary-0 -n cloudshop-db (ou data-pg-standby-0 si existe) ; kubectl describe pod pg-primary-0 -n cloudshop-db (ou pg-standby-0) et kubectl get events -n cloudshop-db ; vérifier montage, nodeSelector, provisioner, espace et permissions |
| Init/pg_basebackup échoué | inspecter état initContainer et événements ; formateur examine logs ciblés en privé avec redaction, jamais env/Secret/pgpass/conninfo ; CIDR/DNS/SCRAM/permissions ; préserver staging, pas rm/chmod global |
| Rôle ou streaming non conforme | SQL SELECT pg_is_in_recovery(), vues sender/receiver avec seules colonnes TP ; contrôler adresse et endpoint ; vérifier version, HBA non sensible et réplicateur ; ne pas promouvoir ni réécrire configuration à l'aveugle |
| Écriture échouée ou commit ambigu | garder marker.json et journal, lire table et valeur côté Primary avec formateur ; pas second INSERT, pas DROP/TRUNCATE |
| Marqueur absent sur Standby | lecture seule et vérifier roles/stream ; délai peut être async, erreur SQL peut être autre cause ; aucune écriture sur Standby, ne pas annoncer PASS |
| Temps dépassé ou ancien volume différent | STOP, noter PARTIAL/FAIL selon constat, diagnostic formateur, ne pas effacer de données |
Délai de poll indicatif, appels API bornés séparément ; aucune garantie de tenir 45 min. Journal de preuve historique ADV-02c/d ENV01 : 15.292s et 14.320s apply+rollout, basebackup 30903kB, streaming async et marqueur écrit après bootstrap relu sur standby ; preuve historique distincte du nouveau TP. Smoke DaaS streaming/recovery distinct. Ne pas extrapoler à SLA, RPO/RTO, mesure lag ou capacité finale ; seuil provisoire de marge hôte. Aucune suppression nominale ; retour éventuel uniquement décision séparée et protection des données. 

[C04d] DSESSION créée sans erreur et identités originales conservées. capacity() exige 2GiB RAM et 8GiB disque (/ et DockerRootDir), seuil provisoire ; vérifier temps et consommation réelle, pas addition capacité des nodes. SCRAM ne prouve pas TLS, aucun conninfo/Secret/pgpass. Test nouveau marker après streaming, aucun failover/promote/backup. Si preuve incomplète, ne pas déclarer J3_AM04_REPLICATION_MATCH ; chaîne d'observabilité nominale bloquée.
