# Script oral FR — J1-PM-06 (S69–S74)
[DRAFT] 25 minutes, temps prévus et non chronométrés. Les crochets décrivent gestes/actions. Les stagiaires utilisent uniquement leur VM dédiée. Préserver le terminal A si le tunnel est actif. Ne pas exécuter le scénario sur une VM réelle pendant la conception.

## S69 — 16:35–16:39
[0–1 min : pointer la consigne au-dessus des trois états.]
« Dans le TP précédent, nous avons demandé trois réplicas de Commandes. Nous avons observé leur état et envoyé des commandes. Maintenant, imaginons que l'un de ces Pods disparaît. Regardez la ligne du haut : le Deployment demande toujours trois réplicas. Nous n'avons pas changé cette valeur. »
[1–3 min : montrer A, B, C ; puis B en rouge ; puis D.]
« Au départ, trois Pods sont prêts. Quand B est supprimé, le nombre de Pods prêts peut descendre à deux. Kubernetes ne promet pas que nous verrons exactement cet état pendant une durée précise. Si le remplacement se déroule correctement, nous revenons à trois Pods prêts. Le nouveau Pod D n'est pas B redémarré : c'est un nouvel objet, avec sa propre identité. Les lettres sont des exemples, nous allons relever les vrais noms. »
[3–4 min : question.]
« Quel objet conserve la consigne de trois ? Et quels objets doivent rester inchangés ? » [Attendre : Deployment, les autres Pods, Service et Catalogue si rien d'autre ne change.] « Voyons qui agit. »

## S70 — 16:39–16:43
[0–2 min : suivre relation de contrôle puis API.]
« Le Deployment gère un ReplicaSet. Le ReplicaSet est le contrôleur qui maintient le nombre de Pods demandé. Quand un Pod disparaît, le contrôleur compare l'état observé à l'état souhaité. Il demande la création d'un nouveau Pod via l'API Kubernetes. Les flèches montrent la relation de contrôle et les échanges via l'API, pas un appel direct d'un processus à l'autre. »
[2–3 min : pointer Scheduler, kubelet et conteneur.]
« Le Scheduler choisit un nœud pour le nouveau Pod, selon les contraintes et les ressources disponibles. Le kubelet du nœud retenu s'appuie sur le runtime de conteneurs pour lancer le conteneur. Le Pod doit ensuite devenir Ready, c'est-à-dire prêt à recevoir du trafic selon notre sonde. Les EndpointSlices reflètent les destinations éligibles ; la propagation réseau peut prendre un peu de temps. »
[3–4 min : question.]
« Est-ce que Kubernetes corrige un bug de notre application ? Est-ce qu'il garantit que le Pod sera sur un autre serveur physique ? » [Non, il réconcilie les objets selon la configuration et les ressources. Les trois nœuds k3d sont sur une seule VM.] « Nous allons tester la disparition d'un seul Pod, sans toucher au Deployment ni au Service. »

## S71 — 16:43–16:47
[0–1 min : terminal B ; faire vérifier contexte et API dans la fiche TP.]
« Nous travaillons uniquement dans notre cluster de formation. Lancez le contrôle du fichier et la garde de la fiche avant les requêtes. Vérifiez le contexte k3d-cloudshop-k8s et l'adresse de l'API. Si ce n'est pas le bon cluster, ne continuez pas. »
[1–3 min : chacun exécute les commandes de lecture.]
« Tapez kubectl get deployments -n cloudshop. Retrouvez Catalogue à un sur un et Commandes à trois sur trois. Tapez ensuite kubectl get pods -n cloudshop -o wide. L'option wide affiche notamment le nœud. Notez les trois noms de Commandes, leur état Ready et leur nœud. Vérifiez les deux Services et les EndpointSlices avec la fiche. Ne choisissez jamais un Pod système ni Catalogue. »
[3–4 min : contrôle de groupe.]
« Choisissez maintenant un seul nom réel de Commandes, et gardez-le dans vos notes. Si votre état n'est pas celui attendu, si un Pod est déjà en cours de suppression ou si un Service manque, arrêtez-vous et appelez-moi. Nous n'allons pas corriger cet écart en supprimant d'autres ressources. »

## S72 — 16:47–16:54
[0–2 min : expliquer le script et la commande réelle ; montrer uniquement le nom de la cible.]
« Placez-vous dans le dossier recovery indiqué. Lancez bash recover-one.sh. Ce script n'est pas un mécanisme magique : il commence par vérifier la VM de formation, le kubeconfig, les nœuds, le nombre de réplicas, les propriétaires des Pods et les endpoints. Il affiche les noms et demande quel Pod Commandes vous voulez supprimer. La commande Kubernetes qui effectue le changement est kubectl delete pod, suivie du nom réel, avec -n cloudshop et un délai d'attente. La commande affichée sur l'écran est la forme lisible ; le script ajoute le délai et fait les contrôles. Ne tapez pas une seconde fois la commande delete à la main. »
[2–4 min : chacun saisit un nom et la confirmation exacte SUPPRIMER <nom>.]
« Choisissez uniquement un des noms proposés. Lisez la confirmation. Si vous êtes sûr que c'est bien votre Pod Commandes, saisissez SUPPRIMER suivi du nom exact. Le script revérifie l'état avant d'envoyer une seule suppression normale. Pas de --force, pas de scale, pas de suppression du Deployment. Si vous ne confirmez pas, il s'arrête. »
[4–6 min : observer suppression, rollout et contrôle des objets.]
« Maintenant nous attendons. Le ReplicaSet observe qu'il manque un Pod et en crée un nouveau. Ne relancez pas la suppression si le nouveau Pod n'est pas immédiatement Ready. L'attente est bornée. Comparez les noms et les identifiants avant et après. Le Pod choisi doit disparaître ; deux anciens doivent rester, et un nouveau doit être présent. Le placement dépend du Scheduler. »
[6–7 min : noter résultat.]
« Si le script affiche CLASS_RECOVERY_OBJECTS_PASS, ses contrôles d'objets ont réussi. Ce n'est pas encore la preuve de disponibilité métier. Si une erreur survient, gardez la sortie et arrêtez-vous. Nous n'envoyons pas une deuxième suppression. » [Si délai dépassé, basculer plan B ; ne pas masquer l'incident.]

## S73 — 16:54–16:58
[0–1 min : comparer noms, nœuds, endpoints, Services ; faire noter le temps affiché.]
« Vérifiez que le Deployment est revenu à trois sur trois. Les deux autres Pods de Commandes et le Pod Catalogue doivent conserver leur identité ; le Service reste le même. Notez le nouveau nom et les trois destinations prêtes. Le temps affiché mesure la suppression et l'attente de convergence des objets, pas une durée d'interruption pour les clients. »
[1–3 min : chacun lance le test interne puis le test navigateur.]
« Lancez le test interne de la fiche. Il vérifie les produits et la commande simulée via Catalogue. Nous attendons HTTP 200, cinq mille centimes, version 1.0. Comparez le nom de l'instance qui a répondu avec vos trois Pods actuels. Ensuite, si votre tunnel est toujours actif, revenez dans le navigateur Ubuntu. Choisissez deux claviers et cliquez sur Commander. Relevez les cinquante euros et l'instance réellement affichée. Si seul le test interne réussit, nous ne pouvons pas déclarer l'accès navigateur validé. »
[3–4 min : débrief.]
« Dans notre essai ENV-01 du 26 novembre, nous avions observé un remplacement et une commande réussie après récupération. La suppression et l'attente du rollout avaient duré environ trente-deux secondes. Ce n'était pas la durée d'une panne client. Ici, votre durée peut être différente. Une réponse réussie après la récupération ne prouve pas une disponibilité continue pendant la suppression. Pour la mesurer, il faudrait des requêtes pendant toute l'opération et enregistrer les échecs. »

## S74 — 16:58–17:00
[0–1 min : pointer les cinq pictogrammes.]
« Aujourd'hui, nous sommes partis d'une application monolithique, puis de deux microservices. Nous avons travaillé sur la construction et l'exécution des images Docker. Ensuite nous avons créé un cluster, déployé CloudShop, ajouté un accès par Service et augmenté le nombre de réplicas. Si vos contrôles ont réussi, vous avez observé le remplacement d'un Pod. Sinon, dites-moi ce qui reste à vérifier : nous ne comptons pas une démonstration historique comme un TP réussi. »
[1–2 min : question finale et transition.]
« Quelle différence faites-vous entre une image, un conteneur et un Pod ? Quel objet maintient le nombre de Pods et lequel fournit une adresse stable ? » [Image = artefact, conteneur = instance exécutée, Pod = unité Kubernetes, ReplicaSet = nombre, Service = accès stable.] « Demain, nous allons approfondir les objets, la configuration, le réseau et les mises à jour. Fermez seulement le tunnel local A avec Ctrl+C s'il est actif. Gardez le cluster, les trois réplicas et les fichiers. Ne lancez pas de nettoyage. L'import futur sera une préparation séparée, pas un exercice à faire pendant la pause. Merci, à demain. »
[Noter état final, preuve réelle, incidents, temps et questions. Ne pas déclarer un PASS de formation avant validation et répétition.]
