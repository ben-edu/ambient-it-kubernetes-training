# TP apprenant — OpenTelemetry Operator (S229–S233)
[DRAFT] 15:20–15:45 (25 min prévues). VM exclusive de formation, données fictives, pas de cluster de production : installation de CRD/RBAC/webhooks cluster-scoped. Garder les six sessions réelles, aucun changement de baseline, aucune relance aveugle ou suppression.
## 1 — Préparer (S229, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/opentelemetry
TSESSION=$(mktemp -d "$HOME/otel.XXXXXX") && printf '%s\n' "$TSESSION"
```
STOP si échec ; vérifier les six sessions originales, kubeconfig régulier non symlink et autorisation cluster-wide. Puis :
```bash
export SESSION VSESSION SSESSION DSESSION LSESSION MSESSION TSESSION
bash otel.sh prepare
```
TSESSION privée neuve ; conserver les six précédentes. Prepare relit Prometheus/Fluentd/DB/J2, état, cache et SHA256, absence collisions et marge. Noter OTEL_PREPARED si réel. STOP sur garde ou temps insuffisant.
## 2 — Installer les contrôleurs (S230, 5 min)
```bash
date -u +%FT%TZ
bash otel.sh install
kubectl get deploy,pods -n cert-manager
kubectl get deploy,pods,certificate -n opentelemetry-operator-system
kubectl get crd opentelemetrycollectors.opentelemetry.io
```
Prédire l'ordre cert-manager/Operator/CR. Après accord, confirmer INSTALLER OTEL. Server-side apply des bundles cache adaptés Never, seulement après absence contrôlée et accord VM exclusive ; vérifier versions/schema/CA webhook, jamais désactiver validation TLS ou admission ; dry-run server Issuer (pas de persistance), readiness, certificat/CRD. Noter OPERATOR_READY, UID, Pods, temps. Si partiel : STOP, conserver.
## 3 — Créer le Collector (S231, 5 min)
```bash
cat ../observability/otel-collector.yaml
bash otel.sh collector
kubectl get opentelemetrycollector,deploy,pods,svc -n cloudshop-tracing -o wide
```
Identifier mode deployment, replicas, receiver OTLP HTTP, processors, debug exporter et pipeline traces. Le script adapte Never en mémoire (schema contrôlé), crée namespace puis dry-run server et create CR après accord CREER COLLECTOR. Noter COLLECTOR_READY, CR/Deployment owner, Pod/Node/endpoint. -n namespace, -o wide détails.
## 4 — Envoyer un signal de test (S232, 5 min)
```bash
bash otel.sh trace
```
Après accord ENVOYER TRACE, le script crée les IDs et exécute un vrai GET /health du Pod Catalogue vers Service Commandes, puis un POST OTLP HTTP JSON vers Collector :4318/v1/traces. Deux spans client construits manuellement ; aucun SDK dans CloudShop, aucune instrumentation serveur ou propagation traceparent. Le GET /health est réel, la filiation parent/enfant est créée par le programme de test. Relever OTLP_RESPONSE, DEBUG_EVIDENCE (champs retrouvés dans les vrais logs), verdict et warning éventuel. Le script lit les logs bornés et rapproche les IDs/noms par bloc. Si échec, aucune nouvelle émission automatique. Expliquer pourquoi le résultat n'est pas un tracing interservices. HTTP200 et rejectedSpans=0 prouvent l'acceptation OTLP, pas export ni stockage ; deux blocs debug exacts prouvent l'export stdout, pas backend consultable.
## 5 — Conserver (S233, 5 min)
```bash
bash otel.sh final
free -h
df -h /
```
Relire état et preuves précédentes, J3_PM03_RETAINED avec verdict du test seulement si affiché. Garder les sept sessions (noter TSESSION exacte), tous les objets et cinq PVC/PV, Prometheus actif, aucune exposition. Si garde ou émission bloquée, conserver les sorties et demander diagnostic au formateur.
| Observation | Valeur constatée / statut |
|---|---|
| Garde, cache, marge, durée | |
| Cert-manager/Operator : Pods, certificat, CRD, temps | |
| CR UID, Deployment owner/UID, Pod/node/IP, Service/endpoint | |
| HTTP_HEALTH, OTLP_HTTP, rejected, warning | |
| Trace ID et Span ID parent, enfant | |
| DEBUG_EVIDENCE : Trace ID, ID, Parent ID et Name par bloc | |
| Verdict complet/partiel ou erreur, durée réelle | |
| Garde finale et mémoire/disque | |
Questions : rôle de la CRD et de l'Operator ? différence acceptation OTLP/export ? relation entre les IDs ? backend durable présent ? Quelles données restent absentes ? Noter les observations réelles.
