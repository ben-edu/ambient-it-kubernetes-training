# Script oral FR — J2-AM-06 (S115–S119)
[DRAFT] 20 minutes prévues ; 9 théorie, 11 manipulation. Évaluation formative, sans note officielle, sans création d'objet. Les réponses et observations réelles sont à relever en classe. Terminal B VM dédiée, tunnel A fermé.

## S115 — 12:10–12:14
[0–1 min : montrer le fichier à gauche puis les trois Pods à droite ; ne pas afficher le corrigé.]
« Nous avons vu beaucoup d'objets ce matin. Avant la pause, je veux vérifier que vous savez utiliser ces connaissances ensemble, pas seulement répéter une commande. Regardez notre exemple. À gauche, un extrait du fichier YAML initial de Commandes, avec replicas égal à un. À droite, trois Pods, comme nous l'attendons après les manipulations précédentes. Ce sont deux descriptions à comparer, pas une capture de notre cluster. »
[1–3 min : faire réfléchir seul 30 secondes, puis demander une justification.]
« Question : si le Deployment demande trois réplicas aujourd'hui, et que je réapplique maintenant le fichier initial qui en demande un, que risque-t-il de se passer ? Écrivez votre prédiction. Comment savoir ce que Kubernetes demande réellement avant de changer quelque chose ? Et comment savoir combien de Pods sont prêts ? »
[Attendre ; recueillir au moins une réponse par participant si possible, sans annoncer la correction détaillée.]
« Nous allons séparer trois choses : le fichier que j'ai sur mon disque, la consigne actuellement enregistrée dans le cluster, et l'état réellement observé. Nous pouvons lire ces trois éléments sans les modifier. »
[3–4 min : annoncer règle.]
« Ne réappliquez aucun fichier et ne lancez aucune commande scale pendant cette évaluation. Nous voulons garder notre application dans l'état prévu pour cet après-midi. Si quelque chose ne correspond pas, notez-le ; nous traiterons l'écart avant de modifier quoi que ce soit. »

## S116 — 12:14–12:17
[0–1 min : terminal B, dossier validation ; demander aux participants d'exécuter la garde.]
« Reprenez le terminal B de la VM de formation, avec le kubeconfig dédié. Entrez dans le dossier validation. Lancez bash ../configuration/guard-start.sh. C'est notre garde déjà utilisée ce matin : elle vérifie la destination, les Deployments, les Pods, les Services et les endpoints, la configuration du template Catalogue et l'absence des objets de configuration temporaires. Elle ne modifie aucun objet. Si elle échoue, arrêtez la manipulation et gardez la sortie. »
[1–2 min : les étudiants vérifient les noms et labels de la fiche.]
« Vérifiez maintenant les trois noms de contrôleurs du dernier TP, puis les objets qui portent son label. Nous demandons une sortie de noms seulement. Si aucun nom n'est affiché et que la commande réussit, aucun objet correspondant n'a été trouvé dans cette recherche. Si un nom apparaît, ne le supprimez pas. Nous devons d'abord comprendre à quel objet il appartient. »
[2–3 min : lire les Deployment/Pods/Services.]
« Regardez les Deployments, les Pods et les Services. Notez le nombre réellement observé, pas seulement le nombre attendu sur la slide. Nous attendons quatre Pods applicatifs prêts, un Catalogue et trois Commandes, deux ClusterIP. Comparez au relevé du TP précédent. Si la sortie diffère, notez le point précis et arrêtez avant les prochaines commandes. »

## S117 — 12:17–12:21
[0–1 min : autonomie, fiche section 2 ; montrer la commande principale sur la slide.]
« Lisez le fichier initial avec cat, puis interrogez le Deployment Commandes avec get et jsonpath. Quel est le nombre écrit dans le fichier, et quel est le nombre actuellement demandé au cluster ? Le champ spec.replicas est la consigne actuelle ; le nombre Ready est un état observé. Notez les deux séparément. »
[1–3 min : les participants lisent selector, Pods et EndpointSlices.]
« Retrouvez ensuite les Pods avec le selector app=commandes, et leurs adresses IP avec -o wide. Interrogez le Service commandes pour lire son selector. Comparez les IP aux EndpointSlices. Le label kubernetes.io/service-name permet de sélectionner les slices associés au Service, ce n'est pas le label des Pods. Dans les détails YAML des slices, regardez la condition ready et vérifiez que les destinations ne sont pas en terminaison. Le nombre de lignes d'un EndpointSlice ne suffit pas : une slice peut contenir plusieurs destinations. »
[3–4 min : demander restitution courte.]
« Quelle différence voyez-vous entre les trois IP de Pods et la ClusterIP ? Si je voulais quatre réplicas pour Commandes, quel objet devrais-je modifier ? Donnez la commande seulement à l'oral, ne l'exécutez pas. » [Noter réponses ; la correction complète arrive S119.] « Avant de conclure que tout fonctionne, vérifions aussi le résultat de notre application. »

## S118 — 12:21–12:25
[0–1 min : demander lecture /info.]
« Lancez bash ../configuration/show-message.sh. Ce script trouve le seul Pod Catalogue actif et prêt, puis fait un GET /info à l'intérieur du conteneur. Relevez le message, la version et le nom de l'instance réellement affichés. Nous voulons savoir si la configuration effective est revenue à sa valeur initiale, et pas seulement si la variable a disparu du template. »
[1–3 min : lancer le probe métier déjà utilisé.]
« Maintenant lancez bash ../../day-01/deploy/check-order.sh. Nous connaissons ce test : il vérifie la résolution du nom commandes, l'accès à la santé de Commandes, les produits de Catalogue puis envoie une commande simulée de deux claviers. Il n'y a pas de commande réelle ni de persistance dans cette version du lab. Relevez le statut HTTP, total_cents, order_version et order_instance. Comparez l'adresse DNS à la ClusterIP de commandes et le nom de l'instance à votre liste de Pods actuels. »
[3–4 min : question et relevé.]
« Une condition Ready est-elle suffisante pour affirmer que le calcul d'une commande est correct ? » [Non, besoin du test métier.] « Une réussite ici prouve seulement ce chemin et ce moment. Nous n'avons pas vérifié toutes les instances par cette seule commande, ni l'interface web, ni une disponibilité continue. Si une tentative échoue ou si l'instance ne correspond pas au relevé, notez l'écart et demandez mon aide. Ne recommencez pas à l'aveugle. »

## S119 — 12:25–12:30
[0–2 min : correction du cas YAML et du chemin Service.]
« Revenons à notre première question. Le manifeste initial contient replicas: 1. Si on le réapplique avec succès en modifiant la consigne, Commandes peut revenir à un seul réplica ; d'autres champs gérés peuvent aussi être modifiés. Ce n'est pas la bonne action pour vérifier l'état. Pour changer volontairement le nombre d'instances, on viserait le Deployment commandes avec kubectl scale deployment/commandes -n cloudshop --replicas=4, mais uniquement si c'était l'objectif autorisé. Nous ne le faisons pas aujourd'hui. La consigne actuelle est trois ; les Pods prêts et endpoints doivent être constatés. Un Service fournit un accès stable ; les IP des Pods sont des destinations distinctes. »
[2–4 min : questions courtes, laisser répondre avant chaque correction.]
« Si la ConfigMap passe de A à B mais que le même conteneur utilise une variable d'environnement, que lit-il encore ? » [A ; un nouveau conteneur lit B.] « Et base64 est-il du chiffrement ? » [Non.] « Quel objet pour un calcul qui doit terminer ? » [Job.] « Trois réplicas signifient-ils trois nœuds ? » [Non ; le DaemonSet vise un Pod sur chaque nœud éligible.] « Et un Service headless fournit-il une IP virtuelle ? » [Non ; DNS peut retourner les IP des Pods.] 
[Marquer acquis/à consolider/non observé pour les compétences, demander une reformulation si nécessaire. Si écart technique, le noter séparément ; aucune preuve inventée.]
[4–5 min : transition et consignes.]
« Cet après-midi, nous utiliserons ce que nous avons appris sur les DaemonSets pour comprendre les journaux distribués, puis nous changerons la version de notre application et nous verrons GitOps. Gardez le cluster, les fichiers et les conteneurs de la première journée ; ne fermez pas la VM et ne supprimez rien. Le tunnel Catalogue reste fermé. Conservez vos relevés et vos questions. Nous reprendrons à 13 h 30 avec l'émargement et un contrôle de l'état réel. Si une anomalie est encore ouverte, nous la traiterons avant toute nouvelle mutation. Bon appétit, et à tout à l'heure. »

[C04c, S119] « Les feuilles Digiforma sont envoyées à treize heures ; nous reprenons le cours à treize heures trente. Gardez notre état, aucune installation pendant la pause. » Si l'exercice de services est réduit, évaluer la prédiction comme concept seulement, pas les preuves NodePort/Headless.
