# TP apprenant — Blue/green et canary (S144–S147)
[DRAFT] 15:30–15:50. VM dédiée isolée, terminal B, kubeconfig dédié, tunnel A fermé. Aucune modification du Service commandes ni des Deployments Catalogue/Commandes. Pas de nouveau pull, port publié ou changement de Fluentd. Client de test dans Catalogue via exec, directement vers /internal/orders du Service temporaire ; commandes simulées, non persistées. En cas d'écart STOP, garder sorties et SESSION, demander formateur, pas de relance de mutation.

## 1 — Préparer et créer (S144, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/releases
SESSION=$(mktemp -d "$HOME/release.XXXXXX") && printf '%s\n' "$SESSION"
bash release.sh start "$SESSION"
cat release.yaml
```
STOP si mktemp échoue. mktemp crée un dossier privé ; SESSION conserve son chemin, garder B ouvert. Garde start vérifie la base, cache 1.0/1.1, absence collision, enregistre snapshot. Prédire les destinations initiales. Après accord :
```bash
kubectl create -f release.yaml
kubectl get deploy/release-blue deploy/release-green svc/release-commandes -n cloudshop -o custom-columns=KIND:.kind,NAME:.metadata.name,UID:.metadata.uid
kubectl rollout status deploy/release-blue -n cloudshop --timeout=90s
kubectl rollout status deploy/release-green -n cloudshop --timeout=90s
bash release.sh record "$SESSION"
```
Create crée trois objets, création partielle possible. Custom-columns affiche les identités à relever immédiatement ; rollout status attend convergence. Record contrôle les deux Deployments, Service, ownership et endpoints blue, enregistre UID/IP, exécute 8 commandes simulées. Relever UID_CREATION, ENDPOINTS, SAMPLES, état et code retour. En cas d'échec STOP, aucune création supplémentaire.

## 2 — Blue/green (S145, 5 min)
Prédire l'ensemble des endpoints après bascule. Seulement si étape précédente conforme, accord formateur :
```bash
bash release.sh green "$SESSION"
kubectl get svc release-commandes -n cloudshop
kubectl get endpointslices -n cloudshop -l kubernetes.io/service-name=release-commandes -o wide
```
Le script préteste green directement dans son Pod (GREEN_PRETEST), relit et affiche le JSON Patch, teste UID/resourceVersion/selector avant de remplacer le seul selector du Service TP, attend endpoints puis exécute 8 requêtes. Comparer UID/IP Service et endpoints, réponses version/instance/message ; aucun changement du Service de base. -l filtre les slices associées au Service. Si écart STOP, même si le patch a déjà été envoyé.

## 3 — Canary (S146, 5 min)
Après accord et état green vérifié :
```bash
bash release.sh canary "$SESSION"
kubectl get pods -n cloudshop -l training.cloudshop/sequence=j2-pm-03 -o wide
kubectl get endpointslices -n cloudshop -l kubernetes.io/service-name=release-commandes -o wide
```
Le patch conserve le label commun, retire la condition de couleur. Relever le nombre réel d'endpoints prêts. Le script envoie 30 requêtes séquentielles, timeout socket 3s, pause 0.2s, sans retry, Connection:close. Relever nombre de réponses valides de chaque version et erreurs. Calculer Ngreen/(Nblue+Ngreen) si dénominateur non nul ; est-ce un poids garanti ? Si CANARY_PARTIAL, noter une version non observée, même si code retour 0 ; ce code n'est pas preuve de canary. Le ratio empirique ne donne ni pondération configurée ni intervalle statistique représentatif. Si erreur, STOP ; ne pas relancer. 

## 4 — Retour et nettoyage (S147, 5 min)
Après accord, état canary vérifié et résultats consignés :
```bash
bash release.sh blue "$SESSION"
```
Vérifier endpoints blue et 8 réponses 1.0, même UID/IP. Seulement si les trois objets ont été créés et identifiés, étape retour conforme et accord oral :
```bash
bash release.sh cleanup "$SESSION"
```
Saisir SUPPRIMER RELEASE TP. Le script recontrôle identités, supprime uniquement Service et 2 Deployments du TP avec dépendants, vérifie absence objets ciblés et égalité snapshot, puis garde configuration et état métier 1.0. Aucun reset. Si erreur ou création partielle, ne pas lancer/relancer cleanup nominal, appeler formateur.
```bash
kubectl get deployments,pods,svc -n cloudshop
kubectl get pods,svc -n cloudshop-logging -o wide
```
Comparer état réel et début ; conserver cluster, images, Fluentd si conforme, session et preuves, tunnel fermé. Avant le TP GitOps, noter le chemin exact et exécuter RELEASE_SESSION="$SESSION" (variable locale, conserver la note hors VM avant restore). Ne pas réutiliser cette session comme baseline GitOps.

## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Garde, snapshot, SESSION et trois UID à création | |
| Blue : IP Service, endpoints, 8 samples/version/instances/erreurs | |
| GREEN_PRETEST, patch, UID/IP, 1 endpoint, 8 samples | |
| Canary : patch, 3 endpoints, 30 samples, nombre par version et erreur | |
| Ratio observé parmi réponses valides / PARTIAL éventuel | |
| Retour blue : 8 samples et endpoints | |
| Cleanup : absence objets, snapshot, ordre final, état Fluentd, temps/écarts | |
Questions : pourquoi deux selectors de Deployment différents ? Quelle différence entre modifier image et selector ? Pourquoi 1/3 endpoints n'est pas un poids ? Quelle preuve ne donne pas notre client direct ? Ne recopier aucun attendu comme résultat réel.
