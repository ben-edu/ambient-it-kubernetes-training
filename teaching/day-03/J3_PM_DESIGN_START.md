# J3-PM — dossier de conception (28/11/2026)
[DRAFT] Suite du [matin J3](J3_AM_DESIGN_START.md), [TIMETABLE](../TIMETABLE.json). Émargement 13:30. Recontrôler l'état réel après pause ; aucun cockpit avant fin J3, aucune mutation VM pendant conception.
| Bloc | Temps prévu | État conception |
|---|---|---|
| J3-PM-01 | 13:30–14:15 | [S207–S215](fluentd/STORYBOARD.md), brouillon |
| J3-PM-02 | 14:15–15:00 | [S216–S224](prometheus/STORYBOARD.md), brouillon |
| J3-PM-03 | 15:00–15:45 | [S225–S233](opentelemetry/STORYBOARD.md), brouillon |
| J3-PM-04 | 15:45–16:20 | [S234–S240](grafana/STORYBOARD.md), brouillon |
| J3-PM-05 | 16:20–17:00 | [S241–S248](diagnostic/STORYBOARD.md), brouillon, contrôles locaux documentés |
[OPEN] Dernier bloc QCM/satisfaction : horaire officiel automatique 16h signalé antérieurement, conflit avec TIMETABLE 16:20–17:00 à résoudre avant validation finale ; ne pas modifier silencieusement le canon.
Entrée prévue : base J2 (CloudShop 1/3, services, Argo/GitOps R2, Fluentd existant 3 collectors/1 receiver scope cloudshop, tunnel fermé), J3-AM 3 Pods stockage test + 2 PostgreSQL Primary/Standby, 5 couples PVC/PV/7Gi demandés, 3 headless Services et quatre sessions réelles SESSION/VSESSION/SSESSION/DSESSION. Aucun nouvel outil de monitoring/tracing ajouté matin ; Metrics API possible. Ne pas réinstaller Fluentd, ni réutiliser manifeste historique incompatible, ni refaire baseline. Les preuves historiques ne sont pas un PASS du parcours classe. J1/J2/J3-AM conçus en brouillon, 1050/1260 min, 206 slides, 28 blocs. Répétition DaaS après confirmation snapshot/restauration selon HANDOFF. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-01 conçu, voir état actif.]


[DRAFT 28/11/2026] [J3-PM-01 S207–S215](fluentd/STORYBOARD.md) conçu : 45 min, six ressources, réutilisation Fluentd J2, gate DB/J2 et plan cibles, config lue, 1–2 GET404 fictifs distincts, rapprochement source/receiver UTC/UID/JSON, verdict 2/1/0 nodes, conservation cinq sessions et cinq PVC/PV. Aucun PASS nouveau. J3-PM 45/210 min, total 1095/1260 (86.90 %, 430 T/665 P), 215 slides, 29 blocs. Contrôles locaux documentés ; format réel, durée et répétition ouverts. Aucun changement de VM.
[HISTORIQUE 28/11 — J3-PM-02 conçu, voir état actif.]

[DRAFT 28/11/2026] J3-PM-02 : 15 T/30 P, six ressources, Prometheus seul, 3 cibles, up/API/Argo et rate si disponible, TSDB emptyDir. Garder six sessions, cinq PVC/PV et tout état précédent, Grafana différé. J3-PM 90/210min, total 1140/1260 (90.48 %, 445 T/695 P), 224 slides, 30 blocs. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-03 conçu, voir état actif.]

[DRAFT 28/11/2026] J3-PM-03 : 20 T/25 P, six ressources, cert-manager/Operator/Collector épinglés, deux spans client OTLP liés à GET santé réel, debug et filiation, verdict complet/partiel, aucun backend ni trace métier. Garder sept sessions, cinq PVC/PV, Prometheus actif et tout état précédent. J3-PM 135/210min, total 1185/1260 (94.05 %, 465 T/720 P), 233 slides, 31 blocs. Aucun PASS nouveau.

[HISTORIQUE 28/11 — J3-PM-04 conçu, voir état actif.]

[DRAFT 28/11/2026] J3-PM-04 : 10 T/25 P, six ressources, Grafana seul et Secret privé, API datasource/dashboard et browser distincts, extension stricte prom.py final GSESSION, conserver huit sessions et cinq PVC/PV, logs/traces non intégrés. J3-PM 170/210min, total 1220/1260 (96.83 %, 475 T/745 P), 240 slides, 32 blocs. Aucun PASS nouveau.

**[HISTORIQUE] NEXT : conception détaillée J3-PM-05 à partir de S241 (16:20–17:00, API server/contrôleurs/proxy, diagnostic, QCM final, 24 min théorie / 16 min TP prévues, J3-11/12) ; relire TIMETABLE, syllabus, QCM_KUBERNETES_PROPOSITION_2026-11-27.md, exigences guide/émargement/QCM et historique exact du message Aurélia (envoi automatique QCM/satisfaction 16h, conflit avec Grafana 15:45–16:20 et bloc final 16:20–17h, ne pas modifier silencieusement les horaires ; proposer arbitrage explicite avant validation finale, préserver temps évaluation et ratio global) ; reprendre état cumulatif J2/J3-AM et Fluentd/Prometheus/cert-manager/Operator/Collector/Grafana, cinq PVC/PV/7Gi demandés et huit sessions SESSION/VSESSION/SSESSION/DSESSION/LSESSION/MSESSION/TSESSION/GSESSION réelles (password privé exclu des preuves/packs), graf.sh final réutilisable après Grafana et extension prom.py strictement identifiée ; concevoir méthode diagnostic de symptômes→hypothèses→preuves→action ciblée→vérification, rôles API server, contrôleurs, kubelet/runtime, réseau Service/proxy selon k3s réel, lecture de commandes et scénarios concrets CloudShop sans fausse panne ou preuve, privilégier lecture seule et preuves antérieures réelles distinctes, si incident contrôlé nécessaire utiliser ressource lab isolée non métier, autorisation, rollback ciblé et vérification état complet, aucun delete/patch/scale aveugle ; préparer évaluation et correction séparées (QCM proposé non approuvé, 5 questions/4 choix/1 bonne réponse exigence guide sauf autre validation, ne pas publier résultats ou envoyer sans accord), bilan et état retenu, aucune mutation VM pendant conception, snapshot Pascal en attente selon dernier état enregistré ; une fois conception J3 complète, présenter état et arbitrage échantillon cockpit avant/après consolidation et plan de répétition formateur, ne pas construire cockpit avant décision.**


[DRAFT] J3-PM-05 sources conçues ; 210/210 min J3-PM, total 1260/1260 min, 248 slides sources, 33 blocs. Rendu, vérification locale, arbitrage et répétition ouverts. Aucun PASS nouveau. Voir [HANDOFF](../../HANDOFF.md).


[DRAFT] J3-PM-05 rendu et contrôle local terminés, 8 slides S241–S248, 19/19 tests synthétiques ; conception initiale 3 jours 1260/1260 min, 248 slides, 33 blocs. Aucun PASS nouveau. Arbitrage cockpit/consolidation et répétition ouverts, voir [HANDOFF](../../HANDOFF.md) et [journal](../../tests/J3_PM05_DESIGN_2026-11-28.md).
