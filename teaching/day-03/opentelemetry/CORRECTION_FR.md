# Correction privée — J3-PM-03
[DRAFT] Attendus, pas constatés dans le nouveau parcours.
| Slide | Réponse / critère |
|---|---|
| S225 | CRD type API, CR objet souhaité, Operator réconcilie et gère Collector ; cert-manager fournit certificats webhook dans ce déploiement, dry-run non persistant ; pas source spans. |
| S226 | traceId commun, deux spanId distincts, parentSpanId enfant égal ID parent, racine sans parent, dessin illustratif. |
| S227 | OTLP HTTP JSON 4318/v1/traces, receiver → memory_limiter/batch → debug, acceptation HTTP200/rejected0 ≠ export, stdout non durable. |
| S228 | GET santé réel côté client, spans synthétiques liés à mesure réelle, pas propagation traceparent ni span serveur ni métier/benchmark. |
| S229 | sept sessions réelles, prom.sh final et gates J2/DB/Fluentd, cache SHA/pin/CRD schema, lock ID/amd64 hôte et tags nodes, aucune collision, seuil provisoire 3GiB RAM/8GiB libres. |
| S230 | cert-manager 3 Deployments prêts, dry-run Issuer, Operator 1 Deployment prêt, certificat Ready, CRD Established, Never, OPERATOR_READY et infra.json. |
| S231 | CR UID, config et Never, Deployment owner CR UID, Pod Ready, Service ClusterIP4318 et endpoint UID/IP, COLLECTOR_READY. |
| S232 | HTTP200 santé + HTTP200 OTLP avec rejected=0, warning éventuel ; IDs exacts et noms/parent vérifiés dans chaque bloc debug. CORRELATED_TEST_SPANS_MATCH si deux blocs ; TRACE_EXPORT_PARTIAL si accepté mais 0/1 bloc, pas perte prouvée. Erreur émission/état/API STOP. |
| S233 | état précédent et OTel retenus, cohérence preuve enregistrée, J3_PM03_RETAINED avec verdict, pas nouvelle export ; aucune suppression. |
## Diagnostic et plan B
| Écart | Conduite sans mutation automatique |
|---|---|
| Collision/cache/schema | STOP avant installation, noter fichier/objet/ref concerné, ne pas changer pin, ne pas installer une version différente ou pull automatiquement. |
| Cert-manager ou webhook KO | kubectl get pods -n cert-manager ; kubectl get events -n cert-manager ; lire logs ciblés en privé avec redaction, vérifier Issuer dry-run et certificat, sans afficher clés/Secrets/tokens. Ne pas contourner admission ni désactiver TLS. |
| Operator/CRD | kubectl get pods,certificate -n opentelemetry-operator-system ; kubectl get crd opentelemetrycollectors.opentelemetry.io ; diagnostic certificat/CRD/owner, aucune suppression CRD. |
| Collector Pending/CrashLoop ou Service | kubectl get opentelemetrycollector,deploy,pods,svc,endpointslices -n cloudshop-tracing ; describe Pod réel, config receiver/pipeline, cache/policy/port/endpoint ; dry-run ne prouve pas toute config. |
| HTTP/OTLP KO | conserver trace-attempt.json ; vérifier Service Commandes, DNS/endpoint, réponse OTLP ; ne pas réémettre sans diagnostic et décision distincte. |
| Accepté mais pas deux blocs | noter champs réels et résultat partiel, lire logs ciblés avec bornes, comparer format (Span #N et champs), rotation/délai ; ne pas créer de faux IDs, ni revendiquer stockage durable. |
| Temps dépassé | STOP et état réel, lire preuves historiques séparément ; aucune installation/reprise aveugle. |
ADV06a ENV01 historique : apply+rollouts94.967s, 3 cert-manager/1 Operator/1 Collector, trace test acceptée et deux spans corrélés vus, source cloudshop-gitops différente. Smoke DaaS précédent : readiness/owner seulement. Aucun nouveau PASS ni timing réel. Aucun reset nominal, correction et restauration sur décision séparée.

[C04d] STOP mktemp/autorisation cluster-wide, schema et webhook réels à vérifier. CORRELATED_TEST_SPANS_MATCH = IDs/noms/filiation des deux spans client de test dans debug ; ni traceparent ni span serveur ni stockage. TRACE_EXPORT_PARTIAL conserve la limite, pas PASS. Aucune réémission pour masquer erreur, pas désactivation TLS/admission. TSESSION originale et preuves retenues.
