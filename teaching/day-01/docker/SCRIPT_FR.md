# J1-AM-04 — script oral complet
[DRAFT] Actions entre crochets. Temps réservés à manipulation et questions, ne pas lire continuellement. Aucun nouveau test prétendu exécuté. 

## S16 — 10:00–10:04 — architecture
[Montrer terminal, daemon, containerd, shim/runtime et processus sur noyau.]
« Nous allons maintenant transformer nos schémas en une application qui tourne. Quand je tape une commande Docker, je parle à un client, le Docker CLI. Ce client envoie une demande à un service appelé dockerd, le daemon Docker. Il gère notamment les images, les conteneurs et leurs réseaux. Il s'appuie sur containerd pour gérer le cycle de vie des conteneurs. Ensuite, un runtime bas niveau, généralement runc, prépare le processus isolé avec les mécanismes du noyau Linux. Un shim permet notamment de suivre le processus. Ce dessin est volontairement simplifié : runc intervient pour créer ou gérer le conteneur, il ne reste pas nécessairement un programme en permanence entre le client et l'application. »
« Un conteneur Linux n'est pas une petite machine virtuelle complète : les processus partagent le noyau de l'hôte, avec de l'isolation et des limites possibles. Docker fournit une expérience de gestion complète ; containerd gère le cycle de vie et les images selon la configuration ; runc est un runtime OCI de bas niveau. Plus tard, Kubernetes pourra utiliser un runtime compatible avec son interface sans utiliser Docker CLI pour lancer chaque conteneur. »
[Question.] « Est-ce que la commande docker est elle-même notre application ? » [Non, client de gestion.] « Très bien. Voyons maintenant ce que Docker doit récupérer avant de démarrer CloudShop. »

## S17 — 10:04–10:09 — image, conteneur, registre
[Pointer registre, couches, deux instances.]
« Une image est un artefact qui contient les fichiers nécessaires au lancement : environnement d'exécution, dépendances, code et paramètres par défaut. Elle est composée de couches réutilisables. Quand nous démarrons un conteneur, Docker utilise cette image et ajoute une couche propre au conteneur pour les écritures. Regardez : deux conteneurs peuvent utiliser la même image, mais ce sont deux instances différentes. Ils n'ont pas le même identifiant et leur couche écrivable est distincte. »
« Un registre permet de stocker et distribuer des images. Le tag est un nom de référence qui peut changer ; le digest identifie un contenu ou manifeste précis. On ne confond pas non plus l'identifiant local d'image et celui du conteneur. »
[Question.] « Si je télécharge seulement une image, est-ce que la boutique tourne déjà ? » [Non.] « Non. Pull récupère l'image ; run crée et démarre un conteneur. Start redémarre un conteneur qui existe déjà. Nous allons le constater. Nous avons préparé le code et une image CloudShop pour ne pas perdre du temps à programmer ou installer les outils. Nous ferons d'abord un vrai pull d'une image publique. » [Distribuer TP, confirmer accès.]
 
## S18 — 10:09–10:16 — A et B
[Montrer A, faire une démonstration, laisser chacun exécuter pull.]
« Exécutez d'abord le garde am.sh start dans la fiche. S'il échoue, ne lancez rien. Puis tapez docker pull python:3.12-slim-bookworm. Regardez les messages de téléchargement, ou les couches déjà présentes. Cela nous dit si Docker doit récupérer des données ou s'il peut réutiliser le cache. Ensuite, docker image ls python permet de voir l'image. Nous allons utiliser l'image CloudShop préparée, pas démarrer Python tout seul. Vérifiez avec la commande inspect du TP que cette image est disponible. Si elle manque, dites-le-moi : n'utilisez pas une autre version. »
[Si réseau indisponible : « Le pull n'a pas réussi ici ; nous utilisons l'image préparée. Ce n'est pas un téléchargement réussi. »]
« Avant de lancer l'application, vérifions le nom et le port. docker ps -a montre aussi les conteneurs arrêtés ; ss indique les ports en écoute. Si un conteneur de ce nom existe, arrêtez-vous et signalez-le-moi. »
[Montrer B ; vérifier absence de collision, exécuter run.]
« Dans cette commande, -d lance en arrière-plan. Le nom nous permet de retrouver le conteneur. Le label identifie les ressources de formation. --pull=never demande de garder l'image locale préparée. Avec -p, nous associons le port 18080 de la machine au port 8080 du programme, uniquement sur l'adresse de boucle locale. Le port n'est pas ouvert à tout Internet. La dernière partie indique l'image. »
« À vous. Notez l'identifiant et vérifiez docker ps. Est-ce que Up suffit à prouver que la commande fonctionne ? » [Non.] « On va le vérifier. » [Aider sans installer ni supprimer.]
 
## S19 — 10:16–10:23 — C
[Montrer client, mapping, application et résultat ; faire exécuter health.]
« Nous allons utiliser curl, qui envoie une requête HTTP. /health nous indique que le programme répond. Cela ne vérifie pas encore toutes les fonctions. Regardons ensuite /api/products. Vous devez retrouver nos trois produits. Maintenant, simulons une commande. Dans la dernière commande curl, -H indique que nous envoyons du JSON, -d fournit le produit P01 et la quantité deux. curl utilise alors POST. Le code HTTP est affiché à la fin grâce à -w. »
[Attendre, demander montant avant de révéler.] « Combien cela doit-il donner ? Cinquante euros, ou cinq mille centimes. Cherchez total_cents et order_instance. Ce dernier identifie le programme qui a répondu. »
[Si tunnel vérifié, montrer commande du TP sur poste navigateur.] « Le navigateur peut utiliser un tunnel SSH depuis votre poste : nous n'ouvrons pas de port public. Gardez la fenêtre du tunnel ouverte et utilisez l'adresse locale indiquée. Si cela ne fonctionne pas, gardez curl : nous vérifions la même fonction métier. » [Observer chacun. Pas de paiement réel.]
 
## S20 — 10:23–10:35 — D
« Nous allons apprendre quatre façons de regarder ce qui se passe. docker ps donne l'état et le port ; docker logs affiche les événements du programme. Avec --tail 10, nous ne demandons que les dix dernières lignes. Cherchez votre requête de commande et son statut. »
[Pause manipulation.]
« Avec docker exec, je lance une nouvelle commande dans un conteneur déjà démarré. Exécutez id, puis cat /app/VERSION. Nous vérifions l'utilisateur et la version sans modifier le code. Avec docker inspect, on lit les détails. Dans notre format, .Id est l'identifiant du conteneur, .Image celui de son image, .State.Status son état, .Config.User l'utilisateur configuré. Ces identifiants ne représentent pas la même chose. »
[Montrer puis faire exécuter shell.] « Maintenant docker exec -it cloudshop-monolith sh. -i garde l'entrée ouverte, -t crée un terminal. Nous sommes dans un shell supplémentaire. Tapez pwd et ls -l /app. Vous voyez les fichiers préparés. Ne les modifiez pas. Tapez exit. Est-ce que nous avons arrêté CloudShop ? Vérifiez docker ps. » [Non.] « Exactement. Nous avons quitté le shell, pas le processus principal. Si vous êtes en avance, vous pouvez observer la mémoire avec docker stats --no-stream, mais ce n'est qu'une mesure à un instant donné. »
 
## S21 — 10:35–10:45 — E et transition
[Demander prédiction avant d'afficher résultat attendu.]
« Nous allons arrêter seulement notre monolithe de laboratoire. Prédisez ce qui arrive à la page, au catalogue et à la commande. Nous avons une seule instance dans ce TP. »
[Noter ID avant ; exécuter stop, ps -a, inspect.]
« docker stop demande au processus principal de s'arrêter ; si nécessaire Docker peut terminer le processus après un délai. Le conteneur existe encore, mais il ne tourne plus. Regardez le code de sortie. Un code 137 ne prouve pas à lui seul un manque de mémoire. Nous vérifions aussi OOMKilled. »
[Exécuter curl après arrêt ; attendre résultats réels.] « Si la connexion échoue, c'est ce que nous attendons ici. 000 dans curl signifie qu'aucune réponse HTTP n'a été reçue, pas un code HTTP renvoyé par le serveur. Maintenant utilisez docker start, et non run. Vérifiez l'ID et l'état ; attendez le démarrage si nécessaire. Relancez la commande. »
[Correction collective, attendre 200 et total 5000.] « Nous avons retrouvé le même conteneur, si vos identifiants correspondent, et nous avons vérifié le retour de la fonction. Notez vos résultats. Nous laissons le monolithe en fonctionnement. »
« Nous savons maintenant récupérer une image, créer un conteneur, observer ce qu'il fait et l'arrêter ou le redémarrer. Mais si toutes nos fonctions sont dans un seul conteneur, nous les arrêtons ensemble. Nous allons maintenant construire et lancer Catalogue et Commandes séparément, puis vérifier la différence. »
[En cas de retard, supprimer le bonus et le shell interactif seulement si id/version exec et inspect réalisés ; conserver stop/reprise et vérification métier. Toute réduction est notée, pas de fausse réussite.]
