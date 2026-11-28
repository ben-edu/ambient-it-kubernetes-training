# Script oral FR — J1-PM-03
[DRAFT] 30 min, questions et manipulations incluses. Aucun lancement de VM maintenant. Les stagiaires gardent le terminal et le cluster identifiés au bloc précédent.

## S47 — 14:35–14:39 (4 min)
[0–1 min : montrer le côté bleu, puis le côté vert ; rappeler S41.]
« Nous avons maintenant un cluster et trois nœuds. Qui prend les décisions et qui fait réellement tourner l'application ? Regardez les deux parties de ce dessin. À gauche, le plan de contrôle, le control plane. À droite, des exemples de nœuds qui exécutent des charges. Dans notre laboratoire, le server K3s contient le plan de contrôle et peut aussi héberger des Pods. Les deux agents exécutent des charges. »
[1–3 min : pointer API, engrenage et repère de position.]
« L'API Server est la porte d'entrée de Kubernetes. Kubectl et les composants échangent des informations avec cette API. Le Controller Manager regroupe des contrôleurs : ils observent les objets et agissent pour rapprocher l'état réel de la consigne. Le Scheduler examine les Pods qui n'ont pas encore de nœud et choisit un nœud adapté. Il ne lance pas lui-même les conteneurs. »
[3–4 min : interroger une personne.]
« Qui choisit le nœud ? Et qui cherche à maintenir trois réplicas d'un Deployment ? » [Scheduler ; contrôleurs via Deployment/ReplicaSet.] « Pour prendre ces décisions, il faut une mémoire de l'état du cluster. »

## S48 — 14:39–14:43 (4 min)
[0–2 min : pointer les deux magasins, puis API.]
« Dans Kubernetes classique, etcd conserve les données des objets du cluster, par exemple la définition d'un Deployment et l'état d'un Pod. C'est un magasin clé-valeur. Les clients et contrôleurs utilisent normalement l'API, pas directement la base. »
« Notre laboratoire utilise K3s avec un seul server. En l'absence de configuration d'un autre datastore, K3s utilise SQLite via sa couche de compatibilité Kine. C'est le choix attendu dans notre configuration ; nous le confirmerons pendant la répétition. K3s peut aussi utiliser etcd ou d'autres datastores. Ne cherchez donc pas obligatoirement un Pod etcd dans kube-system. K3s intègre ses composants de contrôle dans son processus. »
[2–4 min : demander la distinction.]
« Est-ce que cette base contient automatiquement les commandes des clients CloudShop ? Non. Elle conserve les objets de Kubernetes, pas automatiquement les données métier de notre application. La persistance des données métier et PostgreSQL seront étudiés le troisième jour. »
« Nous avons parlé des décisions et de leur état. Maintenant, allons dans un nœud. »

## S49 — 14:43–14:47 (4 min)
[0–2 min : suivre les flèches kubelet, CRI, containerd, Pod.]
« Sur un nœud, le kubelet observe les Pods qui lui sont attribués. Il demande au runtime de préparer et démarrer les conteneurs nécessaires. CRI est l'interface entre Kubernetes et un runtime compatible. Dans notre K3s, le runtime est containerd. Docker héberge les conteneurs qui représentent nos nœuds ; à l'intérieur de ces nœuds, containerd exécute les conteneurs des Pods. »
« Le kubelet rapporte également leur état à l'API et surveille leur fonctionnement. Un Pod peut contenir un ou plusieurs conteneurs ; ici nous en représentons un. »
[2–4 min : pointer la ligne réseau.]
« Le réseau a d'autres rôles. Kube-proxy, dans notre architecture par défaut, participe au fonctionnement des Services ; le CNI assure la connectivité des Pods. CoreDNS fournit la résolution de noms. Nous détaillerons ces notions dans les TP de réseau. »
« Si le Scheduler a choisi un nœud, qui contacte le runtime ? » [kubelet.] « Voyons maintenant comment une demande part de notre terminal. »

## S50 — 14:47–14:51 (4 min)
[0–2 min : suivre la flèche du haut.]
« Lorsque je tape kubectl get nodes, kubectl lit sa configuration et contacte le serveur API avec les informations de connexion et d'identité. Le serveur vérifie qui je suis, c'est l'authentification, puis si j'ai le droit de lire la liste des nœuds, c'est l'autorisation. Dans ce cas, il s'agit d'une lecture. »
« L'API renvoie les objets Node et kubectl les présente sous forme de tableau. Les informations viennent de l'état connu par l'API, éventuellement servi par son cache. Ce n'est pas kubectl qui se connecte à chacun des nœuds pour demander ses informations. »
[2–4 min : suivre le retour, laisser prédire.]
« Est-ce que cette demande crée un Pod ? Est-ce que le Scheduler doit trouver une machine ? » [Non.] « Les opérations de lecture passent par l'authentification et l'autorisation, mais pas par l'admission des opérations de création ou modification. Si je n'ai pas le droit, le serveur peut refuser la lecture. »
« Maintenant, imaginons une demande différente : déployer l'application. »

## S51 — 14:51–14:55 (4 min)
[0–1 min : montrer la commande d'exemple ; ne pas exécuter.]
« Ici, app.yaml est un nom d'exemple et non un fichier à lancer. Le vrai manifeste sera fourni au bloc suivant. Imaginons qu'il décrit un Deployment CloudShop. Avec kubectl apply, nous demandons de créer ou mettre à jour cet objet. L'API contrôle notre identité, nos droits, les règles d'admission et la validité des données. Si l'écriture réussit, l'état souhaité est enregistré. »
[1–3 min : suivre le bus API, puis chacun des trois rôles.]
« Les contrôleurs observent les changements via l'API. Le Deployment et le ReplicaSet conduisent à la création des objets Pod nécessaires. Le Scheduler repère un Pod sans nœud, choisit une destination selon les contraintes et enregistre son affectation via l'API. Le kubelet du nœud concerné observe cette affectation, demande au runtime de lancer le conteneur, et rapporte l'état. »
« Ce n'est pas une chaîne de messages directs entre Scheduler et kubelet. Chacun observe les objets et agit via l'API. Plusieurs boucles travaillent en parallèle. Le retour de kubectl ne garantit pas que le conteneur démarre, ni que l'application répond. Une image manquante ou un manque de ressources peuvent empêcher la convergence. »
[3–4 min : question.]
« Quelle différence entre une écriture acceptée et un Pod Ready ? » [Objet enregistré vs exécution et readiness.] « Nous allons vérifier quelques éléments de notre cluster, sans encore déployer l'application. »

## S52 — 14:55–15:00 (5 min)
[0–1 min : vérifier le terminal dédié ; si contexte inconnu, reprendre la fiche S44.]
« Avant de commencer, vérifiez que vous êtes toujours dans le terminal qui utilise notre kubeconfig dédié. Exécutez d'abord la garde de la fiche, qui contrôle localement le contexte et l'adresse avant les lectures API. Avec kubectl config current-context, retrouvez k3d-cloudshop-k8s. Avec kubectl cluster-info, vérifiez l'adresse locale. Ne continuez pas si elle est différente. »
[1–3 min : faire lancer les deux commandes, une à la fois.]
« Tapez kubectl get --raw /version. L'option raw demande la réponse brute de ce chemin de l'API, ici /version. Repérez gitVersion : c'est la version renvoyée par le serveur. »
« Maintenant, kubectl auth can-i list nodes. Nous demandons à Kubernetes si notre identité actuelle peut lister les nœuds. C'est une demande d'évaluation de droit, pas une modification des rôles ni des workloads. Notez la réponse yes ou no. Avec le kubeconfig du laboratoire, nous attendons yes, mais nous notons votre résultat réel. »
[3–5 min : correction et questions.]
« Quelle différence entre ces deux réponses ? La première montre une réponse de version ; la deuxième interroge un droit. Une version affichée ne prouve pas tous les droits ni le bon fonctionnement de toutes les applications. »
[Si erreur, arrêter et diagnostiquer ; pas d'élévation de droits.] « Nous allons maintenant observer où tournent les Pods système. »

## S53 — 15:00–15:05 (5 min)
[0–2 min : chacun lance la première commande.]
« Tapez kubectl get nodes -o wide. L'option -o wide affiche davantage de colonnes. Repérez CONTAINER-RUNTIME. Quel runtime est indiqué pour les nœuds ? »
[2–4 min : seconde commande.]
« Tapez kubectl get pods -n kube-system -o wide. Nous restons dans kube-system, mais cette fois nous voyons aussi la colonne NODE. Retrouvez la ligne CoreDNS et le nœud associé. Si plusieurs Pods CoreDNS existent, relevez les lignes. Le placement peut différer d'une VM à l'autre. Ne comparez pas les noms complets ou les adresses comme s'ils étaient imposés. »
[4–5 min : chacun donne une observation ; synthèse.]
« Nous avons maintenant observé le client, le serveur API, les nœuds, leur runtime et la localisation d'un Pod système. Nous n'avons pas encore observé la création d'un Pod applicatif par un Deployment. Ce sera notre prochain TP : déployer CloudShop. Gardez le cluster et le terminal ouverts. »
[Noter résultats, durées et blocages. Ne pas déclarer PASS avant preuves.]
