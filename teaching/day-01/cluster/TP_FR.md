# TP — Créer son cluster (S43–S46)
[DRAFT] À exécuter pendant la répétition autorisée ou la classe, uniquement sur votre VM Ambient IT. Le cluster doit être absent ; conserver les conteneurs du matin. Un terminal Bash dédié avec accès Docker, sans KUBECONFIG hérité. Aucun mot de passe ni kubeconfig dans le chat.
## A — Lire et vérifier (S43)
```bash
cd "$HOME/cloudshop-lab/labs/day-01/cluster" && cat cluster.yaml && \
  bash ../morning/am.sh retained && bash preflight.sh
```
Le dossier sera distribué avant le cours. Repérer nom, nombre de servers/agents, image et port. Le contrôle retained vérifie les références golden conservées, et preflight contrôle le départ. Si l'une des commandes échoue ou si CLASS_CLUSTER_PREFLIGHT_OK manque, STOP ; ne pas passer à B. && n'exécute la suite que si la commande précédente réussit. Si accès Docker refusé, appeler le formateur.
## B — Créer (S43)
```bash
k3d cluster create --config cluster.yaml
```
Commande de création : nouveaux conteneurs, réseau, stockage interne au cluster. Ne lancer qu'une fois ; noter l'heure de départ et de fin. En cas d'échec, garder le message et l'état.
```bash
k3d cluster list
docker ps
```
Quels conteneurs ont été ajoutés ? Les conteneurs CloudShop du matin sont-ils toujours là ?
## C — Se connecter (S44)
Dans le même terminal, après création réussie, et uniquement si le fichier dédié est absent (préflight) :
```bash
umask 077
(set -C; k3d kubeconfig get cloudshop-k8s > ~/.cloudshop-kubeconfig)
```
set -C protège un fichier existant contre l'écrasement par >. Si erreur, arrêter. Puis :
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si le test du fichier ou le guard échoue. Le guard vérifie contexte et adresse localement avant de contacter les nœuds ; il ne valide pas toute l’isolation. Puis :
```bash
kubectl config current-context
kubectl cluster-info
```
Vérifier contexte k3d-cloudshop-k8s et API https://127.0.0.1:16443 avant de continuer. Ne pas afficher ni partager le fichier. Si vous ouvrez un nouveau terminal, réexporter KUBECONFIG après identification, puis reprendre le guard avant toute requête. Ne pas afficher config view --raw.
## D — Observer (S45)
```bash
kubectl get nodes
```
Relever les trois noms, statuts et rôles. Expliquer pourquoi serverlb n'apparaît pas. Si NotReady persiste, prévenir le formateur. La version attendue du lab est v1.35.5+k3s1 ; relever la version constatée. Ne pas mettre à niveau le cluster pendant la classe.
## E — Vérifier (S46)
```bash
kubectl get pods -n kube-system
```
Repérer CoreDNS, local-path-provisioner, metrics-server, Traefik si présents. Différencier Ready/Running et Completed. Si démarrage en cours, attendre puis relire une fois ; en cas de problème, appeler le formateur. CoreDNS et le provisioner requis doivent être disponibles avant le TP suivant ; présence de metrics-server ne prouve pas disponibilité de l'API metrics.k8s.io. Conserver cluster, terminal, images et conteneurs. 
### Livrable
Durée de création, trois nodes et leurs statuts, contexte et adresse API (pas de credentials), une ligne de Pod système expliquée. Aucun déploiement applicatif encore. 

## Référence — fichier cluster.yaml fourni (ne pas ressaisir pendant le TP)
```yaml
apiVersion: k3d.io/v1alpha5
kind: Simple
metadata:
  name: cloudshop-k8s
servers: 1
agents: 2
image: rancher/k3s:v1.35.5-k3s1
kubeAPI:
  host: "127.0.0.1"
  hostIP: "127.0.0.1"
  hostPort: "16443"
options:
  k3d:
    wait: true
    timeout: 5m
  kubeconfig:
    updateDefaultKubeconfig: false
    switchCurrentContext: false
```
