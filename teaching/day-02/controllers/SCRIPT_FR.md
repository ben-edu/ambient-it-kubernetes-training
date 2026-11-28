# Script oral FR — J2-AM-05 (S106–S114)
[DRAFT] 45 minutes prévues ; 20 théorie, 25 manipulation et correction. Chronométrer en répétition. Terminal B VM dédiée ; A fermé. Les images et valeurs attendues ne sont pas des preuves d'exécution.

## S106 — 11:25–11:30
[0–1 min : revenir à la boutique et pointer les trois illustrations.]
« Depuis hier, nous avons déployé CloudShop. Notre Catalogue doit rester disponible et le service Commandes doit garder ses trois réplicas. Nous avons aussi vu comment le Service permet de retrouver les Pods. Mais tous les programmes n'ont pas besoin de fonctionner en permanence. Aujourd'hui, nous allons choisir le bon contrôleur en fonction du travail à faire. »
[1–3 min : pointer Deployment, Job, DaemonSet successivement.]
« Pour un site web ou une API qui doit servir des clients dans la durée, on utilise souvent un Deployment. Il conserve la consigne de réplicas par ses ReplicaSets et gère les changements déclaratifs du template. Quand nous changerons la version de Commandes cet après-midi, il nous aidera à organiser le remplacement des Pods. Ce principe fait partie d'une stratégie de déploiement cloud-native : décrire l'état souhaité, laisser les contrôleurs agir, vérifier le résultat et conserver une possibilité de retour. Nous ne promettons pas pour autant une disponibilité parfaite.
Pour une tâche qui se termine, par exemple calculer un rapport ou traiter un lot de données, un Job est plus adapté. On veut un résultat et une fin, pas maintenir le processus toujours actif.
Enfin, pour un agent qui doit être présent sur chaque nœud éligible, par exemple un collecteur de journaux, un DaemonSet est utile. Le nombre de Pods dépend des nœuds concernés, pas d'un nombre de réplicas choisi comme pour un Deployment. »
[3–4 min : solliciter trois réponses.]
« Je vous donne trois besoins : garder trois instances d'une API ; produire un rapport à la fin d'un calcul ; lire les journaux sur chaque nœud. Quel contrôleur choisissez-vous pour chacun ? » [Attendre : Deployment, Job, DaemonSet ; reformuler en cas d'erreur.]
[4–5 min : transition.]
« Un même fichier YAML peut décrire n'importe lequel de ces objets, mais leur comportement n'est pas le même. Commençons par le programme qui doit terminer son travail. »

## S107 — 11:30–11:35
[0–2 min : suivre les flèches du Job vers le Pod puis Complete.]
« Un Job crée et surveille un ou plusieurs Pods pour obtenir un nombre de réussites. Dans notre exemple, un Pod calcule la somme des carrés des nombres de 1 à 100 000. Il affiche un résultat, puis le processus se termine. Si le Pod finit normalement avec un code de sortie zéro et que le Job a atteint sa cible, nous attendons la condition Complete. Un Pod Completed avec READY 0/1 est normal ici : il n'a pas besoin de continuer à fonctionner.
Regardez completions : le nombre de réussites attendu. Parallelism indique le nombre de Pods que le contrôleur peut faire travailler en parallèle, sous réserve des ressources et de la configuration. Ici les deux valent 1. BackoffLimit vaut zéro : nous ne demandons pas de nouvelle tentative après un échec comptabilisé. ActiveDeadlineSeconds borne la durée d'activité du Job à 60 secondes. »
[2–4 min : relier aux limites et aux usages.]
« Un calcul plus intensif peut diviser les données en lots, employer plusieurs Pods, demander plus de CPU ou de mémoire et nécessiter un stockage des résultats. Il faut prévoir ce découpage et gérer les échecs. Notre petit calcul sert seulement à observer le cycle de vie, avec une limite de CPU de 100 millicores et de mémoire de 64 Mi. Ce n'est pas une mesure de capacité ni une simulation de calcul distribué. Une tâche doit aussi être conçue pour supporter une éventuelle exécution répétée : Kubernetes ne garantit pas exactement une exécution. »
[4–5 min : question.]
« Quelle différence avec Catalogue ? Doit-on redémarrer en permanence un calcul déjà réussi ? » [Non.] « Nous vérifierons séparément l'état du Job, le code de sortie du Pod et le résultat du calcul. Passons maintenant au contrôleur qui maintient un nombre de Pods. »

## S108 — 11:35–11:40
[0–2 min : pointer Deployment, RS, Pods.]
« Vous avez déjà vu un ReplicaSet hier, même si vous avez travaillé surtout avec les Deployments. Le Deployment Commandes a demandé trois réplicas. Le ReplicaSet actif maintient le nombre de Pods correspondant à son selector. Si un Pod disparaît, le contrôleur cherche à revenir à la consigne. Si nous demandons un autre nombre, il adapte les Pods. Le template contient la description des Pods à créer.
Regardez les flèches : le Deployment gère le ReplicaSet ; le ReplicaSet contrôle ses Pods. Les ownerReferences de ces objets permettent de vérifier cette relation. Le selector et les labels du template doivent correspondre ; il faut éviter que deux contrôleurs sélectionnent les mêmes Pods. »
[2–4 min : distinguer expérimentation et usage réel.]
« Dans une application ordinaire, on privilégie le Deployment pour gérer les réplicas et les mises à jour. Il crée et contrôle les ReplicaSets nécessaires au changement de version. On ne modifie donc pas directement un ReplicaSet appartenant à notre Deployment Commandes : le Deployment pourrait réconcilier la consigne. Pour comprendre le mécanisme seul, nous allons créer un ReplicaSet autonome de test nommé lab-workers, sans label app de CloudShop. Nous utiliserons la même image Python déjà importée, mais pas le programme Commandes. Les workers sont simplement des processus qui restent actifs ; ils ne réalisent pas de travail métier. »
[4–5 min : prédiction.]
« Si replicas vaut 1, puis 3, combien de Pods prêts attendons-nous après convergence ? Est-ce que cela impose trois nœuds différents ? » [1 puis 3 ; non.] « Le placement peut être différent d'une machine à l'autre. Le DaemonSet répond à un autre besoin. »

## S109 — 11:40–11:45
[0–2 min : suivre le DaemonSet vers chaque rectangle de nœud.]
« Imaginez que nous voulions collecter des informations sur chacun des nœuds. Trois réplicas ordinaires ne garantissent pas qu'il y en aura un sur chaque nœud. Un DaemonSet vise un Pod sur chaque nœud éligible. Si un nouveau nœud correspond aux critères, le contrôleur peut y créer un Pod. Si un nœud est retiré, son Pod ne doit plus être maintenu sur ce nœud. »
[2–4 min : expliquer les conditions et le futur usage.]
« Éligible signifie que le nœud correspond aux contraintes, par exemple un label de système Linux, les taints et tolerations, les ressources et les conditions du cluster. Les DaemonSets possèdent certaines tolerations ajoutées automatiquement, mais cela ne veut pas dire que tous les nœuds acceptent tous les Pods. Pour rendre notre exercice simple, nous vérifierons trois nœuds Ready Linux, disponibles et sans taint bloquant, avant de créer quoi que ce soit. Nous n'enlevons aucun taint, nous ne modifions pas les nœuds.
Notre petit agent affiche son nom de nœud, reçu grâce au Downward API, puis reste en fonctionnement. Il ne lit aucun fichier de l'hôte et ne collecte pas de vrais logs. Cet après-midi et demain, nous verrons le vrai cas des journaux distribués. »
[4–5 min : question et transition.]
« Si j'ai trois Pods d'un ReplicaSet, sont-ils forcément sur trois nœuds ? Et si notre DaemonSet couvre trois nœuds éligibles ? » [Non ; un Pod par nœud après convergence attendue.] « Attention, nos trois nœuds k3d sont des nœuds logiques dans une VM. Vérifions maintenant cela avec Kubernetes. »

## S110 — 11:45–11:50
[0–1 min : terminal B, cd et check.sh start.]
« Reprenez le terminal B de la VM de formation, avec le kubeconfig dédié. Entrez dans le dossier controllers et lancez bash check.sh start. La garde vérifie la destination, l'état CloudShop, les trois nœuds et l'absence de noms ou labels en collision. Si une vérification échoue, arrêtez-vous et appelez-moi. Notez le snapshot de CloudShop ; nous voulons le retrouver à la fin. »
[1–2 min : lire job.yaml, montrer les champs.]
« Tapez cat job.yaml. Regardez apiVersion : batch/v1, kind : Job, metadata : nom, namespace et label du TP, puis spec. Dans le template, restartPolicy Never indique qu'on ne redémarre pas le conteneur dans le même Pod après sa terminaison. Le programme utilise Python déjà présent dans l'image Commandes 1.0. Command et args remplacent la commande de l'image : nous ne lançons pas le serveur Commandes. Les limites de ressources sont préparées. »
[2–4 min : create, get UID, wait et check.]
« Tapez kubectl create -f job.yaml. Create refuse un objet de même nom déjà présent ; ne l'écrasez pas. Relevez l'UID du Job avec la commande de la fiche. Puis attendez la condition Complete avec kubectl wait et son timeout. Lancez bash check.sh job. Le script contrôle le propriétaire, le statut Succeeded et le code zéro, puis lit le résultat numérique du calcul. »
[4–5 min : faire expliquer.]
« Comparez les résultats réellement affichés. Si le Pod est Completed et READY 0/1, pourquoi est-ce normal ? » [Le calcul est fini.] « Si le résultat ne correspond pas ou si le Job échoue, nous gardons la sortie. Nous ne relançons pas automatiquement le Job. »

## S111 — 11:50–11:55
[0–2 min : lire replicaset.yaml et question.]
« Ouvrez replicaset.yaml. API apps/v1, kind ReplicaSet. Spec.replicas vaut un. Regardez matchLabels et les labels du template : même clé training.cloudshop/controller, même valeur replica. Ce n'est ni app=catalogue ni app=commandes. Le conteneur affiche un marqueur puis attend. Pas de Service, pas de port publié, pas de véritable worker de production. »
[2–4 min : create et UID, wait.]
« Tapez kubectl create -f replicaset.yaml, puis relevez l'UID. Nous attendons que readyReplicas vaille un avec la commande wait de la fiche. Ensuite bash check.sh rs1 vérifie le nombre de Pods prêts et leur propriétaire. Affichez les Pods filtrés par le label de l'exercice et notez le vrai nom et le nœud. »
[4–5 min : correction et prédiction.]
« Ce Pod est prêt au sens Kubernetes : il fonctionne et ses conditions sont remplies. Notre processus de test n'a pas de sonde métier ; cela ne prouve pas qu'il fournit un service. Quel résultat attendez-vous si nous passons à trois ? » [Trois Pods prêts, pas trois machines garanties.] « Nous allons modifier uniquement ce ReplicaSet autonome. »

## S112 — 11:55–12:00
[0–1 min : prédire et montrer cible.]
« Avant d'exécuter, vérifiez le résultat rs1 et le nom du contrôleur : lab-workers. Ne sélectionnez pas le ReplicaSet de Commandes. Nous allons changer une consigne, pas fabriquer manuellement deux Pods. »
[1–3 min : scale, attendre.]
« Relisez l'UID de lab-workers et comparez à votre note. Exécutez la commande exacte de la fiche avec --current-replicas=1 et --replicas=3. Rs est l'abréviation de ReplicaSet ; la première option exige une consigne à un et la seconde demande trois. La forme courte de la slide explique la mutation, ne la lancez pas en plus. Attendez la valeur trois de readyReplicas. Si la convergence dépasse le délai, ne répétez pas la commande. Lancez bash check.sh rs3. Ce script compare la consigne, la génération observée, le nombre de Pods prêts et leur propriétaire. »
[3–5 min : afficher placement et comparer.]
« Regardez les noms et les nœuds affichés. L'UID du ReplicaSet doit rester le même que tout à l'heure. Vous pouvez voir plusieurs Pods sur un seul nœud. Notez la distribution réelle, sans inventer une répartition équilibrée. Les trois Pods de Commandes existaient déjà et n'ont pas été ciblés par notre commande. Pourquoi garder un Deployment pour une application durable ? » [Mises à jour et gestion déclarative de ReplicaSets.] « Voyons maintenant le placement par nœud. »

## S113 — 12:00–12:05
[0–2 min : lire daemonset.yaml.]
« Regardez daemonset.yaml : apps/v1, kind DaemonSet. Nous n'avons pas de champ replicas. Le selector et le template utilisent la valeur daemon de notre label dédié. NodeSelector exige Linux. Le conteneur exécute un programme de démonstration qui affiche le nom du nœud, obtenu avec fieldRef spec.nodeName. C'est une information du Pod injectée dans une variable ; pas besoin de donner accès à l'API au conteneur. »
[2–4 min : create, UID, rollout et contrôle.]
« Tapez kubectl create -f daemonset.yaml, notez l'UID, puis attendez rollout status. Lancez bash check.sh ds. Nous attendons trois Pods prêts, appartenant au DaemonSet, sur les trois vrais nœuds de notre cluster, et un log AGENT_NODE cohérent pour chacun. Regardez la colonne NODE avec get pods -o wide. »
[4–5 min : interpréter.]
« Comparez cette répartition avec celle de votre ReplicaSet. Si un nœud n'est pas éligible ou si un Pod reste Pending, notez la cause observée. Ne changez ni taint ni label du nœud, ne déployez pas de conteneur privilégié. Nous avons observé un modèle d'agent, pas un vrai collecteur de logs. »

## S114 — 12:05–12:10
[0–1 min : identifier les objets, accord du formateur.]
« Nous avons créé trois contrôleurs de test. Nous devons retirer ces objets avant de continuer avec CloudShop. Nous ne supprimons pas le namespace ni les Deployments de l'application. Uniquement si les trois contrôleurs ont été créés dans ce TP, avec les UID que vous avez notés et mon accord, lancez bash check.sh cleanup. »
[1–3 min : expliquer les confirmations.]
« Le script vérifie les noms, labels, images et propriétaires des contrôleurs. Il demande les trois UID notés à la création, puis la phrase SUPPRIMER CONTROLEURS TP. Ne confirmez pas si une valeur diffère. Il supprime le DaemonSet, le ReplicaSet puis le Job avec une suppression en cascade foreground, qui attend normalement le retrait de leurs dépendants. Les contrôles sont successifs, pas atomiques. En cas d'arrêt, ne relancez pas aveuglément. Si nous n'avons créé qu'une partie des objets, je ferai le retour ciblé selon la procédure de correction. »
[3–5 min : vérifier et résumer.]
« Le script contrôle ensuite l'absence des objets du TP, relance la garde CloudShop et le test d'ordre interne. Comparez les snapshots : noms, UID, adresses et états. Attendu : un Catalogue, trois Commandes, les deux Services ClusterIP, une commande simulée HTTP 200, total 5000 centimes, version 1.0. Relevez les résultats réels. Nous gardons le cluster. Pour conclure : un Job vise un travail terminé, un ReplicaSet maintient une quantité, un DaemonSet vise une instance par nœud éligible. Nous allons vérifier maintenant si vous savez choisir l'objet et expliquer le résultat sans simplement réciter une commande. »
[Consigner chaque critère et durée réelle. Aucun résultat de classe présumé ; si nettoyage incomplet, diagnostic avant toute autre mutation.]

[C04c] Le Job de calcul est volontairement court ; le résultat exact et la condition Complete prouvent le traitement fini, non une capacité de calcul intensif ni une exécution exactement une fois. Le DS de test ne collecte pas de vrais logs ; J2-PM-01 introduit Fluentd.
