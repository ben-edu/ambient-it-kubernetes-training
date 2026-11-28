# Fiche participant — commandes du jour 1 après-midi (C04b)
[DRAFT] Uniquement VM DaaS de formation dédiée et état du TP conforme. Ne pas copier toute la fiche. Les commandes de mutation sont à exécuter une seule fois après contrôle ; si erreur STOP. Pas de prod, pas de partage de kubeconfig.
| Commande / option | Rôle |
|---|---|
| docker ps | Conteneurs Docker actifs, y compris registre et nodes k3d ; pas liste des Pods. |
| k3d cluster create --config cluster.yaml | Crée cluster et ressources locales ; le fichier décrit le cluster k3d, pas un manifeste kubectl. |
| k3d cluster list | Lecture des clusters k3d locaux. |
| umask 077 ; (set -C; k3d kubeconfig get cloudshop-k8s > ~/.cloudshop-kubeconfig) | Permissions restrictives ; redirection dans un fichier neuf, noclobber ; si erreur, fichier vide possible, STOP. |
| export KUBECONFIG="$HOME/.cloudshop-kubeconfig" | Sélectionne le fichier privé pour ce terminal et ses enfants ; ne recrée pas le fichier. |
| test -f "$KUBECONFIG" ; test ! -L "$KUBECONFIG" | Vérifie fichier régulier et absence de lien symbolique ; suivre le groupe && du TP, pas deux contrôles indépendants. |
| bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh" | Garde locale de destination/contexte et nœuds, lecture seule ; ne prouve pas l'isolation fournisseur. |
| kubectl config current-context | Nom du contexte dans le fichier local ; pas une requête métier. |
| kubectl cluster-info | Contacte l'API du cluster après garde ; vérifier adresse et ne pas afficher le kubeconfig. |
| kubectl get nodes / get pods -n kube-system | Consulte objets Node / Pods système ; -n sélectionne namespace ; -o wide ajoute notamment IP, NODE et runtime selon objet. |
| kubectl get --raw /version | Lit le chemin /version de l'API. |
| kubectl auth can-i list nodes | SelfSubjectAccessReview : évalue le droit, ne change pas RBAC. |
| bash import-images.sh | Importe deux images golden dans les trois stores, contrôle six références ; pas de création Pod. |
| kubectl create namespace cloudshop | Crée un namespace absent ; ne pas relancer ou supprimer en cas de collision. |
| kubectl apply -f ../kubernetes/cloudshop-initial.yaml | Crée/met à jour les objets du manifeste fourni ; -f fichier ; résultat accepted ≠ Ready. |
| kubectl get deployments / rs / pods / svc / endpointslices -n cloudshop | Consulter respectivement consigne/disponibilité, ReplicaSets, Pods, Services et destinations ; rs/svc abréviations. |
| kubectl describe deployment catalogue -n cloudshop | Conditions, événements, détails du Deployment. |
| kubectl logs -n cloudshop deploy/catalogue --tail=20 | Dernières vingt lignes des journaux stdout/stderr ; pas des traces distribuées. |
| kubectl exec -n cloudshop deploy/catalogue -- hostname | Exécute hostname dans conteneur choisi ; -- sépare arguments kubectl et commande ; exec peut écrire si la commande le fait. |
| bash check-order.sh | Test métier depuis Catalogue, DNS/produits/commande simulée ; pas test navigateur. |
| bash open-shop.sh | Contrôle puis port-forward local 127.0.0.1:18083 vers un Pod Catalogue ; garder terminal A, Ctrl+C ferme seulement le tunnel. |
| kubectl scale deploy/commandes -n cloudshop --current-replicas=1 --replicas=3 | Mutation manuelle de la consigne ; précondition 1, cible 3. Ne pas relancer ni exécuter la forme abrégée de slide en plus. |
| bash observe-traffic.sh | Contrôle des endpoints et 30 POST espacés ; noter compteurs y compris zéro, pas benchmark de débit. |
| bash recover-one.sh | Garde, sélection et confirmation d'un seul Pod Commandes ; une suppression normale et contrôle de convergence ; jamais de deuxième delete. |
| ss -lntH 'sport = :18083' | Lecture sockets TCP en écoute, sans résolution de noms ni en-tête ; filtre port local, sortie vide attendue après fermeture du tunnel. |
| kubectl rollout status ... --timeout=120s | Observation bornée du rollout dans la correction ; timeout ne justifie pas une nouvelle mutation. |
Les références exactes et l'ordre des commandes sont dans les TP. Les scripts ne sont pas un remplacement de la compréhension. HPA est une notion distincte du scale manuel ; aucune commande de création HPA dans ce parcours.
