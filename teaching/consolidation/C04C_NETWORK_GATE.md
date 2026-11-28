# C04c — fiche PREP réseau et isolation (NON VALIDÉE)
[PROPOSAL] 28/11/2026. Aucune nouvelle exposition ni mutation réseau. Cette fiche ne remplace ni contrôle fournisseur ni guards. Aucun scan réseau, aucune requête non autorisée, pas de production. Une adresse RFC1918, un bridge NAT, un namespace ou l'absence de port Docker publié ne prouvent pas isolation. Les guards locaux sont nécessaires mais insuffisants. Snapshot/restauration fournisseur confirmé et accord de répétition avant toute mutation.
## Preuves à obtenir avant autorisation
| Contrôle | Attendu | Preuve réelle / date / responsable |
|---|---|---|
| Affectation VM | VM élève/formateur exclusive, distincte de production, pas de charge tierce ni secrets réels | |
| Réseau DaaS | politique d'isolation entre VM, accès depuis réseau extérieur/administration, routes/forwarding/NAT, filtrage IPv4/IPv6 ; décrire zones autorisées | |
| k3d | bridge dédié, IP et nœuds locaux, aucune publication inattendue des ports API/TP | |
| NodePort | aucune route/accès non autorisé aux adresses de nœuds et port 30080, politique démontrée par prestataire | |
| Port-forward | loopback Ubuntu uniquement 127.0.0.1:18083, aucune écoute publique | |
| Fluentd | hostPath /var/log/pods entier readOnly mais processus root ; toutes charges/logs fictifs, Service interne TCP24224, absence accès tiers | |
| Argo CD | autorisation CRD/RBAC cluster-wide sur VM exclusive ; HTTPS sortant Git depuis VM et repo-server, aucune exposition Argo ni credentials hérités | |
| Snapshot | restauration fournisseur réelle confirmée ; sauvegarde preuves hors VM | |
## Lecture locale PREP, VM dédiée seulement
Reprendre export du fichier dédié existant, test régulier/non symlink et garde J1 avant toute requête API. Les commandes suivantes documentent l'état ; elles ne changent ni règles, routes, ports, services ni nœuds.
```bash
test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
  test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
  bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si garde échoue. Puis, une commande à la fois :
```bash
ip -br addr
ip route
ip -6 route
docker network ls
docker network inspect k3d-cloudshop-k8s
docker ps
ss -lntH
kubectl get nodes -o wide
kubectl get svc -A
```
- ip -br addr : résumé interfaces/adresses ; route : chemins IPv4/IPv6.
- docker network inspect : topologie et endpoints locaux ; aucune preuve de filtrage fournisseur. docker ps : ports publiés affichés.
- ss -lntH : sockets TCP en écoute, sans résolution de noms ni en-tête ; absence d'écoute hôte ne prouve pas qu'un NodePort n'est pas routable.
- get nodes/services : adresses et types observés, pas test de connectivité. Expurger les IP privées sensibles dans preuves partagées hors repo privé. Aucun affichage kubeconfig, Secret, accès hôte prod. Aucun changement iptables/nftables/sysctl, firewall, NAT, VPN, Docker port mapping ou admission pour faire réussir un TP.
L'isolation inter-VM et hors lab doit être démontrée par politique/preuve du prestataire. Si nécessaire, organiser un contrôle ciblé sur des VM de test autorisées avec le prestataire, adresses et ports exacts approuvés ; ne pas inventer d'adresses ni scanner. Ne pas créer NodePort pour « vérifier » une isolation non encore attestée. 
## Décisions et parcours
| Activité | Gate non confirmée | Gate confirmée (après accord) |
|---|---|---|
| S101–103 NodePort et Headless | lire YAML, prédire ; aucune création ni probe, NON RÉALISÉ ; cleanup nominal non lancé | créer selon TP, UID, test local, cleanup des deux, contrôle métier |
| S104 LoadBalancer | observer Traefik/svclb si présent, lecture seule | idem ; aucun nouveau LB, aucun test externe |
| S124–127 Fluentd | aucune installation ; lecture YAML/historique, structure J2/J3 non conforme | installation bornée, preuve structure et transport distincts |
| S153 Argo | aucune installation si isolation/HTTPS/cache non conforme ; concept/diff historique | installer selon TP, vérifier R1/R2 et selfHeal |
| J2 fin/J3 | si Fluentd ou GitOps structure non conforme, STOP mutations ; pas de baseline reconstruite | exécuter gate J2 et reprise J3 ; noter preuves fonctionnelles séparées |
Cas partiel (un seul Service, namespace/manifest incomplet) : relever UID/état, intervention ciblée du formateur après accord, aucun nettoyage nominal automatique. Aucune preuve locale nouvelle, formulaire vierge. L'autorisation est distincte du passage des guards, et les checks ne sont pas atomiques. 
