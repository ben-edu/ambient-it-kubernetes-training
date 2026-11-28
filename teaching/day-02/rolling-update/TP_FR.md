# TP apprenant — Rolling update et rollback (S131–S139)
[DRAFT] 14:25–15:10. VM dédiée, kubeconfig dédié, A fermé, B contrôle/mutations, C trafic. Ne modifier que le Deployment commandes et son conteneur commandes après garde et accord formateur. Aucun scale, delete, apply du YAML initial, pull, modification réseau ou autre acteur. Si erreur, STOP, garder sorties, formateur décide du retour ; ne pas relancer une mutation à l'aveugle. Données fictives.

## 1 — État initial (S131, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/rolling-update
bash check.sh start
kubectl get pods,svc -n cloudshop-logging -o wide
```
Le garde vérifie destination, état initial, cache des deux images sur les trois nœuds, stratégie et réponse métier. Relever STATE, REVISION, INFO et ORDER, UID et IP Services/Pods, RS actif. Comparer à fin J2-PM-01. Vérifier Fluentd ; si écart, appeler formateur ; poursuite sans collecte seulement après décision explicite et résultat logs PARTIAL.

## 2 — Identifier la cible (S132, 5 min, B)
```bash
kubectl get deploy commandes -n cloudshop -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}{"\n"}'
kubectl get rs -n cloudshop -l app=commandes
kubectl rollout history deploy/commandes -n cloudshop
read -r REV
```
Saisir le numéro réellement affiché par STATE/REVISION et get (pas 1 par défaut), Entrée. -r lit sans interpréter les backslashes. Comparer UID RS actif noté et history de cette révision.
```bash
kubectl rollout history deploy/commandes -n cloudshop --revision="$REV"
IMAGE=docker.io/library/cloudshop-commandes:1.1
printf 'REV=%s IMAGE=%s\n' "$REV" "$IMAGE"
```
--revision affiche le template de la révision, IMAGE/REV variables du shell B, aucune modification API. Garder B ouvert. Prédire la transition.

## 3 — Préparer la mesure update (S133, 5 min, C)
Dans un nouveau terminal C :
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/rolling-update
set -o pipefail
LOGDIR=$(mktemp -d "$HOME/rolling-update.XXXXXX") && printf '%s\n' "$LOGDIR"
```
STOP si mktemp échoue ou dossier inconnu ; ne pas écrire vers /update.log. Vérifier kubeconfig existant/non symlink et garde dédiée dans C avant trafic. mktemp crée un dossier local privé, tee conserve les sorties et les affiche ; pipefail préserve un échec du script dans le pipeline. Préparer B avant de lancer C. **À la fin de S133, au signal du formateur, juste avant set image :**
```bash
bash traffic.sh 2>&1 | tee "$LOGDIR/update.log"
printf 'TRAFFIC_EXIT=%s\n' "$?"
```
90 secondes environ, un client séquentiel, délai socket 3s et pause 0.5s après chaque requête, pas de retry. Attendre les premiers échantillons valides v1.0, puis immédiatement B, C reste actif. Ne pas attendre la fin de C pour déclencher update ; si C a terminé ou baseline erronée, STOP et vérifier avec formateur. Une seule mesure à la fois.

## 4 — Update (S134, 5 min, B)
Avant le démarrage de C, refaire les contrôles de destination/état et identité du Deployment/RS de B, comparer snapshot/UID initiaux ; aucune mutation si différent. Seulement après premiers samples valides 1.0 et C actif, accord formateur, IMAGE exactement référence v1.1 et identité vérifiée :
```bash
date -u +%FT%TZ
kubectl set image deploy/commandes commandes="$IMAGE" -n cloudshop
kubectl get rs -n cloudshop -l app=commandes
kubectl get pods -n cloudshop -l app=commandes -o wide
kubectl rollout status deploy/commandes -n cloudshop --timeout=120s
date -u +%FT%TZ
```
Set image cible le conteneur nommé commandes dans le Deployment commandes. Rollout status attend la convergence ; timeout borne l'attente, pas la progression du contrôleur. Noter dates, RS et Pods réellement observés, même si transition non capturée. Si erreur, STOP, conserver C et sorties.

## 5 — Vérifier 1.1 (S135, 5 min)
```bash
bash check.sh state 1.1
kubectl rollout history deploy/commandes -n cloudshop
```
Relever quatre INFO et ordre métier, STATE et REVISION, comparer snapshot/UID/IP à initial. Attendre TRAFFIC_END et TRAFFIC_EXIT de C, relever nombre samples, valid_versions, erreurs et bornes UTC. Comparer à dates B ; noter couverture complète ou partielle de l'intervalle de commandes. Si C a fini avant fin rollout, la mesure ne couvre pas toute la fenêtre ; ne pas conclure zéro interruption. Ne pas confondre temps B et indisponibilité, pas de garantie zéro coupure. 

## 6 — Logs version 1.1 (S136, 5 min)
Si collecte installée et conforme :
```bash
bash check.sh logs 1.1
```
Le script vérifie état stable, génère un GET 404 volontaire sur un Pod réel et recherche le marqueur exact dans le receiver. Relever SOURCE et CENTRAL, vérifier source_path, instance, version et status. Si erreur ou collecte non disponible, noter écart et demander formateur ; pas de réinstallation. Ce 404 n'est pas une erreur du trafic métier.

## 7 — Préparer le retour (S137, 5 min)
B :
```bash
printf 'REV=%s\n' "$REV"
kubectl rollout history deploy/commandes -n cloudshop --revision="$REV"
bash check.sh undo "$REV"
```
Ce mode ne modifie aucun objet, vérifie état 1.1 et template de révision 1.0 à image près, propriétaire et RS inactif. Comparer UNDO_TARGET et UID à relevé initial. Si non conforme, STOP, pas de rollback nominal. Après accord, en fin de slide, préparer C (même LOGDIR, premier trafic terminé) :
```bash
bash traffic.sh 2>&1 | tee "$LOGDIR/rollback.log"
printf 'TRAFFIC_EXIT=%s\n' "$?"
```
Attendre premiers échantillons valides 1.1 et basculer immédiatement B, C actif.

## 8 — Rollback (S138, 5 min, B)
Seulement si cible et UID vérifiés, accord, C actif et baseline 1.1 :
```bash
date -u +%FT%TZ
kubectl rollout undo deploy/commandes -n cloudshop --to-revision="$REV"
kubectl get rs -n cloudshop -l app=commandes
kubectl get pods -n cloudshop -l app=commandes -o wide
kubectl rollout status deploy/commandes -n cloudshop --timeout=120s
date -u +%FT%TZ
kubectl rollout history deploy/commandes -n cloudshop
```
--to-revision sélectionne un template connu. Relever vraie révision et identité, ne pas attendre les anciens UID des Pods. Attendre fin C, conserver résultats/erreurs. Si écart STOP.

## 9 — État final (S139, 5 min)
```bash
bash check.sh state 1.0
bash ../configuration/guard-start.sh
```
Si collecte conforme, contrôle supplémentaire :
```bash
bash check.sh logs 1.0
kubectl get pods,svc -n cloudshop-logging -o wide
```
Comparer état, identité Catalogue et Services, RS et Pods Commandes, résultat métier, message et logs. Si temps/collecte insuffisants, noter PARTIAL et formateur confirme état technique avant suite. Si structure Fluentd absente/non conforme, contrôle final J2 et entrée J3 bloqués même si retour 1.0 réussi. Garder cluster, historique RS, Fluentd, images, tunnel fermé. Aucun cleanup de la base.

## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Garde, stratégie, images, état/UID/IP de départ | |
| REV et UID RS initial, template 1.0 | |
| Trafic update : UTC début/fin, samples par version, erreurs, code retour | |
| Update : dates B, RS/Pods observés, rollout, STATE/INFO/ORDER | |
| Logs 1.1 : SOURCE/CENTRAL ou écart | |
| UNDO_TARGET REV/UID et contrôle | |
| Trafic rollback : UTC début/fin, samples/version/erreurs/code retour | |
| Rollback : dates B, RS/Pods/revision, STATE/INFO/ORDER | |
| Logs 1.0, comparaison état et limites, durée réelle | |
Questions : pourquoi 1 surge/0 unavailable ? Qu'est-ce qu'une révision ? Quel objet cible set image ? Que restaure undo ? Qu'est-ce que la mesure prouve réellement ? Ne jamais recopier un attendu comme preuve.
