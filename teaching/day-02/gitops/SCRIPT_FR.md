# Script oral FR — J2-PM-04 (S148–S158)
[DRAFT] 15:50–16:45, 20 min théorie / 35 min TP. VM dédiée isolée, terminal B, tunnel A fermé. Les schémas sont des représentations conceptuelles ; les résultats de ce parcours ne sont pas encore observés. Les crochets décrivent actions, gestes ou réponses, pas paroles à lire.

## S148 — 15:50–15:55
[0–1 min : rappeler le retour blue et la base intacte ; montrer dépôt, Argo, cluster.]
« Jusqu'ici, nous avons envoyé des commandes directement à Kubernetes. Nous avons créé un Deployment, modifié son image, changé un selector et vérifié le résultat. Nous savons déjà que Kubernetes utilise un état souhaité : si je demande trois réplicas, ses contrôleurs essaient de maintenir ce nombre. Mais comment garder une trace de la définition que notre équipe souhaite déployer ? Comment retrouver qui a changé quoi, et réappliquer cette définition sans qu'une personne lance chaque commande à la main ? »
[1–3 min : suivre les flèches.]
« GitOps ajoute un principe important. Nous décrivons l'état souhaité dans des fichiers versionnés dans Git. On peut consulter l'historique, comparer deux commits et choisir la définition à utiliser. Argo CD lit cette définition, observe l'état réel du cluster et peut demander la synchronisation lorsque les deux états diffèrent. Il s'appuie sur l'API Kubernetes ; il ne remplace ni le scheduler, ni le Deployment controller, ni les autres contrôleurs. »
« Dans un pipeline complet, la CI peut tester le code, construire l'image, la publier et faire évoluer le manifeste dans Git. Argo CD intervient ensuite dans la livraison de ce manifeste vers Kubernetes. Il ne compile pas le code de CloudShop et ne fabrique pas notre image Python. Nos images sont déjà construites et mises en cache. »
[3–5 min : question, attendre.]
« Si je modifie le Deployment en direct, où retrouver cette modification dans Git ? » [Pas nécessairement dans Git.] « C'est exactement le problème de dérive que nous allons observer. Et si un Pod disparaît, est-ce Argo CD qui doit nécessairement créer ce Pod ? » [Non, contrôleurs Kubernetes maintiennent le Deployment.] « Voyons maintenant ce qui se passe à l'intérieur d'Argo CD. »

## S149 — 15:55–16:00
[0–2 min : suivre le dessin Git→repo-server→controller.]
« Nous allons installer Argo CD dans son propre namespace, argocd. Plusieurs composants travaillent ensemble. Le repo-server accède au dépôt et prépare les manifests correspondant au chemin et à la révision choisis. Le application-controller compare ces manifests avec les ressources réelles et organise la synchronisation via l'API Kubernetes. L'API enregistre les objets ; ensuite les contrôleurs Kubernetes font leur travail habituel. Le composant server fournit notamment l'API et l'interface d'Argo CD. D'autres composants servent au cache, à l'authentification, aux ApplicationSets ou aux notifications. Nous n'allons pas configurer toutes ces fonctions aujourd'hui. »
[2–4 min : montrer Application.]
« La règle qui relie ces éléments s'appelle Application. C'est une ressource personnalisée Kubernetes, donc un type d'objet ajouté par une CRD. Elle indique d'où vient la définition : repoURL, path et targetRevision. Elle indique aussi où appliquer ces objets : destination, serveur Kubernetes et namespace. Nous utiliserons le cluster où Argo CD est installé. Un AppProject précise notamment quels dépôts, destinations et types de ressources sont autorisés pour cette Application. C'est une limitation utile ; cela ne suffit pas à isoler des locataires qui ont des droits administrateur. Notre TP reste dans une VM de formation dédiée. »
[4–5 min : question.]
« Qui lit le dépôt ? » [repo-server.] « Qui compare et demande la synchronisation ? » [application-controller.] « Qui maintient le nombre de Pods d'un Deployment ? » [Contrôleurs Kubernetes.] « Maintenant, comment savoir si tout correspond et si tout fonctionne ? »

## S150 — 16:00–16:05
[0–2 min : montrer les deux zones Sync/Health.]
« Dans Argo CD, deux informations sont particulièrement importantes. Sync nous dit si les ressources comparées correspondent à la définition souhaitée. OutOfSync signifie qu'Argo CD voit une différence. Health décrit l'état de santé des ressources selon ses règles. Ce sont deux questions distinctes. Regardez notre exemple : Git demande deux réplicas ; le Deployment réel en demande un, et ce seul Pod est prêt. Le Deployment peut être sain par rapport à sa propre consigne actuelle tout en étant OutOfSync par rapport à Git. Inversement, des manifests conformes peuvent avoir des Pods en cours de démarrage ou en erreur. »
[2–4 min : expliquer les trois réglages.]
« Auto-sync permet au contrôleur de lancer la synchronisation automatiquement quand les conditions sont réunies. Self-heal lui permet aussi de rétablir une ressource modifiée directement dans le cluster, même si le commit souhaité n'a pas changé. Prune est une autre option : elle peut permettre de retirer des ressources qui ne sont plus décrites dans Git. Dans notre Application, auto-sync et selfHeal seront activés, mais prune sera désactivé. Nous voulons observer création, évolution et dérive, pas supprimer des ressources automatiquement. Ces mécanismes sont asynchrones : on attend et on observe ; un statut peut changer très vite et une synchronisation peut échouer. »
[4–5 min : demander prédiction.]
« Si Git contient replicas: 2 et que quelqu'un change directement le Deployment à un seul réplica, que doit essayer de faire Argo CD avec selfHeal ? » [Rétablir deux.] « Est-ce que Synced Healthy suffit pour garantir que le prix calculé par l'application est correct ? » [Non, test métier nécessaire.] « Nous allons vérifier les deux niveaux. »

## S151 — 16:05–16:10
[0–2 min : pointer deux commits et la cible distincte.]
« Nous avons un petit dépôt de démonstration public qui contient un seul fichier workloads/commandes.yaml dans le répertoire de travail d'Argo CD. Les deux commits existent déjà : R1 commence par 70d6dfd, R2 par fa39c7a. Les SHA complets sont dans votre fiche. Dans R1, le Deployment demande un réplica. Dans R2, il en demande deux. L'image reste Commandes 1.0 ; le Service reste identique. Ce ne sont pas deux versions différentes du code métier, mais deux versions de la définition de déploiement. »
« Nous allons travailler dans le namespace cloudshop-gitops, séparé du namespace cloudshop. L'application principale reste à un Catalogue et trois Commandes, avec ses deux Services. Le Service du TP a le même nom commandes mais dans un autre namespace ; nous utilisons son nom DNS complet pour éviter toute confusion. »
[2–4 min : distinguer branche et SHA.]
« Dans un flux classique, Argo CD peut suivre une branche. Lorsqu'un nouveau commit est publié sur cette branche, il peut le détecter, puis le synchroniser automatiquement. C'est ce qui a été réellement testé auparavant sur notre dépôt de démonstration. Aujourd'hui, pour éviter de partager des droits d'écriture ou de faire interférer vos machines, nous allons utiliser deux commits précis en lecture seule, et changer la révision souhaitée de notre Application. Nous ne publions aucun nouveau commit. Ce sera un vrai accès Git et une vraie synchronisation automatique, mais pas un test de détection d'un nouveau push. »
[4–5 min : faire prédire.]
« Si je sélectionne R2 au lieu de R1, quelle modification Kubernetes attendez-vous ? » [Deux réplicas, même image, même Service.] « Et si plusieurs stagiaires sélectionnent les mêmes SHA dans leurs propres clusters ? » [Ils ne modifient pas le dépôt et leurs états de cluster sont distincts, sous réserve de l'isolation réelle des VM.] « Nous allons vérifier notre environnement avant installation. »

## S152 — 16:10–16:15
[0–2 min : Terminal B et fiche TP, SESSION.]
« Ouvrez la fiche dans le dossier gitops/classroom. Vérifiez le kubeconfig dédié. Créez un répertoire privé dans votre HOME avec mktemp et conservez la variable SESSION dans ce terminal. Ce répertoire contient nos preuves, notre copie locale des manifests et les UID. Il ne contient pas de clé privée Git. Lancez bash gitops.sh start "$SESSION". La garde vérifie que nous sommes sur la VM prévue, que CloudShop est revenu à son état initial, que les ressources blue/green ont été retirées et que les deux namespaces d'Argo et de GitOps n'existent pas encore. »
[2–4 min : lire GITOPS_START_OK et le diff.]
« Le script contrôle le manifeste Argo v3.6.3, son empreinte et les images présentes dans les trois stores des nœuds. Les imports doivent avoir été faits lors de la préparation, après la création du cluster ; nous ne faisons pas de téléchargement d'image pendant ce TP. Le script clone le dépôt public en lecture seule sans faire de checkout, vérifie les deux blobs et leur périmètre, affiche le diff et prépare une copie du manifeste d'installation avec imagePullPolicy Never. Le fichier d'origine reste intact. Regardez la différence : quelle ligne change ? » [replicas: 1 → 2.] « Si le clone ou la garde échoue, n'installez rien. »
[4–5 min : préparer MANIFEST.]
« La variable MANIFEST contient le chemin complet de la copie locale. Nous allons créer Argo CD seulement après validation de la garde. Cette installation ajoute des CRD et des droits au niveau cluster ; c'est pourquoi elle est réservée à notre environnement de formation. »

## S153 — 16:15–16:20
[0–1 min : création namespace, puis SSA après accord.]
« Avec mon accord, créez le namespace argocd. Exécutez kubectl apply --server-side -n argocd -f "$MANIFEST". Server-side apply demande à l'API de gérer l'application déclarative et les champs. Le fichier est celui qui vient d'être vérifié, pas un téléchargement de dernière minute. Nous n'utilisons pas --force-conflicts. Le manifeste crée notamment les CRD, les comptes de service, les règles RBAC, les Deployments, le StatefulSet du controller et les Services. »
[1–4 min : attendre, montrer pods et Services.]
« Attendez le StatefulSet argocd-application-controller avec rollout status, puis la condition Available pour les Deployments du namespace. Regardez les Pods avec get pods -o wide. Nous attendons sept Pods prêts : controller, repo-server, server, Redis, Dex, ApplicationSet controller et notifications. Les noms complets et les nœuds sont ceux qui apparaissent dans votre cluster. Exécutez bash gitops.sh ready "$SESSION" pour vérifier les sept Pods et les Services internes. L'installation a déjà pris environ deux minutes quarante et une secondes dans notre ancien environnement, mais ce n'est pas une durée garantie. Si nous dépassons le créneau, nous relevons la durée réelle ; nous ne supprimons pas un contrôle. »
[4–5 min : poser question et garde.]
« Argo CD a-t-il déjà déployé notre Application CloudShop ? » [Non, nous n'avons pas déclaré l'Application.] « Nous n'ouvrons ni l'interface au réseau public ni le mot de passe admin. Nous utiliserons les ressources Kubernetes et les statuts. Si l'installation est partielle ou non prête, stop et diagnostic. »

## S154 — 16:20–16:25
[0–2 min : lire application.yaml.]
« Avant de créer l'Application, ouvrez son fichier. Le premier objet est AppProject. Il autorise précisément notre dépôt HTTPS, le cluster interne et le namespace cloudshop-gitops. Il limite les types de ressources namespacées à Deployment et Service et n'autorise pas de type cluster dans ce projet. Le deuxième objet est Application. Retrouvez project, repoURL, targetRevision et path. Le SHA complet de R1 doit être présent. Regardez la destination et la section syncPolicy : automated, prune false, selfHeal true. »
[2–3 min : prédire.]
« Selon vous, combien de Pods Commandes vont apparaître dans cloudshop-gitops ? » [Un.] « Les trois Commandes dans cloudshop doivent-elles changer ? » [Non.] « Quel objet va créer le Deployment dans la cible ? » [Argo CD via API, puis Deployment controller pour les Pods.]
[3–5 min : création après accord.]
« Créez le namespace cloudshop-gitops, puis kubectl create -f application.yaml. Ne faites pas kubectl apply du fichier workloads/commandes.yaml : sinon nous ne prouverions pas le chemin Git→Argo CD→Kubernetes. Regardez kubectl get application -n argocd. Les états initiaux peuvent être Unknown, OutOfSync, Progressing ou changer rapidement ; notez ce que vous voyez. Si un objet est créé partiellement, conservez les UID et les sorties. Pas de relance au hasard. »

## S155 — 16:25–16:30
[0–2 min : initial et attente.]
« Lancez bash gitops.sh initial "$SESSION". Le script attend la révision R1 exacte, Synced et Healthy, puis vérifie que l'Application ne référence que le Deployment et le Service attendus dans cloudshop-gitops. Il contrôle un Pod prêt, le ReplicaSet propriétaire et l'EndpointSlice du Service. Nous notons les UID de l'Application, du Deployment et du Service et la ClusterIP. Ne nous contentons pas d'un état vert. »
[2–4 min : lire GITOPS_STATE et réponse.]
« Le script lance un client Python dans notre Catalogue existant. Ce client appelle directement le Service commandes du namespace cloudshop-gitops par son nom DNS complet, sur /internal/orders, avec le produit P01 normalisé, 2500 centimes et quantité deux. Le résultat attendu est HTTP200, 5000 centimes, version 1.0, instance parmi les Pods GitOps prêts et message initial. Ce n'est pas un test du site public ni une commande persistée. Nous vérifions aussi BASE_UNCHANGED : le snapshot des deux Deployments, Services et Pods de l'application principale correspond toujours au départ. »
[4–5 min : interpréter.]
« Quelle est la preuve que c'est Git qui décrit le Deployment ? » [SHA de l'Application, fichier Git, état observé, aucun apply manuel du workload.] « Si le statut est Synced mais la commande échoue, pouvons-nous dire que tout est validé ? » [Non.] « Arrêtez-vous en cas d'écart. Si R1 est vérifiée, nous allons choisir R2. »

## S156 — 16:30–16:35
[0–1 min : prédiction et différence version/révision.]
« Nous voulons maintenant passer à la définition R2. Nous ne changeons pas l'image : nous changeons la révision Git que l'Application doit suivre. Le diff contient replicas: 2. Nous n'avons pas besoin de lancer kubectl scale sur ce Deployment pour passer de R1 à R2. »
[1–3 min : après accord, advance.]
« Exécutez bash gitops.sh advance "$SESSION". Le script vérifie d'abord R1 et les identités enregistrées. Il relit l'Application puis affiche un JSON Patch. Les opérations test vérifient son UID, sa resourceVersion et la valeur de targetRevision ; replace change uniquement cette référence vers le SHA complet R2. Si une valeur a changé entre-temps, le patch doit échouer ; ne le répétez pas sans diagnostic. Le contrôleur Argo CD observe la nouvelle définition et synchronise automatiquement. »
[3–5 min : lire l'état et vérifier.]
« Regardez l'Application et les Pods dans cloudshop-gitops. Nous attendons R2 Synced Healthy, deux réplicas prêts, deux endpoints, toujours la même ClusterIP et les mêmes UID de l'Application, du Deployment et du Service. La commande simulée doit encore coûter cinquante euros et répondre en 1.0. Notez le temps réel de l'attente, pas une latence commit-push puisque nous n'avons pas poussé de commit. Si l'auto-sync ne se fait pas, n'appliquez pas le manifeste vous-même ; ce serait un autre mécanisme. »
« Nous avons changé la consigne à travers la révision Git. Que se passe-t-il si quelqu'un modifie ensuite l'objet directement, sans changer Git ? »

## S157 — 16:35–16:40
[0–1 min : expliquer la dérive volontaire.]
« Pour cette expérience seulement, nous allons demander une modification directe du Deployment Commandes dans cloudshop-gitops. Git R2 continue de demander deux réplicas, mais nous allons mettre la consigne réelle à un. C'est une dérive volontaire, dans l'application de TP ; ne le faites jamais sur l'application principale. Prédisez le comportement du contrôleur Argo CD avec selfHeal activé. »
[1–3 min : drift et observation.]
« Avec mon accord, lancez bash gitops.sh drift "$SESSION". Le script contrôle l'état R2 et l'identité du Deployment. Il affiche un patch du champ /spec/replicas, avec tests UID, resourceVersion et valeur deux, et demande un. La réponse de l'API doit montrer spec.replicas égal à un ; DRIFT_ACCEPTED conserve la preuve de cette modification. Nous ne lançons ensuite aucune commande qui remette le nombre à deux. Le script observe le retour à l'état R2. »
[3–5 min : analyser.]
« Il est possible qu'Argo CD corrige la dérive avant que nous ayons le temps de voir un Pod disparaître ou de lire OutOfSync. Ne transformez pas le dessin en résultat constaté. La preuve attendue est : le patch a été accepté avec la consigne un, puis nous constatons à nouveau spec deux, deux Pods prêts, les deux endpoints et le même SHA R2, sans réparation manuelle. Le temps de retour est à mesurer. Si la dérive n'est pas corrigée, conservez l'état et les logs, nous diagnostiquerons ; un scale manuel de secours ne serait pas une preuve de self-heal. »

## S158 — 16:40–16:45
[0–2 min : final, montrer les deux namespaces.]
« Lancez bash gitops.sh final "$SESSION". Nous voulons retrouver la même base CloudShop que tout à l'heure : un Catalogue, trois Commandes v1.0, les deux Services ClusterIP, la configuration initiale et une commande simulée correcte. Dans cloudshop-gitops, nous voulons R2 Synced Healthy et deux Commandes v1.0 prêts derrière leur Service. Le script compare le snapshot et les identités ; il vérifie aussi la réponse de l'application principale. Lisez les Pods dans argocd et l'état de Fluentd. Nous gardons Argo CD installé et le workload GitOps pour nos prochains exercices. »
[2–4 min : bilan preuves et question.]
« Aujourd'hui, nous avons prouvé, si toutes les observations sont conformes, qu'Argo CD a lu deux révisions réelles de Git et réconcilié un workload séparé, puis corrigé une dérive contrôlée. Qu'est-ce que nous n'avons pas testé ici ? » [Nouveau push sur branche, droits multi-tenant, UI Argo publique, disponibilité continue, charge.] « Le collecteur Fluentd reste configuré pour cloudshop ; il ne collecte pas automatiquement les Pods de cloudshop-gitops. Nous traiterons l'extension éventuelle de ce périmètre au jour trois, sans réinstaller tout le collecteur. »
[4–5 min : transition.]
« Gardez le dossier SESSION, les SHA, les statuts, les UID, les résultats des commandes et vos écarts. Ne supprimez pas les namespaces et ne redémarrez pas le cluster. Dans le bilan de fin de journée, nous allons relier ce que nous avons appris sur les logs, les stratégies de déploiement et GitOps. Si l'état final n'est pas confirmé, nous ne passerons pas à une nouvelle manipulation sans diagnostic. »
