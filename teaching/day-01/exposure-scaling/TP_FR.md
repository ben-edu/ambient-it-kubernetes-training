# TP apprenant — Service, accès navigateur et scaling (S65–S68)
[DRAFT] 16:09–16:35, uniquement VM de formation dédiée, après PM04. Garder le terminal B et les objets existants. Ne rien supprimer.
## A — Ajouter le Service (S65)
```bash
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si le test ou le guard échoue. Puis :
```bash
kubectl config current-context
kubectl cluster-info
```
Contexte k3d-cloudshop-k8s et API https://127.0.0.1:16443. Sinon STOP.
```bash
cd ~/cloudshop-lab/labs/day-01/exposure
bash guard.sh
kubectl get svc -n cloudshop
```
Le guard est en lecture seule, succès silencieux ; si erreur STOP. Le Service commandes existe, catalogue doit être absent. Si différent, demander de l'aide.
```bash
cd ../kubernetes
cat cloudshop-catalogue-service.yaml
kubectl apply -f cloudshop-catalogue-service.yaml
kubectl get svc -n cloudshop
kubectl get endpointslices -n cloudshop
```
Repérer type, selector, port et targetPort. Noter l'adresse ClusterIP de catalogue et une destination observée. Apply ajoute le Service ; les Pods restent inchangés.
## B — Ouvrir la boutique (S66)
Ouvrir un autre terminal A dans le bureau Ubuntu. Le terminal B reste disponible.
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd "$HOME/cloudshop-lab/labs/day-01/exposure" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && bash open-shop.sh
```
Le script contrôle la destination, le Service, la disponibilité Catalogue et le port libre ; puis exécute :
```bash
kubectl -n cloudshop port-forward --address 127.0.0.1 svc/catalogue 18083:8080
```
Cette ligne est explicative, ne pas la lancer en plus du script. Attendre Forwarding from 127.0.0.1:18083. Laisser A ouvert. Dans le navigateur **Ubuntu du bureau DaaS**, saisir http://127.0.0.1:18083/ ; choisir Clavier x2 et valider la commande simulée. Relever montant et instance Commandes. Si échec, prévenir le formateur sans changer réseau/ports.
## C — Scale (S67)
Revenir dans B, reprendre le test du fichier et le guard A avant les commandes API. Rejoindre le dossier :
```bash
cd ~/cloudshop-lab/labs/day-01/exposure
bash guard.sh
kubectl get deployments -n cloudshop
```
Continuer uniquement si catalogue et commandes à 1/1 ET consigne 1 pour Commandes. Sinon STOP. Commande qui change la consigne :
```bash
kubectl scale deploy/commandes -n cloudshop --current-replicas=1 --replicas=3
```
--current-replicas=1 est une précondition côté client/serveur ; si la consigne a déjà changé, l'opération doit échouer. --replicas=3 fixe la nouvelle consigne. Ne lancer qu'une fois. Noter début et fin de la convergence.
```bash
kubectl get deployments -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl get endpointslices -n cloudshop
```
Attendre trois Commandes Ready, un Catalogue Ready ; noter les NODE et les IP des endpoints, compter les nœuds distincts hébergeant les Pods Ready, sans supposer la répartition. Si erreur, appeler le formateur.
## D — Observer la distribution (S68)
Prédire la distribution des 30 commandes. Depuis B :
```bash
bash observe-traffic.sh
```
Le script contrôle les endpoints puis effectue 30 commandes simulées depuis Catalogue. Relever HTTP_200_VALIDATED, les trois noms et les comptes, ainsi que le marqueur final. Si PARTIAL ou erreur, signaler le résultat et attendre la correction ; ne pas relancer scale. Comparer les résultats entre stagiaires. 
### Livrable
ClusterIP Catalogue, preuve de commande navigateur (capture recadrée ou résultat noté), nombre et emplacement des Pods, tableau de comptes par instance, explication de la différence entre port-forward et Service interne. Garder trois réplicas, les Services et le tunnel pour PM06 ; pas de nettoyage. Le scale de ce TP est manuel ; HPA nécessite des métriques et une politique automatique. Aucun HPA sur le Deployment métier. [Fiche commandes](../COMMANDS_PM_FR.md).
