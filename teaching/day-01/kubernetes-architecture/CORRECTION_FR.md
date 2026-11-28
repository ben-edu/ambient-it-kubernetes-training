# Corrigé privé — J1-PM-03
[DRAFT] Ne pas confondre attendu et observé. K3D-01a/b ENV-01 : API accessible, trois nodes Ready, containerd 2.2.3-k3s1, v1.35.5+k3s1 ; CoreDNS, provisioner, metrics-server et Traefik disponibles lors de la seconde vérification. ENV03-04 : cluster et composants validés par le smoke historique, puis reset. Les deux requêtes de S52 et le TP exact de ce bloc ne sont pas encore rejoués.
## A
Contexte k3d-cloudshop-k8s, API loopback https://127.0.0.1:16443. Si mauvais contexte, reprendre S44. Ne jamais faire kubectl config view --raw ni afficher le fichier.
## B
/version : gitVersion attendu v1.35.5+k3s1 ; relever version réelle. La réponse ne garantit pas toutes les autorisations. auth can-i list nodes : yes attendu pour identité admin lab, no possible ; ne pas octroyer de nouveaux droits. SelfSubjectAccessReview non persistant, pas une modification RBAC.
## C
CONTAINER-RUNTIME : containerd://... attendu sur les trois nodes. Le suffixe exact doit être constaté. Le Pod CoreDNS peut être sur server ou agent selon placement ; la colonne NODE doit correspondre à un nom de get nodes. Ne pas imposer de nom Pod/IP/node. READY attendu 1/1 pour CoreDNS en fonctionnement normal. L'exécution du bloc précédent peut laisser des composants en démarrage ; noter.
## Questions
API Server reçoit la requête ; les contrôleurs rapprochent les états ; Scheduler choisit un nœud pour un Pod non assigné ; kubelet utilise CRI/runtime. API et datastore conservent les objets, pas automatiquement les données métier. get nodes est une lecture. apply accepté ne signifie pas Ready : réconciliation asynchrone, ressources et image nécessaires.
## Diagnostic et plan B
Si connexion refusée : vérifier contexte/cluster-info, k3d cluster list et docker ps dans VM dédiée ; ne pas recréer le cluster. Si Forbidden : vérifier identité et contexte sans lire credentials ; ne pas contourner les droits. Si Pods système en échec, get events -n kube-system et diagnostic ciblé selon correction J1-PM-02. Si l'activité est bloquée, utiliser K3D-01 historique pour analyser architecture, indiquer TP non réalisé ; résoudre avant déploiement. Aucun rollback de workloads nécessaire pour ce TP de consultation. En répétition, relever durée, réponses expurgées et explication par apprenant.

[C04b] Si guard échoue, pas d'appel cluster-info vers une destination inconnue, pas d'octroi RBAC. SelfSubjectAccessReview évalue un droit, sans écriture de rôle ni workload ; distinguer requête POST d'une modification persistante.
