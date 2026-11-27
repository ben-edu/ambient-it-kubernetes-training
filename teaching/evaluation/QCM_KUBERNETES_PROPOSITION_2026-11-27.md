# Proposition de QCM de validation des acquis — Kubernetes (Ambient IT)
Date : 27/11/2026. **[PROPOSAL — à valider par le formateur ; non envoyé à Ambient IT]**.
Format : 12 questions, **1 seule bonne réponse par question**, niveau progressif, à importer dans Digiforma après validation. Ne remplace pas la correction et les interactions des TP ; durée indicative 12 à 18 minutes, à tester.

## Version apprenant

**Q1.** Pourquoi découper une application en microservices ?
A. Pour garantir qu'aucun service ne tombe jamais en panne
B. Pour permettre le déploiement et l'évolution de certains composants séparément, au prix d'échanges supplémentaires
C. Pour supprimer tout besoin de réseau
D. Pour transformer automatiquement l'application en cluster Kubernetes

**Q2.** Quelle proposition décrit le mieux la différence entre une image et un conteneur Docker ?
A. Une image est un modèle ; un conteneur est une instance exécutée à partir de cette image
B. Une image est une VM complète ; un conteneur est un fichier ZIP
C. Une image existe uniquement pendant l'exécution
D. Un conteneur sert exclusivement à stocker des images

**Q3.** Dans Kubernetes, un Pod représente :
A. Une machine physique du cluster
B. Un service réseau externe
C. Un ou plusieurs conteneurs partageant notamment réseau et ressources du Pod
D. Une sauvegarde de volume

**Q4.** Que fait un Deployment Kubernetes lorsqu'un Pod qu'il gère disparaît, si le nombre de réplicas souhaité reste inchangé ?
A. Il supprime automatiquement tout le cluster
B. Il laisse forcément la capacité réduite jusqu'au lendemain
C. Ses contrôleurs cherchent à rétablir le nombre de réplicas désiré
D. Il transforme automatiquement le Pod en machine virtuelle

**Q5.** Quelle commande permet d'appliquer le contenu d'un fichier YAML Kubernetes ?
A. `kubectl get nodes`
B. `kubectl apply -f application.yaml`
C. `kubectl logs -f application.yaml`
D. `docker start application.yaml`

**Q6.** Un Service de type `ClusterIP` est principalement destiné à :
A. Fournir une adresse de service accessible à l'intérieur du cluster
B. Installer automatiquement un Load Balancer sur Internet
C. Enregistrer des images Docker
D. Créer un serveur Kubernetes

**Q7.** Quel objet Kubernetes convient pour stocker une configuration applicative **non sensible** ?
A. `ConfigMap`
B. `PodDisruptionBudget`
C. `PersistentVolumeClaim`
D. `ReplicaSet`

**Q8.** Quel est le rôle principal d'un `PersistentVolumeClaim` (PVC) ?
A. Définir les droits d'accès d'un utilisateur
B. Demander une capacité de stockage persistante selon les possibilités de la classe de stockage
C. Exposer un port HTTP au public
D. Démarrer un nouveau Control Plane

**Q9.** Que garantit un `StatefulSet` à lui seul ?
A. La réplication SQL automatique de PostgreSQL
B. La haute disponibilité physique du datacenter
C. Une identité stable pour les Pods qu'il gère et des règles adaptées aux applications avec état
D. Une sauvegarde hors site de tous les volumes

**Q10.** Quel principe décrit le mieux GitOps avec Argo CD ?
A. Copier manuellement les fichiers de chaque stagiaire sur tous les Pods
B. Maintenir l'état souhaité du cluster décrit dans Git et synchroniser cet état avec Kubernetes
C. Utiliser uniquement des images Docker locales sans registre
D. Remplacer Kubernetes par un dépôt Git

**Q11.** À quoi sert principalement Prometheus dans une plateforme Kubernetes ?
A. Récolter et interroger des métriques
B. Créer des VM sur Proxmox
C. Éditer des présentations PowerPoint
D. Compiler des images Docker

**Q12.** Lorsqu'un Pod fonctionne mal, quelle commande permet de consulter les journaux d'un conteneur du Pod ?
A. `kubectl delete node`
B. `kubectl logs <nom-du-pod>` (ou avec `-c` si nécessaire)
C. `kubectl scale --replicas=0`
D. `docker build -t nom .`

## Corrigé pour Digiforma et le formateur
| Question | Bonne réponse | Objectif visé |
|---|---|---|
| Q1 | **B** | Architecture monolithe / microservices |
| Q2 | **A** | Images et conteneurs Docker |
| Q3 | **C** | Pods et modèle d'exécution |
| Q4 | **C** | Deployment, ReplicaSet et auto-réconciliation |
| Q5 | **B** | kubectl et manifests YAML |
| Q6 | **A** | Service ClusterIP |
| Q7 | **A** | ConfigMap |
| Q8 | **B** | PVC et stockage persistant |
| Q9 | **C** | StatefulSet et limites de réplication |
| Q10 | **B** | Argo CD / GitOps |
| Q11 | **A** | Prometheus / supervision |
| Q12 | **B** | Dépannage par les journaux |

## Note d'évaluation
Le QCM original transmis par Aurélia le 27/11/2026 comprend **5 questions** portant sur : ressources matérielles conteneurs vs VM, rôle Kubernetes, définition Pod, kubectl CLI et `kubectl create`. Cette proposition couvre une gamme plus représentative des thèmes de la formation, **sans prétendre interroger les 44 rubriques individuellement**. Relire les libellés, vérifier les réponses, et choisir entre QCM original ou version adaptée **avant transmission**. L'entreprise demande au moins cinq questions et leurs réponses correctes.

## Échéance
L'organisme demande retour la semaine du 30/11/2026 au 06/12/2026 ; le QCM doit être utilisable dans Digiforma à 16h le dernier jour, le 09/12/2026. Les participants devront également remplir le questionnaire de satisfaction avant 17h.
