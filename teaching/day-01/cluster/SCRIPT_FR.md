# Script oral FR — J1-PM-02
[DRAFT] 45 min incluant interaction et TP. Les durées sont des budgets, pas des mesures. VM de formation isolée ; pas de commandes d'installation pendant CLASS. Aucune commande à lancer maintenant.

## S40 — 13:50–13:55
[0–1 min : montrer les trois symboles.]
« Tout à l'heure, nous avons parlé d'un orchestrateur. Nous allons maintenant l'utiliser. Kubernetes définit le fonctionnement du cluster et ses objets. K3s est une distribution de Kubernetes, conçue pour être plus légère à installer et à exploiter. Nous allons retrouver les mêmes notions Kubernetes : les nœuds, les Pods, les Services et les Deployments. »
[1–3 min : montrer k3d vers K3s et Docker.]
« K3d, lui, n'est pas une nouvelle distribution de Kubernetes. C'est un outil qui lance des nœuds K3s sous forme de conteneurs Docker. C'est très utile pour un laboratoire, parce que nous pouvons créer plusieurs nœuds sur une seule VM. Docker héberge les conteneurs des nœuds ; K3s utilise containerd à l'intérieur pour les conteneurs des Pods. Ce sont deux niveaux différents. Kubectl sera notre client pour envoyer des demandes à Kubernetes. »
[3–5 min : question, laisser deux réponses.]
« Lequel crée les nœuds de notre laboratoire ? Lequel nous permettra de demander la liste des nœuds ? » [k3d puis kubectl.] « Très bien. Regardons à quoi va ressembler la VM. »

## S41 — 13:55–14:00
[0–2 min : pointer VM, Docker, réseau k3d, puis chaque node.]
« Nous avons toujours notre VM Ubuntu. Les conteneurs CloudShop du matin restent présents, en dehors du cluster. Dans cette même VM, k3d crée trois conteneurs qui correspondent à trois nœuds Kubernetes : un server et deux agents. Le server contient les composants de gestion, le control plane, et peut aussi exécuter des charges dans notre configuration. Les agents exécutent des charges. Nous allons détailler ces rôles dans la prochaine séquence. »
[2–4 min : pointer serverlb et flèche API.]
« Il existe aussi un conteneur supplémentaire, serverlb. Il facilite l'accès à l'API du cluster. Ce n'est pas un quatrième nœud Kubernetes. L'API est accessible depuis cette VM sur 127.0.0.1, port 16443. Nous ne la publions pas sur Internet. Attention : les trois nœuds partagent le CPU, la mémoire et le disque de la même VM. »
[4–5 min : question.]
« Dans notre topologie, parmi les quatre conteneurs k3d principaux, combien de nœuds devons-nous trouver avec kubectl ? » [Trois ; le quatrième est serverlb.] « Nous allons maintenant lire la configuration qui décrit notre laboratoire. »

## S42 — 14:00–14:05
[0–2 min : montrer les champs et pointer les illustrations.]
« Pour créer ce cluster, nous pourrions utiliser une longue commande avec beaucoup d'options. Nous avons choisi un fichier YAML : cluster.yaml. Le nom cloudshop-k8s désigne notre cluster. servers: 1 demande un nœud server et agents: 2 demande deux nœuds agents. Le fichier fixe également l'image K3s utilisée. »
[2–4 min : ouvrir la fiche et montrer la suite du fichier, sans demander de modifier.]
« kubeAPI indique l'adresse et le port de l'API. Ici l'adresse est locale à notre VM. wait et timeout règlent l'attente de k3d. Les deux options kubeconfig sont à false : nous ne voulons pas que k3d modifie automatiquement notre configuration Kubernetes par défaut. Nous allons créer un fichier de connexion dédié. Ce YAML est lu par k3d, ce n'est pas un manifeste à envoyer avec kubectl apply. »
[4–5 min : prédiction.]
« Si je mets agents à 3, combien de nœuds demanderais-je au total avec un server ? » [Quatre.] « Pour notre TP, gardez le fichier fourni sans modification. Nous allons d'abord contrôler le point de départ. »

## S43 — 14:05–14:15
[0–3 min : faire ouvrir une session dédiée sur la VM, aller dans le dossier du TP, lister cluster.yaml et lire le fichier. Les stagiaires exécutent eux-mêmes.]
« Placez-vous dans le dossier indiqué. Lisez le fichier avec cat. Puis lancez bash preflight.sh. Ce petit script ne crée rien : il vérifie que nous sommes sur le bon type de VM, que Docker est local, que le port est libre, que le cluster et le fichier de connexion n'existent pas encore et que nous avons une marge de ressources. Les conteneurs du matin peuvent rester actifs. Si vous ne voyez pas CLASS_CLUSTER_PREFLIGHT_OK, arrêtez-vous et appelez-moi. »
[3–7 min : ne poursuivre que si le contrôle est OK.]
« Tapez maintenant k3d cluster create --config cluster.yaml. L'option config indique simplement le fichier que k3d doit lire. Nous demandons une création : cette commande modifie notre VM en créant des conteneurs et un réseau de laboratoire. »
[Les stagiaires lancent une seule fois ; noter début/fin, laisser k3d travailler. Pendant l'attente, demander de retrouver les rôles. Si échec, conserver état et logs ; pas de relance automatique.]
[7–10 min : lire les résultats.]
« Lorsque la commande se termine, tapez k3d cluster list, puis docker ps. Identifiez les nouveaux conteneurs et ceux du matin. Le message de succès de k3d indique que la création s'est terminée ; il ne signifie pas que tous les Pods système sont déjà prêts. Nous allons vérifier cela séparément. »

## S44 — 14:15–14:23
[0–2 min : montrer client, document verrouillé, API.]
« Kubectl ne devine pas quel cluster nous voulons administrer. Il lit un fichier kubeconfig, qui indique le serveur API, les informations de confiance TLS, l'identité utilisée pour la connexion et le contexte. Ce fichier peut donner des droits très importants. Nous ne l'affichons pas, nous ne le transmettons pas et nous ne le mettons pas dans Git. »
[2–5 min : faire exécuter, une ligne à la fois, dans le même terminal. Préflight doit avoir vérifié l'absence du fichier ; ne jamais écraser un fichier existant.]
« umask 077 limite les droits des nouveaux fichiers. La commande k3d kubeconfig get cloudshop-k8s récupère la configuration ; le signe supérieur l'enregistre dans notre fichier dédié. set -C, dans cette sous-session, empêche d'écraser un fichier existant ; si une erreur apparaît, on s'arrête. Nous exportons KUBECONFIG pour indiquer à kubectl ce fichier, dans ce terminal. Ce n'est pas une configuration globale de tous nos terminaux. »
[5–8 min : vérification.]
« Avant de contacter l'API, vérifiez le fichier dédié et exécutez la garde de la fiche. Si le test ou le script échoue, arrêtez-vous. Le contexte est le nom de notre destination, pas à lui seul une preuve d'isolation. Tapez kubectl config current-context. Vous devez retrouver k3d-cloudshop-k8s. Puis kubectl cluster-info. L'adresse du control plane doit être celle de notre laboratoire : https://127.0.0.1:16443. Si vous avez une autre adresse ou un autre contexte, arrêtez-vous. Nous ne lançons jamais de commande de modification vers un cluster non identifié. Maintenant que nous connaissons notre destination, observons les nœuds. »

## S45 — 14:23–14:30
[0–2 min : commande courte, chacun exécute.]
« Tapez kubectl get nodes. Get signifie consulter. Nous demandons la liste des objets Node au serveur API. Regardez NAME, STATUS, ROLES et VERSION. Combien de lignes correspondent à nos nœuds ? »
[2–5 min : laisser chacun retrouver server et agents ; comparer à l'extrait historique.]
« Le server porte le rôle control-plane. Pour les deux agents, la colonne ROLES peut afficher none. Cela ne veut pas dire qu'ils ne servent à rien : ils sont capables d'exécuter des Pods. Ready signifie que le nœud est considéré prêt, pas que toutes les applications fonctionnent déjà. Si NotReady persiste, signalez-le ; n'effacez rien. »
[5–7 min : contrôle de groupe.]
« Comparez k3d cluster list, docker ps et kubectl get nodes : nous avons trois vues différentes du même laboratoire. Quelle commande montre les conteneurs Docker ? Quelle commande montre les objets Node Kubernetes ? Notez les trois noms et leur statut. Vous avez créé un cluster, mais nous n'avons pas encore déployé CloudShop. »

## S46 — 14:30–14:35
[0–2 min : afficher les icônes et commande.]
« Kubernetes lance aussi des composants nécessaires au fonctionnement du cluster. Tapez kubectl get pods -n kube-system. L'option -n choisit le namespace, c'est-à-dire un groupe logique d'objets. Repérez CoreDNS, le stockage local, metrics-server et Traefik. La présence d'un Pod metrics-server ne garantit pas encore que les mesures sont disponibles. Nous vérifierons séparément si nous pouvons les exploiter pour l'autoscaling. Certains Jobs d'installation se terminent normalement : Completed est un état attendu pour un Job terminé. Un Pod Running n'est pas forcément prêt ; regardez READY. »
[2–4 min : chaque stagiaire relève une ligne. Ne pas exiger top nodes à ce moment.]
« Si un composant est encore en cours de démarrage, attendez un peu et relisez son état. Si cela persiste, nous regarderons les événements et les logs avec le formateur. Avant de poursuivre vers le déploiement CloudShop, il faut au moins que CoreDNS et le provisioner local soient disponibles ; une erreur système non expliquée reste à traiter. »
[4–5 min : synthèse.]
« Nous avons créé les nœuds et connecté notre client. Mais quel composant reçoit la demande kubectl ? Qui choisira le nœud d'un Pod ? C'est précisément ce que nous allons comprendre maintenant. Gardez le cluster et le terminal ouverts. Ne supprimez rien. »
[Noter temps réels, état de chacun et blocages. Suite J1-PM-03.]

[C04b, conduite S43/S45] Lire le lock avant création avec am.sh retained puis preflight. Les conteneurs auxiliaires éventuels ne sont pas des nodes ; compter les trois objets Node réels. Version du lab épinglée, pas présentée comme la dernière version stable amont. Voir [fiche commandes](../COMMANDS_PM_FR.md).
