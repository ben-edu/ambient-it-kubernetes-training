# Script oral FR — J2-AM-04 (S96–S105)
[DRAFT] 50 minutes prévues ; à chronométrer. 20 théorie, 30 manipulation/observation/correction. Les schémas ne sont pas des captures. Terminal B VM dédiée ; A réservé au port-forward. Ne pas lancer le parcours pendant conception.

## S96 — 10:35–10:40
[0–1 min : pointer Catalogue et les trois Pods Commandes.]
« Nous avons maintenant un Catalogue et trois Pods Commandes. Chaque Pod a sa propre adresse IP. Si un Pod est remplacé, son adresse peut changer. Imaginez que Catalogue ait besoin de connaître les trois adresses et de les modifier chaque fois qu'un Pod disparaît. Ce serait fragile. »
[1–3 min : suivre la flèche vers le Service.]
« Nous utilisons donc un objet Service nommé commandes. Dans notre namespace cloudshop, Catalogue appelle le nom commandes sur le port 8080. Le DNS du cluster résout normalement ce nom vers l'adresse ClusterIP du Service. Cette adresse est une adresse virtuelle interne, stable pendant la vie du Service. Le Service sélectionne les Pods qui portent app=commandes. Nous avons déjà vu ces labels. Les EndpointSlices décrivent les destinations et leurs conditions. Le mécanisme réseau du cluster dirige les connexions vers les destinations éligibles. »
[3–4 min : montrer port et targetPort.]
« Le champ port est le port proposé par le Service. TargetPort est le port du conteneur ou du Pod vers lequel on envoie le trafic ; ici, les deux sont 8080. Ils peuvent être différents. Le fait que le Service sélectionne trois Pods ne signifie pas que trois requêtes donnent toujours une requête à chaque Pod. »
[4–5 min : question.]
« Quelle adresse doit utiliser Catalogue : une IP d'un Pod Commandes ou le nom du Service ? » [Le nom du Service.] « Et un client qui se trouve en dehors du cluster peut-il normalement appeler une ClusterIP comme une adresse publique ? » [Non, elle est destinée à l'accès interne.] « Voyons maintenant comment accéder à un Service par un port de nœud. »

## S97 — 10:40–10:45
[0–2 min : montrer le client VM, puis agent-0/agent-1.]
« Un Service NodePort garde une ClusterIP et ajoute un port sur les nœuds Kubernetes. On peut alors envoyer une connexion à une adresse de nœud accessible et à ce port. La plage par défaut est 30000 à 32767 ; elle peut être modifiée par la configuration du cluster. Dans notre exercice, nous allons demander 30080. Le trafic sera dirigé vers Catalogue sur 8080 par le mécanisme réseau du Service. Le Pod n'est pas obligé d'être sur le nœud auquel le client se connecte, avec la politique de trafic externe Cluster par défaut. »
[2–4 min : délimiter le rectangle k3d.]
« Attention à notre environnement : nous sommes sur une VM Ubuntu qui contient des nœuds k3d sous forme de conteneurs Docker. L'adresse du nœud agent-0 n'est donc pas automatiquement l'adresse de la VM. Publier un port Docker sur la VM est une opération distincte. Nous ne la faisons pas. Nous testerons depuis la VM vers l'adresse privée du nœud sur le bridge Docker dédié. Selon les routes et les règles réseau, cela peut être possible ou non. »
[4–5 min : sécurité.]
« Une adresse privée ne signifie pas isolation garantie. Il faut vérifier que notre réseau de formation n'est pas routé vers des utilisateurs non autorisés. Le garde vérifie certaines conditions locales ; je dois valider l'isolation avant toute création. Si elle n'est pas établie, nous ne créons pas le NodePort. » [Question : un NodePort est-il automatiquement un port publié sur Internet ? Non ; mais il peut être accessible depuis un réseau qui atteint le nœud.]

## S98 — 10:45–10:50
[0–2 min : pointer client puis LB réalisé.]
« Avec un Service de type LoadBalancer, nous demandons à Kubernetes une entrée qui peut être utilisée par des clients extérieurs au réseau interne des Pods. L'objet seul ne crée pas magiquement un équipement réseau. Il faut un contrôleur ou un fournisseur capable de réaliser cette demande. Dans un cloud, ce peut être un load balancer du fournisseur, public ou privé selon la configuration. »
[2–3 min : montrer Service.]
« Souvent le Service LoadBalancer utilise aussi un NodePort, mais certaines implémentations permettent de ne pas allouer de NodePort et de diriger le trafic autrement. Le schéma représente un principe, pas une architecture imposée à tous les fournisseurs. La colonne EXTERNAL-IP peut rester en attente. Même une adresse attribuée ne prouve pas qu'un client sur Internet peut l'atteindre. »
[3–4 min : distinguer K3s et k3d.]
« K3s dispose de ServiceLB : selon sa configuration, il crée des charges de travail qui utilisent des ports sur les nœuds. Traefik utilise souvent un Service LoadBalancer dans K3s. Dans nos essais historiques, nous avions vu Traefik et des Pods svclb. Le conteneur serverlb de k3d qui nous donne notamment accès à l'API est autre chose. Ne confondons pas le LoadBalancer demandé par un Service avec le load balancer de l'environnement k3d. »
[4–5 min : question.]
« Si EXTERNAL-IP affiche une IP privée ou pending, est-ce une preuve d'accès à la boutique depuis Internet ? » [Non.] « Nous observerons le Service déjà présent, sans le modifier ni en créer un nouveau. »

## S99 — 10:50–10:55
[0–2 min : montrer DNS distinct du flux direct.]
« Un Service headless est différent. On le déclare avec type ClusterIP et clusterIP: None. Ce n'est pas un type API supplémentaire comme NodePort. Il n'y a pas d'adresse virtuelle de Service. Avec notre selector, le DNS peut renvoyer les adresses des Pods prêts. Le client peut ensuite ouvrir une connexion directement vers l'une des adresses obtenues. Il n'y a pas de proxy de Service qui répartit les connexions pour ce headless. »
[2–4 min : relier aux trois Pods.]
« Imaginez une application qui doit connaître précisément les différentes instances d'un composant. Elle peut utiliser un headless pour la découverte DNS. Nous en reparlerons avec les StatefulSets et les bases de données. Le DNS n'implémente pas une garantie de répartition égale : le client choisit l'adresse à utiliser, et peut mettre les réponses en cache. »
[4–5 min : question et transition.]
« Pour trois Pods Commandes prêts, quelles adresses attendons-nous dans la réponse DNS de notre headless : une IP virtuelle ou trois IP de Pods ? » [Trois IP de Pods, dans l'état prévu.] « Nous allons le vérifier, sans changer l'adresse commandes que Catalogue utilise normalement. »

## S100 — 10:55–11:00
[0–1 min : terminal B, dossier services.]
« Reprenons la VM de formation. Lancez bash guard-start.sh dans le dossier indiqué. Ce garde reprend les contrôles du bloc précédent, vérifie les quatre Pods et deux Services, les objets de configuration retirés, puis les noms et le port candidats de notre exercice. Il vérifie l'IP de agent-0 dans le bridge Docker et les publications de port connues. Il ne prouve pas à lui seul que personne d'extérieur ne peut atteindre cette IP. »
[1–2 min : lire les identités et lancer check-order.sh.]
« Notez le snapshot initial : noms/UID/IP des Pods et des Services. Regardez kubectl get svc -n cloudshop. Le test d'ordre interne utilisé hier vérifie le DNS commandes, les produits et une commande simulée. Relevez le résultat réel. »
[2–4 min : terminal A distinct, même environnement, lancer le script open-shop.]
« Dans le terminal A, utilisez le script open-shop.sh de J1. Le port-forward écoute seulement sur 127.0.0.1:18083. Dans le navigateur de la VM Ubuntu, ouvrez cette adresse, sélectionnez deux claviers et cliquez Commander. Ce tunnel passe par Kubernetes et sélectionne un Pod du Service Catalogue ; il ne démontre pas la répartition des connexions par le Service. »
[4–5 min : vérifier résultats.]
« Notez la réponse et l'instance si elles sont affichées. Si le navigateur est indisponible, distinguez l'accès UI du test interne. Gardez A ouvert si fonctionnel. Reprenons B. Si un contrôle initial ou l'isolation réseau échoue, arrêtez la partie mutation ; nous passons à l'observation. »

## S101 — 11:00–11:05
[0–2 min : seulement après validation isolation par le formateur. Si non établie, lire YAML et poser la question, ne pas créer.]
« Ouvrez nodeport.yaml. Kind Service, nom catalogue-nodeport, namespace cloudshop et label qui identifie ce TP. Nous demandons type NodePort. Le selector app=catalogue sélectionne le Pod déjà en place, pas un nouveau Pod. Le port Service et targetPort sont 8080 ; nodePort est 30080. »
[2–4 min : si autorisé, create puis lecture.]
« Tapez kubectl create -f nodeport.yaml. Create échoue si le nom existe déjà, ce qui évite de modifier un Service préexistant. Si vous obtenez une collision ou un refus, arrêtez-vous. Regardez kubectl get svc -n cloudshop. Vous devez voir un Service supplémentaire avec son port NodePort. Les deux Services initiaux restent en place. Notez son UID avec la commande de la fiche. »
[4–5 min : prédiction.]
« Quel port doit utiliser le client qui envoie une connexion à l'IP privée du nœud ? » [30080.] « Et le processus Catalogue écoute sur quel port ? » [8080.] « Vérifions cette connexion sans ajouter de port Docker. »

## S102 — 11:05–11:10
[0–2 min : si NodePort non créé, montrer le chemin conceptuel, pas de probe. Sinon montrer VM et bridge.]
« Lancez bash probe.sh nodeport. Le script retrouve l'adresse InternalIP IPv4 du nœud agent-0. Il vérifie qu'elle correspond à l'IP du conteneur Docker sur le bridge k3d attendu, qu'elle est privée et qu'aucune publication du port 30080 n'est détectée. Ensuite, il effectue un GET /info depuis la VM vers cette IP et ce port. Nous n'utilisons pas de proxy HTTP. »
[2–4 min : lecture du résultat.]
« Si le test réussit, vous verrez NODEPORT_HTTP=200 avec l'adresse utilisée, l'UID du Service et les informations publiques de Catalogue. Comparez l'instance à votre relevé et vérifiez la version 1.0. Si l'accès est refusé ou expire, ne changez pas Docker, les routes ni le firewall. Notez l'erreur ; le formateur décidera de la suite. »
[4–5 min : question.]
« Quelle différence avec le port-forward ? » [Le NodePort est une fonction réseau du Service sur les nœuds ; le port-forward est un tunnel temporaire vers un Pod.] « Nous n'avons testé qu'un chemin local, ni une adresse Internet ni tous les nœuds. »

## S103 — 11:10–11:15
[0–2 min : lire headless.yaml puis créer si parcours autorisé. Sinon prédire les IP DNS, pas de création ni probe, noter NON RÉALISÉ.]
« Regardez le fichier headless.yaml. Nous créons un nouveau Service commandes-headless. Type ClusterIP, clusterIP: None, selector app=commandes. Nous gardons commandes : l'application continue d'utiliser son Service normal. Créez le nouveau Service, puis lisez son type et sa ClusterIP. Notez son UID. »
[2–4 min : lancer probe.sh headless.]
« Le script compare les adresses renvoyées par le DNS, depuis le Pod Catalogue, avec les trois IP des Pods Commandes prêts obtenues via l'API. Il attend brièvement la convergence DNS, sans recréer de Pod. Puis il appelle directement chaque adresse sur 8080, pour /health et /info. Regardez les IP et les réponses HTTP. Le marqueur HEADLESS_DIRECT_PASS correspond aux lectures internes prévues ; la commande complète doit aussi se terminer sans erreur, car le script contrôle ensuite que les Pods n'ont pas changé. »
[4–5 min : correction.]
« Si une adresse manque ou si l'une ne répond pas, gardez la sortie. L'ordre des IP peut être différent ; nous comparons l'ensemble, pas l'ordre. Cela ne mesure pas une distribution de trafic. » [Question : pourquoi utiliser un DNS headless si l'on veut atteindre des instances directement ?]

## S104 — 11:15–11:20
[0–2 min : kubectl get svc -n kube-system.]
« Nous allons observer un LoadBalancer déjà installé, si notre K3s le fournit. Regardez le Service traefik. Quel est son type ? Quelle est sa ClusterIP, son EXTERNAL-IP et ses ports ? Notez les vraies valeurs, y compris si l'adresse est en attente. »
[2–4 min : describe et get ds/pods si présent.]
« Regardez aussi le détail du Service et les DaemonSets ou Pods svclb. K3s peut utiliser des Pods qui occupent des ports de nœud pour réaliser ServiceLB. Nous ne faisons aucune installation, aucun changement de Traefik, aucune requête sur ses ports. Si le Service est absent, ce n'est pas une raison pour installer quelque chose en classe. »
[4–5 min : question.]
« Pouvons-nous dire que CloudShop possède un LoadBalancer public après ce contrôle ? » [Non, seulement observation des objets existants.] « Revenons à notre configuration de départ. »

## S105 — 11:20–11:25
[0–1 min : fermer le tunnel A avec Ctrl+C ; uniquement si les deux Services ont été créés et identifiés.]
« Fermez le tunnel de Catalogue dans le terminal A s'il est actif. Si aucun Service temporaire n'a été créé, nous ne lançons pas cleanup : nous relisons la garde et l'ordre interne. Si une seule création a eu lieu, arrêtez-vous et je traiterai l'objet identifié. Sinon, dans B, lancez bash cleanup.sh après mon accord. Le script vérifie les noms, labels et spécifications des deux Services temporaires, puis demande les UID que vous avez notés au moment de la création. Il vous demande ensuite de confirmer SUPPRIMER SERVICES TP. Ne validez pas si les valeurs diffèrent. »
[1–3 min : observer.]
« Il recontrôle et supprime seulement catalogue-nodeport et commandes-headless, l'un après l'autre. Il ne supprime aucun Pod, Deployment, Service initial ou namespace. Puis il reprend la garde initiale et le test d'ordre interne. Si une commande échoue, conservez la sortie ; ne relancez pas automatiquement. Si nous avons utilisé le parcours de secours sans créer les deux Services, ne lancez pas ce script. »
[3–5 min : contrôle final et transition.]
« Comparez les identités des Pods et Services initiaux au snapshot de départ. Nous attendons toujours un Catalogue et trois Commandes, les deux ClusterIP et une commande simulée HTTP 200, total 5000 centimes, version 1.0. Les quatre formes d'accès répondent à des besoins différents. ClusterIP pour la communication interne ; NodePort quand un client peut atteindre un nœud ; LoadBalancer quand un fournisseur ou contrôleur réalise l'entrée ; headless pour découvrir des instances directement. Nous gardons le cluster et passons ensuite aux objets qui gèrent le travail, Jobs et contrôleurs. »
[Noter durées et résultats séparés ; ne pas poursuivre une mutation si le retour n'est pas confirmé.]

[C04c] S104 : demander « Est-ce un Service LoadBalancer ou le conteneur k3d serverlb ? » Le premier est réalisé par ServiceLB ou autre contrôleur, le second donne notamment accès à l'API. On ne teste pas les ports Traefik, l'EXTERNAL-IP ne prouve pas l'accès public. Si non observable, noter PARTIAL.
