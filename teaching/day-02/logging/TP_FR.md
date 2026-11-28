# TP apprenant — Journaux distribués (S124–S127)
[DRAFT] 13:50–14:10. VM dédiée et isolée, données fictives seulement, accord formateur préalable obligatoire. Aucun accès hôte de production, aucun changement de réseau, d'admission ou de permissions, aucun secret réel. Kubeconfig dédié, terminal B, tunnel A fermé. 
## 1 — Préconditions (S124, 5 min)
Si nouveau terminal :
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/logging
bash guard-start.sh
```
Le garde vérifie état CloudShop, absence objets précédents et namespace logging, port tunnel libre, image Fluentd présente dans les trois nodes, fichiers CRI réels des quatre Pods. Relever snapshot et chemins/nœuds. Le garde ne valide pas toute l'isolation ; attendre accord explicite du formateur et preuve de la fiche réseau. Le hostPath monte l'ensemble /var/log/pods en lecture seule : les globs limitent la collecte configurée, non les droits de lecture du processus root. Aucun vrai log/secret ou charge étrangère sur la VM. Si isolation non prouvée, pas de create, pas de preuve distribuée ; analyser YAML et historique seulement. En cas d'erreur STOP, garder sortie, aucune mutation.
## 2 — Installation (S125, 5 min)
```bash
cat fluentd.yaml
```
Identifier ConfigMap, Service, Deployment et DaemonSet, les deux motifs de chemins, le port 24224, le montage readOnly, l'image Never, le buffer. Prédire le nombre de collectors. Après accord :
```bash
kubectl create ns cloudshop-logging
kubectl get ns cloudshop-logging -o jsonpath='{.metadata.uid}{"\n"}'
kubectl create -f fluentd.yaml
kubectl get cm/fluentd-config svc/fluentd-receiver deploy/fluentd-receiver ds/fluentd-collector -n cloudshop-logging -o custom-columns=KIND:.kind,NAME:.metadata.name,UID:.metadata.uid
kubectl rollout status deploy/fluentd-receiver -n cloudshop-logging --timeout=120s
kubectl rollout status ds/fluentd-collector -n cloudshop-logging --timeout=120s
```
Create refuse collision, -f fichier ; un manifeste multi-objets peut être créé partiellement. Relever UID au moment de création, custom-columns affiche les trois champs demandés. Rollout status attend convergence, timeout limite l'attente de chaque commande. Si erreur, STOP ; ne pas relancer create. 
## 3 — Preuve de collecte (S126, 5 min)
```bash
kubectl get pods,svc -n cloudshop-logging -o wide
bash verify.sh
```
Le script choisit les sources à partir de vrais Pods, attend la découverte tail et déclenche un GET vers un chemin unique inconnu (404 volontaire). Il recherche ensuite les événements correspondants dans stdout du receiver et vérifie source_path, instance, component, version et status. Relever SOURCE et CENTRAL, nœuds et noms, marqueurs et résultat réel ; deux nœuds distincts ou collecte locale seulement. Comparer les lignes avec vos prédictions. Il exécute ensuite le test métier interne déjà connu. Ne pas exécuter probe.py directement ni relancer verify.sh sans diagnostic en cas d'erreur. Un receiver Ready ne prouve pas le transport.
## 4 — État final et transition (S127, 5 min)
```bash
kubectl get pods,svc -n cloudshop-logging -o wide
kubectl get deployments,pods,svc -n cloudshop
kubectl top pods -n cloudshop-logging
```
Top est facultatif si metrics indisponible ; noter erreur/absence, pas d'installation supplémentaire. Comparer à l'état initial, relever résultat métier et écarts. Garder tous les objets logging conformes, cluster, CloudShop 1 Catalogue/3 Commandes v1.0 et tunnel fermé. Ne pas supprimer le namespace. Si installation absente/partielle, signaler un blocage du parcours nominal : le contrôle S161 et l'entrée J3 exigent la structure Fluentd conforme ; ne pas prétendre que le plan B théorique prépare J3.
## Fiche d'observation
| Observation | Valeur constatée |
|---|---|
| Isolation confirmée, garde/snapshot initial, chemins/nœuds | |
| Namespace et 4 UID à création | |
| Rollout receiver/collector, placements, Service | |
| SOURCE A : nœud/Pod/path/status | |
| CENTRAL A : source_path/instance/version/status | |
| SOURCE et CENTRAL B (ou absence second nœud) | |
| Résultat collecte et code retour script complet | |
| Ordre métier final / snapshot / top facultatif / temps | |
Questions : pourquoi DaemonSet ? Pourquoi ClusterIP ? Quel rôle du buffer/pos_file ? Le receiver conserve-t-il les événements durablement ? Le forward est-il chiffré ? Relever preuves réelles, pas valeurs inventées.
