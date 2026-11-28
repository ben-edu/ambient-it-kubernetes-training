# Corrigé privé — J1-PM-02
[DRAFT] Résultats attendus ≠ constatés lors de cette classe. Preuves historiques [K3D-01a/b](../../../tests/K3D_ENV01.md) : création CLI longue 69.589s sur Debian, 3 nodes Ready ; composants système initialement ContainerCreating, puis disponibles à ~4m40 d'âge. ENV03-04 Ubuntu : cluster 3 Ready, CoreDNS/provisioner rollout réussi, puis reset PASS. Le nouveau parcours config YAML n'a pas été exécuté.
## A/B
CLASS_CLUSTER_PREFLIGHT_OK attendu ; cluster cloudshop-k8s, 1/1 server, 2/2 agents, LB true. Docker : server-0, agent-0, agent-1 et serverlb (plus éventuels helpers transitoires), conteneurs du matin conservés. Une VM, pas 3 VM. Temps réel à noter, aucun seuil garanti.
## C
Contexte k3d-cloudshop-k8s, API https://127.0.0.1:16443. Ne pas communiquer le contenu kubeconfig. Si mauvais contexte, vérifier KUBECONFIG avec echo "$KUBECONFIG", réexporter seulement après identification du fichier, relire contexte et endpoint. Aucun kubectl de modification sur destination inconnue.
## D
Extrait historique ENV01 (colonnes et âge omis pour lisibilité) :
| NAME | STATUS | ROLES |
|---|---|---|
| k3d-cloudshop-k8s-agent-0 | Ready | <none> |
| k3d-cloudshop-k8s-agent-1 | Ready | <none> |
| k3d-cloudshop-k8s-server-0 | Ready | control-plane |
Version constatée v1.35.5+k3s1. Ne pas déduire qu'agent sans rôle affiché est inactif.
## E
CoreDNS et local-path-provisioner doivent être disponibles avant déploiement. Commandes réservées à l'aide/validation :
```bash
kubectl rollout status deployment/coredns -n kube-system --timeout=120s
kubectl rollout status deployment/local-path-provisioner -n kube-system --timeout=120s
kubectl get events -n kube-system
```
Metrics-server/Traefik à observer, Jobs Completed normaux ; un échec persistant doit être traité. Pas de top nodes obligatoire avant métriques disponibles. Exemple ENV03 : deux redémarrages Job helm-install-traefik, terminé ensuite ; cause non prouvée.
## Dépannage
Permission Docker : id -nG et getent group docker, ouvrir sg docker (shell dédié ; vérifier id et docker ps), ne pas chmod socket. Préflight échoue : lire le message, ne pas contourner. Vérifier version, ports, Docker et k3d list. Ne pas effacer un cluster existant. Si creation échoue, conserver stdout/stderr, docker ps -a, k3d cluster list ; k3d peut effectuer rollback automatique. Pas de retry sans diagnostic. Si kubeconfig partiel après échec, examiner existence/permissions sans lire secrets, préserver et décider avant nouvelle génération. NotReady : kubectl describe node NOM (remplacer NOM par nom exact) et kubectl get pods -n kube-system ; logs ciblés. ImagePull : examiner événement et accès réseau, ne pas désactiver TLS. Si besoin d'un plan B, analyser sortie historique, ne pas marquer TP PASS ; rétablir un cluster sain avant le déploiement.
## Critères et retour arrière
Chaque participant : préflight OK, création réussie, contexte/endpoint corrects, 3 nodes Ready, composants requis disponibles, conteneurs du matin conservés. Noter temps et difficultés. Aucun nettoyage dans CLASS. Retour arrière seulement avec accord et après identification du seul cluster de TP : k3d cluster delete cloudshop-k8s détruit cluster/PVC/données ; supprimer uniquement kubeconfig dédié après vérification ; préserver Docker du matin, images et registre. Procédure complète de reset CLASS à consolider, snapshot fournisseur distinct. ENV03 reset smoke historique PASS, pas un test de ce chemin CLASS.

[C04b] Si kubeconfig get échoue, la redirection peut avoir créé un fichier vide ; conserver et examiner sans afficher les credentials, ne pas relancer par écrasement. Guard destination avant requête réseau. Metrics-server visible ≠ métriques disponibles : vérifier APIService Available et kubectl top en PREP avant une éventuelle démo HPA. Version amont récente distincte du lab épinglé.
