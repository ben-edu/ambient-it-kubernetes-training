# Script oral FR — J1-PM-04
[DRAFT] 50 min, dont 40 min d'activité participant ; minutage prévu non mesuré. Les crochets indiquent les gestes du formateur. Ne pas exécuter maintenant ; attendre snapshot puis répétition autorisée. Garder la VM dédiée et le terminal J1-PM-03.

## S54 — 15:05–15:10 (5 min)
[0–2 min : montrer les images à gauche, puis les trois nœuds et leurs magasins.]
« Nous avons créé un cluster et compris ses composants. Ce matin, notre application tournait déjà avec Docker. Nous allons reprendre les mêmes fonctions : Catalogue affiche les produits, Commandes calcule le prix d'une commande. Nous ne changeons pas le code. Nous allons changer son environnement d'exécution. »
« Les images sont dans le moteur Docker de notre VM. Mais les nœuds K3s ont chacun leur runtime containerd et leur propre magasin d'images. Une image visible avec docker images sur la VM n'est pas automatiquement disponible à l'intérieur de chaque nœud. »
[2–4 min : suivre les trois flèches.]
« Ce matin, nos builds ont utilisé des tags class-*. Pour Kubernetes, nous utilisons les références golden 1.0 préchargées et vérifiées, sans remplacer le lock. Dans un environnement habituel, les nœuds peuvent récupérer une image depuis un registre. Ce matin, nous avons justement vu le rôle d'un registre. Pour notre premier TP Kubernetes, nous allons importer les deux images locales v1.0 dans chaque nœud. Ainsi le placement ne dépendra pas d'un accès au registre local du matin. Notre manifeste utilise imagePullPolicy: Never : le runtime doit trouver l'image localement. Ce choix est spécifique au laboratoire, pas une recommandation générale de production. »
[4–5 min : question.]
« Si le Scheduler choisit l'agent 1 et que l'image n'y est pas, que se passe-t-il ? » [Attendre ; le conteneur ne peut pas démarrer.] « Importer une image ne crée pas encore un Pod. Regardons ce que nous allons demander à Kubernetes. »

## S55 — 15:10–15:15 (5 min)
[0–2 min : montrer Deployment, ReplicaSet, Pod.]
« Nous allons créer deux objets Deployment : un pour Catalogue, un pour Commandes. Chaque Deployment demande une instance de son application. Il contient un modèle de Pod, avec notamment l'image et le port du conteneur. »
« Le Deployment gère un ReplicaSet. Le ReplicaSet cherche à maintenir le nombre de Pods demandé. Le Scheduler choisit un nœud pour un Pod non affecté et le kubelet fait lancer le conteneur. Nous avons retrouvé les composants de tout à l'heure. »
[2–4 min : suivre le diagramme, pointer le Service interne.]
« Un Pod est l'unité d'exécution que Kubernetes place sur un nœud ; ici, chaque Pod contient un seul conteneur applicatif. Le Service commandes fournit une adresse stable pour que Catalogue puisse contacter Commandes. Un Service métier et un objet Service Kubernetes sont deux notions différentes. Nous expliquerons le fonctionnement du Service au bloc suivant ; aujourd'hui nous l'utilisons comme dépendance interne. »
« Si un Pod disparaît, est-ce le Service ou le ReplicaSet qui cherche à rétablir le nombre demandé ? » [ReplicaSet.] « Le placement peut être différent d'une machine de laboratoire à l'autre. Deux nœuds logiques restent sur une seule VM. »
[4–5 min : annoncer TP.]
« Nous allons maintenant faire les opérations une à une. À chaque étape, vous observez le résultat avant de passer à la suivante. »

## S56 — 15:15–15:22 (7 min)
[0–2 min : faire ouvrir la fiche et rejoindre le dossier.]
« Gardez le terminal du cluster. Vérifiez le contexte et l'adresse de l'API : k3d-cloudshop-k8s et 127.0.0.1:16443. Si ce n'est pas le bon cluster, arrêtez-vous. Allez dans le dossier deploy indiqué. »
« Nous avons préparé import-images.sh pour éviter de recopier une longue boucle de commandes. Ce script vérifie le cluster, les trois nœuds Ready et les identifiants des deux images v1.0 enregistrés au départ. Il sauvegarde les deux images dans une archive temporaire amd64, les importe avec containerd dans les trois nœuds et vérifie les références. Il n'arrête pas nos conteneurs Docker du matin. »
[2–5 min : faire exécuter bash import-images.sh, surveiller les six confirmations.]
« Vous devez voir deux références pour chacun des trois nœuds, puis CLASS_IMAGES_IMPORTED. Notez le temps réel. Si une étape échoue, n'effacez rien et n'exécutez pas une seconde fois automatiquement. »
[5–7 min : faire vérifier compréhension.]
« Combien de Deployments avons-nous créés avec cet import ? Aucun. Nous avons préparé les images. Il nous faut maintenant un espace pour les objets de l'application. »

## S57 — 15:22–15:28 (6 min)
[0–2 min : pointer deux compartiments.]
« Kubernetes organise ses objets dans des namespaces. kube-system existe déjà : nous y avons vu CoreDNS et d'autres composants du cluster. Pour nos deux microservices, nous allons créer un namespace cloudshop. Ce n'est pas une nouvelle machine, ni une barrière de sécurité réseau à elle seule. C'est un périmètre logique pour les objets qui y appartiennent. Les Nodes, eux, ne sont pas dans un namespace. »
[2–4 min : montrer commande, laisser chaque participant exécuter.]
« Tapez kubectl create namespace cloudshop, puis kubectl get namespaces. Create crée un nouvel objet ; get permet de consulter. Si le namespace existe déjà, arrêtez-vous et signalez-le. Nous ne supprimons pas un namespace pour faire disparaître une erreur. »
[4–6 min : vérifier avec get pods.]
« Tapez kubectl get pods -n cloudshop. L'option -n choisit le namespace à consulter. Est-ce qu'un Pod CloudShop est déjà présent ? » [Attendu : aucun, relever état réel.] « Le namespace est prêt à recevoir notre application. »

## S58 — 15:28–15:37 (9 min)
[0–3 min : lire le fichier cat ../kubernetes/cloudshop-initial.yaml ; pointer les trois documents.]
« Regardez les documents séparés par trois tirets. Deux sont de type Deployment, un est de type Service. Dans le Deployment, replicas: 1 est notre consigne. Le bloc template décrit le Pod. Pour Catalogue, ORDERS_URL désigne http://commandes:8080. Les sélecteurs et labels relient les objets ; nous étudierons leur écriture en détail demain. »
« La readinessProbe consulte /health. Elle dit si le conteneur est prêt selon ce test local ; elle ne vérifie pas toute la chaîne de commande métier. Notez aussi imagePullPolicy: Never. Nous avons importé ces images pour cette raison. »
[3–5 min : chacun exécute apply.]
« Maintenant tapez kubectl apply -f ../kubernetes/cloudshop-initial.yaml. -f indique un fichier. Nous déclarons les objets que nous voulons. Notre fichier indique déjà namespace: cloudshop. Ne le modifiez pas pendant ce TP. »
[Attendre la sortie ; en cas d'erreur, arrêter et relever les objets éventuellement créés.]
[5–9 min : observer.]
« Tapez kubectl get deployments -n cloudshop, puis kubectl get pods -n cloudshop. Le retour created ne signifie pas que les conteneurs sont démarrés. Regardez READY et STATUS. Si un Pod est en ContainerCreating, laissez-lui un peu de temps. Si une erreur persiste, appelez-moi. »
« Nous avons maintenant demandé deux instances au total. Regardons où elles sont réellement exécutées. »

## S59 — 15:37–15:44 (7 min)
[0–2 min : faire observer les trois niveaux.]
« Tapez kubectl get rs -n cloudshop. rs est l'abréviation de ReplicaSet. Comparez les noms des deux Deployments, des ReplicaSets et des Pods. Le Pod créé par un ReplicaSet possède un nom généré ; ne recopiez pas un nom d'un autre stagiaire. »
[2–5 min : commandes dans la fiche.]
« Tapez kubectl get pods -n cloudshop -o wide. L'option wide ajoute la colonne NODE et l'adresse du Pod. Comptez les nœuds distincts des Pods Ready ; ce n'est pas le nombre de Pods. Relevez les nœuds réellement utilisés. Si les deux Pods sont sur des nœuds différents, vous avez observé une répartition multi-nœud logique. S'ils sont sur le même, ce n'est pas une erreur de déploiement. Notez-le : le placement n'est pas imposé par notre fichier. Nous reprendrons la répartition quand nous augmenterons le nombre de réplicas. »
[5–7 min : décrire un Deployment.]
« Tapez kubectl describe deployment catalogue -n cloudshop. Describe fournit davantage de détails, notamment les conditions et événements. Repérez la version d'image et le nombre de réplicas disponibles. Si le Pod n'est pas Ready, nous regarderons ses événements et ses logs avec votre nom de Pod réel. »
« Deux Pods prêts sont nécessaires, mais la boutique sait-elle passer une commande ? Vérifions cela. »

## S60 — 15:44–15:50 (6 min)
[0–2 min : suivre visuellement le flux Catalogue → Service commandes → Commandes.]
« Nous n'avons pas encore créé de Service Catalogue. Le test démarre à l'intérieur de son Pod. Il contacte Catalogue sur son adresse locale, puis notre application appelle Commandes par le nom du Service interne. Nous allons utiliser un petit programme de vérification fourni ; vous n'avez pas à écrire de Python. »
« Prédisez le total : deux claviers à vingt-cinq euros. Quelle valeur en centimes attend-on ? » [Attendre ; 5000.] 
[2–5 min : chacun exécute bash check-order.sh.]
« Le script utilise kubectl exec pour exécuter la vérification dans le Pod Catalogue. Il vérifie la résolution du nom commandes, le health de Commandes, trois produits et une commande simulée. Il contrôle le total et la version de Commandes. Il peut réessayer brièvement une erreur réseau ou un 503, parce que la commande est simulée et ne persiste aucune donnée métier. Pour un vrai paiement, une répétition automatique de POST ne se fait pas sans garanties d'idempotence. »
« Relevez l'adresse DNS et le résultat ORDER_HTTP. Si vous obtenez CLASS_CLOUDSHOP_INTERNAL_PASS, la chaîne testée a fonctionné. Si ce n'est pas le cas, arrêtez-vous ; ne recréez pas les objets. »
[5–6 min : préciser limite.]
« Cette preuve est interne au cluster. Elle ne prouve pas l'accès depuis votre navigateur. Nous allons d'abord retrouver les traces de la commande. »

## S61 — 15:50–15:55 (5 min)
[0–2 min : faire exécuter les deux logs.]
« Avec kubectl logs, nous lisons les journaux de la sortie standard et d'erreur du conteneur. Ce ne sont pas encore des traces distribuées OpenTelemetry, que nous verrons le troisième jour. Exécutez les deux commandes de la fiche. Cherchez POST /api/orders dans Catalogue et POST /internal/orders dans Commandes, avec le statut 200. Les probes /health peuvent aussi apparaître. Si nécessaire, nous regardons davantage de lignes. »
[2–4 min : exec.]
« Maintenant tapez kubectl exec -n cloudshop deploy/catalogue -- hostname. Exec demande de lancer une commande dans le conteneur ; les deux tirets séparent les options de kubectl de la commande à exécuter. Le nom retourné correspond normalement au nom du Pod. Ce n'est pas le nom de notre VM. »
« Quelle différence entre logs et exec ? » [Lire les messages existants / exécuter une commande.] 
[4–5 min : contrôle de groupe.]
« Nous avons déployé notre application et contrôlé une commande interne. Gardez les objets et le terminal. Dans la suite, nous allons créer un Service pour Catalogue, ouvrir un accès local depuis notre navigateur et augmenter le nombre d'instances de Commandes. »
[Noter temps réels, placements, succès/écarts et réponses ; ne pas déclarer un PASS sans sorties.]

[C04b] Début S56 : faire exécuter le test de fichier et guard de la fiche avant cluster-info. Aucun changement de manifeste ou d'image. Si critère multi-nœud non observé à S59, noter séparément et revoir S67/S71.
