# Corrigé privé — J1-PM-04
[DRAFT] Attendus du parcours CLASS, non résultats d'exécution actuelle. Historique K3D-02a : import k3d 58.143s et six références rapportées par kubelet ; K3D-02b apply 0.233s, rollout commandes 5.530s et catalogue 0.067s (déjà prêt), deux Pods 1/1 sur agents distincts. K3D-02c : DNS et HTTP200, 3 produits, P01 x2 = 5000 centimes, version1.0, POST sur les deux services. Ce dernier test utilisait également Service catalogue ; ici test local dans Pod sans ce Service. ENV03-04a import groupé ctr 15 images sur 3 nodes observé, refus HTTP initial puis reprise réussie. Cause refus non prouvée.
## A
Deux SOURCE_OK, six NODE_IMAGE_OK (2 refs × 3), CLASS_IMAGES_IMPORTED ; le script exact n'a pas été exécuté. Si erreur, relever node et référence, état du lock et Docker image inspect en lecture seule. Pas de remplacement lock, prune ni réimport automatique. Référence ctr != ID image Docker. L'import n'est pas un déploiement.
## B/C
cloudshop Active, aucun Pod avant apply. Apply crée deployment/commandes, service/commandes, deployment/catalogue. Attendre 1/1 Ready pour chacun. Le namespace n'isole pas le réseau par défaut. Si readiness tarde, vérifier :
```bash
kubectl rollout status deployment/catalogue -n cloudshop --timeout=120s
kubectl rollout status deployment/commandes -n cloudshop --timeout=120s
kubectl get events -n cloudshop
```
Pour un Pod précis, remplacer NOM par nom réel observé : kubectl describe pod NOM -n cloudshop. ErrImageNeverPull : vérifier ref exacte et node store, ne pas changer pullPolicy. Si apply partiel, inspecter objets avant correction ciblée.
## D
Deux ReplicaSets en état initial, deux Pods Running 1/1, deux Deployments 1/1. Ne pas fixer suffixes/IP ni NODE. Deux nodes distincts observés = preuve de distribution logique. Même node : résultat valide pour création, critère distribution reste ouvert ; relever puis examiner lors du scale. Si nécessaire, proposer une activité d'affinité séparée testée avant classe, ne pas improviser ni changer manifest en cours. 
## E
DNS_COMMANDES correspond au ClusterIP service/commandes ; PRODUCTS 3 ; ORDER_HTTP=200 avec total_cents 5000, order_version 1.0, order_instance du Pod Commandes ; CLASS_CLOUDSHOP_INTERNAL_PASS. Vérification complémentaire si erreur :
```bash
kubectl get svc -n cloudshop
kubectl get endpointslices -n cloudshop
kubectl get pods -n cloudshop -o wide
kubectl logs -n cloudshop deploy/catalogue --tail=30
kubectl logs -n cloudshop deploy/commandes --tail=30
```
Vérifier commandes port8080, endpoints prêts et DNS/health ; ne pas créer Service catalogue prématurément. Le test health n'est pas une preuve de commande. Les retries sont bornés et tracés, pas une garantie. Si erreur inattendue, conserver et traiter au bon niveau.
## F
Logs Catalogue POST /api/orders 200, Commandes POST /internal/orders 200. Les lignes /health sont normales. Si absentes, augmenter --tail=100 ou filtrer POST avec grep dans terminal ; ne pas inventer. hostname correspond normalement au Pod Catalogue ; exec exécute dans le conteneur, logs lit stdout. 
## Évaluation/retour arrière
Chaque participant présente les preuves A–F ; relever temps, résultats, éventuels échecs. Si temps insuffisant, analyser historique en plan B et noter NON_RÉALISÉ ; ne pas passer à l'exposition si le métier est en échec. Aucun nettoyage en sortie normale. Si retour arrière autorisé sur cluster identifié : retirer seulement le manifeste cloudshop-initial.yaml via kubectl delete -f ../kubernetes/cloudshop-initial.yaml (supprime objets applicatifs et Service commandes), vérifier état ; ne pas supprimer namespace si autres objets existent. Garder cluster, images et Docker AM. Reset global de classe après validation, pas ici.
