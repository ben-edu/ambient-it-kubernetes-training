# Script oral FR — J1-PM-05
[DRAFT] 40 min incluant questions et manipulations, non chronométrées. Garder cluster, conteneurs AM et terminal dédié. Les crochets indiquent les gestes. Aucune exécution pendant conception.

## S62 — 15:55–16:00
[0–2 min : pointer Catalogue, Service et deux destinations.]
« Dans le TP précédent, Catalogue appelle Commandes par son nom. Pourquoi ne pas utiliser directement l'adresse IP d'un Pod ? Un Pod peut disparaître et être remplacé. Son adresse peut changer. Le Service Kubernetes nous donne un point d'accès stable pendant sa durée de vie. Ici, commandes possède une adresse virtuelle ClusterIP et un nom DNS. Catalogue n'a pas besoin de connaître les adresses de tous les Pods. »
[2–4 min : montrer le selector et les endpoints.]
« Le Service possède un sélecteur. Dans notre fichier, app: commandes correspond au label des Pods de Commandes. Kubernetes maintient les EndpointSlices, qui décrivent les destinations et leurs états. Le réseau du cluster utilise ces informations pour acheminer les connexions vers les backends éligibles. Le Service est un objet réseau, pas un nouveau conteneur. Le dessin montre deux destinations à titre d'exemple ; nous n'en avons qu'une actuellement. »
[4–5 min : question.]
« Si un Pod est remplacé, devons-nous changer ORDERS_URL ? » [Non, si le même Service reste disponible.] « Maintenant, nous allons rendre Catalogue accessible depuis notre navigateur, sans publication publique. »

## S63 — 16:00–16:05
[0–2 min : suivre le navigateur puis la flèche vers le Pod.]
« ClusterIP est destiné à la communication interne au cluster. Pour un accès de laboratoire, nous allons utiliser kubectl port-forward. La commande ouvre un port sur la machine où elle s'exécute, ici notre VM Ubuntu. Elle transfère le trafic par l'API vers un Pod. Si nous désignons un Service, kubectl sélectionne un Pod correspondant. Cela ne teste pas le partage du trafic entre tous les Pods de ce Service. »
[2–4 min : pointer l'adresse.]
« Nous allons écouter uniquement sur 127.0.0.1, port 18083, dans Ubuntu. Le port du conteneur Catalogue est 8080. Ouvrez donc le navigateur dans le bureau distant DaaS, pas dans le navigateur Windows qui affiche le portail. Le localhost de Windows désigne Windows, pas Ubuntu. Nous ne changeons pas le pare-feu, nous n'utilisons pas NodePort et nous n'exposons pas le cluster sur Internet. »
[4–5 min : demander.]
« Que se passe-t-il si je ferme le terminal qui porte le tunnel ? » [L'accès local s'arrête ; les Pods continuent.] « Gardons ce principe en tête pour le TP. »

## S64 — 16:05–16:09
[0–2 min : comparer avant et après.]
« Imaginons davantage de commandes. Nous pouvons demander trois réplicas du même Deployment Commandes au lieu d'un seul. Le ReplicaSet crée les Pods supplémentaires, le Scheduler leur attribue des nœuds, le kubelet lance les conteneurs. Catalogue reste à une seule instance et utilise toujours le même Service. Nous ne changeons ni l'image ni le code. »
[2–4 min : question de prédiction.]
« Si nous envoyons trente commandes, chaque Pod répondra-t-il exactement dix fois ? » [Attendre.] « Non. Le Service distribue des connexions vers des destinations éligibles selon le mécanisme réseau ; il ne promet pas un round-robin HTTP ni une répartition égale. La mise à jour des endpoints et du réseau peut prendre du temps. Nous faisons du scaling manuel : c'est nous qui changeons la consigne. Avec un HorizontalPodAutoscaler, ou HPA, un contrôleur observe une métrique, la compare à une cible et ajuste la consigne dans des limites. Le ReplicaSet crée ou retire ensuite les Pods. Un HPA ne répare pas le code, ne crée pas de machines et n'est pas le Service. Pour une cible CPU en pourcentage, il faut des requests CPU et une API de métriques disponible ; notre manifeste métier ne définit pas ces requests. Ce n'est donc pas un TP HPA aujourd'hui. Trois Pods ne veulent pas dire trois machines indépendantes. »

## S65 — 16:09–16:14
[0–2 min : garder le terminal B du TP précédent, vérifier fichier dédié et exécuter le guard avant les requêtes API et contrôler que catalogue n'a pas encore de Service.]
« Placez-vous dans le dossier kubernetes indiqué. Lisez cloudshop-catalogue-service.yaml. Le type ClusterIP crée une adresse interne. Le selector app: catalogue correspond au label du Pod Catalogue. Le port du Service est 8080, le targetPort du Pod est aussi 8080. Le fichier contient déjà le namespace cloudshop. »
[2–4 min : chacun exécute apply.]
« Tapez kubectl apply -f cloudshop-catalogue-service.yaml. Nous ajoutons seulement le Service. Maintenant, kubectl get svc -n cloudshop. Retrouvez catalogue et commandes. Puis regardez les EndpointSlices. L'adresse du Service est différente de celle d'un Pod. »
[4–5 min : contrôle.]
« Est-ce que cette création a ajouté un nouveau Pod ? » [Non.] « Nous avons maintenant un objet qui permet de choisir Catalogue par son nom. Ouvrons le tunnel. »

## S66 — 16:14–16:21
[0–2 min : ouvrir un second terminal A dans Ubuntu, exporter KUBECONFIG dédié et suivre fiche ; conserver B.]
« Dans ce nouveau terminal, reprenez notre fichier de connexion dédié. Le script open-shop.sh vérifie la destination, le Service Catalogue, la disponibilité du Deployment et le port libre, puis lance kubectl port-forward avec une écoute IPv4 locale. La commande réelle est expliquée dans la fiche. Exécutez bash open-shop.sh. Attendez la ligne Forwarding from 127.0.0.1:18083. Laissez ce terminal ouvert. »
[2–5 min : guider chacun vers navigateur Ubuntu.]
« Ouvrez maintenant le navigateur dans la VM et tapez http://127.0.0.1:18083/. Vous retrouvez CloudShop. Choisissez deux claviers à vingt-cinq euros, puis validez la commande simulée. Relevez le montant et le nom de l'instance Commandes affichée. »
[5–7 min : comparer observations.]
« Nous avons une preuve depuis le navigateur, différente du test interne précédent. Si la page ne s'ouvre pas, ne changez pas le réseau : vérifiez le terminal A, puis l'adresse du navigateur. Appelez-moi si le problème persiste. » [Ne pas marquer UI réussie si seule API testée.] « Gardez le tunnel ouvert et revenez au terminal B. »

## S67 — 16:21–16:27
[0–2 min : terminal B, recontrôler destination et get deployments.]
« Avant de modifier quoi que ce soit, vérifiez que Catalogue et Commandes sont à 1/1. Si l'état diffère, arrêtez-vous. Nous ne touchons qu'à Commandes. Suivez la commande exacte du TP avec --current-replicas=1 et --replicas=3. Deploy est l'abréviation de Deployment ; la première option protège contre une consigne différente de 1 et la seconde indique la nouvelle consigne. La forme courte de la slide explique le mécanisme ; ne la tapez pas en plus de la commande de la fiche. »
[2–4 min : faire attendre et observer.]
« Regardez kubectl get deployments -n cloudshop. Trois instances demandées ne signifient pas trois instances déjà prêtes. Attendez leur disponibilité. Puis kubectl get pods -n cloudshop -o wide. Identifiez les trois Pods de Commandes et leurs nœuds. Comptez les nœuds distincts. Trois endpoints prêts n'impliquent pas trois nœuds distincts. Catalogue doit rester à une instance. »
[4–6 min : vérifier endpoints et faire verbaliser.]
« Le Service commandes n'a pas été recréé. Relevez ses endpoints. Les trois nœuds logiques peuvent être utilisés, mais le placement n'est pas imposé par notre fichier. Si deux Pods sont sur le même nœud, notons ce résultat. Nous allons vérifier combien d'instances répondent effectivement. »

## S68 — 16:27–16:35
[0–2 min : avant de commenter le graphique historique, faire prédire le résultat ; vérifier Ready/Endpoints, exécuter script.]
« Le script observe-traffic.sh vérifie que les Deployments sont à 1/1 et 3/3, que le Service correspond au TP et que trois endpoints sont prêts. Il lance ensuite trente commandes simulées depuis le Pod Catalogue, espacées de zéro virgule trois seconde. Nous vérifions le statut HTTP, le total, la version et le nom d'instance. Les compteurs incluent les Pods qui ne répondent à aucune requête. Ce n'est pas un test de charge. »
[2–5 min : chacun exécute, relève noms/comptes, sans relancer scale.]
« Si nous avons trente réponses valides mais une seule instance, la fonction métier fonctionne, mais nous n'avons pas prouvé la répartition sur trois Pods. Le script l'indique. Nous examinerons les endpoints et, si nécessaire, répéterons uniquement la mesure après un délai raisonnable. Pas de relance automatique et pas de suppression. »
[5–7 min : commenter historique.]
« Dans un essai précédent sur ENV-01, les trente premières commandes sont arrivées au même Pod juste après le scale. Lors du second essai, après un délai et avec des requêtes espacées, nous avons obtenu neuf, douze et neuf. La cause exacte du premier résultat n'a pas été démontrée. Le délai de propagation est une hypothèse. Comparez avec vos propres résultats. »
[7–8 min : synthèse.]
« Nous avons séparé l'accès navigateur à Catalogue et le trafic interne de Catalogue vers Commandes. Le scale a changé le nombre d'instances, pas le Service. Gardez les trois réplicas et le cluster. Dans le dernier TP, nous verrons ce qui se passe lorsqu'un Pod disparaît. »
[Noter durées, UI, états, comptes, incidents ; aucun PASS sans preuves.]
