# QCM — proposition courte, non approuvée, non envoyée
Sélection de Q2, Q4, Q8, Q10, Q12 dans [banque du 27/11](../../evaluation/QCM_KUBERNETES_PROPOSITION_2026-11-27.md). 5 questions, 4 choix, 1 bonne réponse. Durée indicative 8 min accès/dépôt compris.
1. Quelle proposition décrit le mieux la différence entre une image et un conteneur Docker ?
   - A. Une image est un modèle ; un conteneur est une instance exécutée à partir de cette image
   - B. Une image est une VM complète ; un conteneur est un fichier ZIP
   - C. Une image existe uniquement pendant l'exécution
   - D. Un conteneur sert exclusivement à stocker des images
2. Que fait un Deployment Kubernetes lorsqu'un Pod qu'il gère disparaît, si le nombre de réplicas souhaité reste inchangé ?
   - A. Il supprime automatiquement tout le cluster
   - B. Il laisse forcément la capacité réduite jusqu'au lendemain
   - C. Ses contrôleurs cherchent à rétablir le nombre de réplicas désiré
   - D. Il transforme automatiquement le Pod en machine virtuelle
3. Quel est le rôle principal d'un PersistentVolumeClaim (PVC) ?
   - A. Définir les droits d'accès d'un utilisateur
   - B. Demander une capacité de stockage persistante selon les possibilités de la classe de stockage
   - C. Exposer un port HTTP au public
   - D. Démarrer un nouveau Control Plane
4. Quel principe décrit le mieux GitOps avec Argo CD ?
   - A. Copier manuellement les fichiers de chaque stagiaire sur tous les Pods
   - B. Maintenir l'état souhaité du cluster décrit dans Git et synchroniser cet état avec Kubernetes
   - C. Utiliser uniquement des images Docker locales sans registre
   - D. Remplacer Kubernetes par un dépôt Git
5. Lorsqu'un Pod fonctionne mal, quelle commande permet de consulter les journaux d'un conteneur du Pod ?
   - A. kubectl delete node
   - B. kubectl logs NOM_DU_POD (ou avec -c si nécessaire)
   - C. kubectl scale --replicas=0
   - D. docker build -t nom .
