# Fiche participant — commandes du jour 2 (C04c, DRAFT)
VM de formation dédiée, état du TP conforme, un groupe de commandes à la fois. Ne pas copier toute la fiche. Garde avant requêtes API et avant mutation ; aucune suppression ou changement réseau improvisé. Les TP contiennent les chemins et cibles exacts, les scripts gardent leurs propres contrôles. 
| Commande / option | Rôle |
|---|---|
| kubectl get pods --show-labels / -l app=commandes | afficher labels / filtrer une sélection ; -n cloudshop choisit le namespace |
| read -r POD | lit une ligne dans variable shell, -r conserve les backslashes ; prendre un vrai nom |
| kubectl get pod "$POD" -n cloudshop -o jsonpath='{.metadata.uid}{"\n"}' | identité de l'objet ; comparer avant logs/exec, pas un secret |
| kubectl describe pod "$POD" -n cloudshop | détails/conditions/événements ; pas une preuve HTTP |
| kubectl logs "$POD" -n cloudshop --tail=5 | cinq dernières lignes au plus ; pas de traces distribuées |
| kubectl exec "$POD" -n cloudshop -- cat /app/VERSION | exécute seulement lecture version ; -- sépare arguments, -c pour conteneur précis si plusieurs |
| kubectl create --save-config -f config-a.yaml | création avec refus collision ; conserve la configuration initiale pour apply suivant |
| kubectl apply -f config-b.yaml | modifier ConfigMap de même UID ; ne change pas automatiquement env d'un conteneur existant |
| kubectl patch deploy/catalogue -n cloudshop --type=strategic --patch-file catalogue-config.patch.yaml | fusion stratégique du template Catalogue, fichier patch ; provoque un rollout |
| kubectl rollout restart deploy/catalogue -n cloudshop | change annotation de template et provoque remplacement, pas rebuild |
| kubectl create secret generic ... --from-literal=... | Opaque avec clé/valeur délibérément publique fictive ; jamais réel secret en CLI |
| kubectl wait --for=jsonpath=... --timeout=60s | attendre valeur de champ avec délai ; si timeout STOP, ne pas recréer |
| kubectl set env deploy/catalogue SHOP_MESSAGE- -n cloudshop | retire uniquement la variable du template ; attendre rollout et vérifier défaut |
| kubectl delete pod/secret/cm ... | retrait ciblé selon TP, UID noté et références vérifiées ; pas force ou suppression namespace |
| kubectl create -f nodeport.yaml / headless.yaml | nouveaux Services temporaires, uniquement gate réseau confirmée ; UID et cleanup prévus |
| kubectl get svc -n kube-system / get ds -n kube-system | observer LoadBalancer existant et DaemonSets ; aucune mutation |
| kubectl create -f job.yaml / replicaset.yaml / daemonset.yaml | crée charge finie, RS autonome ou agent par node ; pas de modification des contrôleurs métier |
| kubectl wait --for=condition=complete job/lab-calcul -n cloudshop --timeout=70s | attend Complete ; pas exactly-once |
| kubectl scale rs/lab-workers -n cloudshop --current-replicas=1 --replicas=3 | scale du seul RS autonome, précondition 1, vérifier UID |
| bash check.sh cleanup | dans controllers seulement : UID/confirmation puis suppression foreground et garde ; ne pas réutiliser après échec partiel |
| kubectl get ... -o custom-columns=... | sélectionner colonnes publiques précises, notamment UID ; voir TP |
| kubectl rollout status ... --timeout=120s | attend état du rollout avec délai ; ne garantit pas durée d'indisponibilité |
| kubectl rollout history deploy/commandes -n cloudshop --revision="$REV" | lire template de la révision réelle identifiée ; ne pas supposer REV=1 |
| kubectl set image deploy/commandes commandes="$IMAGE" -n cloudshop | update de l'image du conteneur nommé commandes ; mutation après garde/accord et trafic actif |
| kubectl rollout undo deploy/commandes -n cloudshop --to-revision="$REV" | revient à template de révision vérifiée ; pas restauration des données ni des anciens UID |
| mktemp -d "$HOME/..." ; set -o pipefail ; tee | dossier privé, conserver échec pipeline, affiche/écrit log ; STOP si dossier absent, ne pas écraser preuve |
| bash release.sh green/canary/blue "$SESSION" | modes distincts, patch gardé du seul Service temporaire ; suivre ordre TP ; ratio empirique, pas weight |
| git -C "$SESSION/repo" diff R1 R2 -- workloads/commandes.yaml | lire deux commits complets du TP et ce seul chemin ; ne pas écrire Git |
| kubectl apply --server-side -n argocd -f "$MANIFEST" | installation Argo depuis manifeste local vérifié ; gestion champs API, droits cluster-wide, pas force-conflicts |
| bash gitops.sh initial/advance/drift/final "$SESSION" | modes ordonnés : R1, sélectionner R2, dérive volontaire, vérifier ; pas de patch supplémentaire |
| bash check.sh "$SESSION" | dans day-end seulement : contrôle structurel lecture seule, pas nouveau test métier ni transport logs |
Les modes de scripts homonymes dépendent du dossier. Les lignes avec ... ou modes séparés par slash sont explicatives, non à copier. Revenir aux commandes exactes des TP. SESSION GitOps, RELEASE_SESSION et LOGDIR distincts ; conserver chemins et preuves réels. Ne jamais montrer valeur de Secret ou kubeconfig. 
