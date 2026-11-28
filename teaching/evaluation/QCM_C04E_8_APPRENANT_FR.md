# QCM Kubernetes — proposition 8 questions
Une seule bonne réponse par question. Répondre individuellement dans Digiforma ; ne pas lancer les commandes proposées. Durée indicative 12 min accès/dépôt compris, à vérifier. 
1. Quelle différence entre une image et un conteneur ?
   - A. Une image est un modèle ; un conteneur est une instance de cette image.
   - B. Un conteneur est toujours une machine virtuelle complète.
   - C. Une image ne peut exister que si un conteneur tourne.
   - D. Une image et un conteneur sont exactement le même objet.
2. Un Deployment demande trois réplicas, puis un Pod disparaît. Que cherchent à faire ses contrôleurs ?
   - A. Créer automatiquement trois nouvelles machines physiques.
   - B. Augmenter toujours le nombre souhaité à quatre.
   - C. Rétablir le nombre de réplicas souhaité si les ressources le permettent.
   - D. Transformer le Service en base de données.
3. À quoi sert un Service ClusterIP ?
   - A. Construire une image Docker.
   - B. Fournir un point d'accès stable à l'intérieur du cluster vers les destinations sélectionnées.
   - C. Assurer à lui seul une exposition publique sur Internet.
   - D. Stocker les fichiers d'un Pod après sa suppression.
4. Si une ConfigMap est utilisée comme variable d'environnement et que sa valeur change, que se passe-t-il normalement dans un conteneur déjà lancé ?
   - A. Sa variable change automatiquement sans redémarrage.
   - B. La ConfigMap devient un Secret.
   - C. Le cluster doit être réinstallé.
   - D. Sa variable reste inchangée jusqu'au démarrage d'un nouveau conteneur avec cette configuration.
5. Quel principe décrit GitOps avec Argo CD ?
   - A. Décrire l'état souhaité dans Git et le synchroniser avec Kubernetes selon la politique configurée.
   - B. Modifier à la main chaque Pod sans garder de référence.
   - C. Utiliser uniquement des images locales sans dépôt Git.
   - D. Remplacer Kubernetes par un dépôt Git.
6. Qu'est-ce qui prouve le transfert d'une nouvelle donnée vers le Standby PostgreSQL dans notre scénario ?
   - A. Le nom stable d'un Pod StatefulSet.
   - B. Deux PVC en état Bound.
   - C. Une transaction unique écrite après le démarrage du streaming, puis la même valeur lue sur le Standby.
   - D. Deux Pods affichés Ready, sans interrogation SQL.
7. Quel rôle joue Prometheus dans notre plateforme ?
   - A. Créer automatiquement les traces de toutes les requêtes métier.
   - B. Collecter et interroger des métriques ; Grafana peut les visualiser.
   - C. Remplacer les PVC et répliquer les données PostgreSQL.
   - D. Stocker les images Docker.
8. Le Catalogue ne parvient plus à contacter Commandes. Quelle première action est la plus pertinente ?
   - A. Supprimer tous les Pods du cluster.
   - B. Désactiver toutes les protections réseau.
   - C. Réinstaller Docker.
   - D. Observer le Service, ses destinations et les logs pour vérifier les hypothèses avant de modifier.
