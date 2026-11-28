# Script oral FR — J2-AM-01 (S75–S78)
[DRAFT] 15 minutes prévues, à chronométrer. Reprendre le cluster de la veille ; ne pas créer de nouveau cluster. Les crochets décrivent actions/gestes.

## S75 — 09:00–09:03
[0–1 min : accueillir ; s'assurer de l'émargement Digiforma à 9 h selon le processus de l'organisme ; consigner le temps administratif séparément si nécessaire.]
« Bonjour à toutes et à tous. Nous allons reprendre notre boutique CloudShop là où nous l'avons laissée hier. Nous avions commencé avec une application monolithique, puis séparé Catalogue et Commandes. Nous avons déployé les deux services dans Kubernetes. Aujourd'hui nous allons regarder de plus près les objets que nous avons déjà utilisés. »
[1–2 min : suivre la flèche Catalogue → Service commandes → Pods.]
« À la fin de la journée, notre objectif était d'avoir un Catalogue et trois Pods de Commandes prêts. Le dessin montre le trafic interne de Catalogue vers Commandes ; l'accès depuis le navigateur n'est pas dessiné ici. Le Service commandes permet d'appeler les Pods sans connaître toutes leurs adresses. Rappelez-vous : nous avions supprimé un Pod, pas le Deployment. »
[2–3 min : faire répondre.]
« Qui garde la consigne de trois ? Et qui crée le Pod de remplacement ? » [Attendre : Deployment pour la consigne, ReplicaSet pour le maintien du nombre.] « Et quel objet fournit une adresse stable pendant sa durée de vie ? » [Service.] « Très bien. Regardons maintenant ce qu'est exactement un Pod. Si un résultat de la veille n'a pas été obtenu, nous le noterons, nous n'allons pas supposer qu'il est réussi. »

## S76 — 09:03–09:07
[0–1 min : montrer le Pod Catalogue et le conteneur à l'intérieur.]
« Une image est un artefact qui contient l'application et son environnement. Quand on l'exécute, on obtient un conteneur. Kubernetes, lui, ne planifie pas nos images directement sur les nœuds : l'unité de déploiement est le Pod. Dans notre application, le Pod Catalogue contient un seul conteneur Catalogue. Le Pod et le conteneur ne sont donc pas la même chose. »
[1–3 min : pointer le schéma de droite, puis le lien localhost.]
« Un Pod peut aussi contenir plusieurs conteneurs qui coopèrent étroitement. Par exemple, un conteneur principal et un conteneur auxiliaire. Ils sont placés sur le même nœud et partagent le réseau du Pod : ils utilisent la même adresse IP de Pod et peuvent communiquer via localhost. Il faut donc gérer les ports pour éviter les conflits. Ils peuvent aussi partager un volume si on le configure ; ce n'est pas automatique. Ici, nous ne déployons pas ce deuxième exemple : il sert seulement à comprendre la frontière du Pod. »
[3–4 min : question puis reformulation.]
« Si je veux répartir deux services indépendants sur des nœuds différents, est-ce que je les mets nécessairement dans un seul Pod ? » [Non, même Pod implique même nœud.] « Nous avons séparé Catalogue et Commandes dans des Pods distincts, car nous voulons les gérer et les faire évoluer indépendamment. Un Pod n'est pas une VM. Et si un Pod est remplacé, son nom ou son adresse peuvent changer. »

## S77 — 09:07–09:10
[0–2 min : pointer successivement les quatre pictogrammes.]
« Ce matin, nous allons d'abord apprendre à identifier les Pods et à les retrouver grâce aux labels. Ensuite nous verrons ConfigMaps et Secrets. L'idée est de séparer la configuration de l'image de l'application et de comprendre les limites de la protection des Secrets. Nous utiliserons seulement des valeurs fictives. Puis nous comparerons les types de Services et la manière dont ils rendent une application accessible. Enfin nous utiliserons des fichiers YAML et des objets comme Job, ReplicaSet et DaemonSet pour gérer différentes formes de travail. »
[2–3 min : question et transition.]
« Par exemple, si je veux changer un message de configuration, dois-je forcément reconstruire toute l'image ? » [Laisser proposer ; la séparation sera étudiée en J2-AM-03.] « Cet après-midi nous aborderons les journaux distribués, les mises à jour et les stratégies de déploiement, puis GitOps avec Argo CD. Nous gardons la même boutique. Avant de commencer les nouveaux objets, vérifions notre environnement. »

## S78 — 09:10–09:15
[0–1 min : chacun rejoint le terminal B de sa VM Ubuntu. Nouvelle session : export du kubeconfig dédié selon fiche ; guard commun avant les commandes.]
« Reprenez votre terminal de formation. Si vous avez rouvert un terminal, reprenez notre fichier de connexion dédié. Placez-vous dans le dossier indiqué et lancez le guard. Il vérifie que nous sommes sur la VM de formation, le Docker local et le bon cluster. Si une vérification échoue, arrêtez-vous et appelez-moi. Ne lancez pas k3d cluster create, ne réinitialisez rien. »
[1–3 min : commandes de la slide.]
« Tapez kubectl get deployments -n cloudshop. L'option -n limite la lecture à notre namespace. Dans la colonne READY, le premier nombre indique les réplicas prêts, le second le nombre demandé. Nous attendons un sur un pour Catalogue et trois sur trois pour Commandes. Ensuite tapez kubectl get pods -n cloudshop -o wide. L'option wide ajoute notamment les adresses et les nœuds. Pour notre Pod à un seul conteneur, READY un sur un indique que le conteneur est prêt. Notez le nom réel de Catalogue, les trois noms de Commandes et leurs nœuds. »
[3–4 min : compléter la fiche.]
« Tapez aussi kubectl get svc -n cloudshop. Retrouvez nos deux Services. Comparez les nombres à vos notes de la veille. Les noms des Pods peuvent avoir changé : c'est une observation à expliquer, pas une raison de les supprimer. Si un Pod manque ou n'est pas prêt, signalez-le. Le fait qu'un Pod soit Running ne suffit pas pour garantir que le service métier fonctionne. Aujourd'hui ce petit contrôle ne remplace pas un test métier complet. »
[4–5 min : correction rapide, pas de reprise destructive.]
« Combien de Pods d'application voyez-vous ? Sur combien de nœuds sont-ils effectivement placés ? » [Quatre attendus ; répartition réelle à lire, aucune égalité imposée.] « Gardez cette liste : dans le prochain TP, nous allons apprendre à sélectionner et inspecter les Pods avec les labels. »
[Consigner résultat réel, écart et durée ; ne pas compter l'émargement ou le plan B historique comme pratique. Aucune réussite pédagogique présumée.]

[C04c — conduite S78] Faire exécuter le bloc de contrôle du fichier dédié (non symlink) et garde avant les requêtes. Expliquer « Nous reprenons notre fichier de la veille, nous n'en créons pas un autre. Si la garde échoue, nous restons sur le support, sans toucher un autre cluster. » Trois inscrits confirmés, recueillir une réponse par présent, pas quatre réponses fictives. Émargement reçu à 9h ; temps réel à relever.
