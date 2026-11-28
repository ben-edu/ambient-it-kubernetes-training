# Script oral FR — J1-PM-01 (20 min)
[DRAFT] S35–S39. Paroles à dire entre guillemets ; actions entre crochets. Durées hypothétiques incluant réponses, pauses et manipulations, pas temps de lecture. Les réponses détaillées sont réservées au corrigé. Ne pas lancer le TP avant 13:45 ; aucune création de cluster.

## S35 — 13:30–13:33 (3 min)
[0:00–0:40, reprendre après déjeuner ; montrer les deux serveurs.]
« Rebonjour à tous. Ce matin, nous avons construit et lancé notre boutique CloudShop. Nous avons séparé le Catalogue et les Commandes, fait communiquer les conteneurs et, si les exercices ont réussi, publié des images. Sinon, nous distinguons les étapes réalisées de celles qui restent à faire. Nous n'allons pas changer d'application cet après-midi. Nous allons changer la manière de la gérer. »
[0:40–1:40, pointer les paniers, puis l'incident.]
« Imaginez maintenant que la boutique fonctionne sur plusieurs machines. Une instance de Commandes s'arrête sur la deuxième machine. Qu'avons-nous fait ce matin lorsqu'un conteneur s'est arrêté ? »
[Attendre 15–25 secondes. Solliciter une personne ; attendre sa réponse.]
« Oui, nous avons constaté le problème, puis nous avons relancé le conteneur. C'était possible parce que nous connaissions son nom et sa machine. Docker dispose aussi de politiques de redémarrage. Mais si nous avons beaucoup d'instances, sur plusieurs machines, il faut aussi décider où les placer, maintenir leur nombre et organiser leur accès réseau. Une simple politique de redémarrage locale ne suffit pas à gérer tout le cluster. »
[1:40–3:00, faire verbaliser.]
« Si je veux trois instances de Commandes demain, est-ce que le registre va les créer ? »
[Attendre ; non, il conserve et distribue les images.]
« Exactement. L'image décrit ce qu'on lance. Le registre distribue cette image. Il nous manque une façon de piloter les instances en cours d'exécution. C'est l'orchestration. Avant de parler de Kubernetes, nous allons formuler le problème. »

## S36 — 13:33–13:37 (4 min)
[0:00–1:00, pointer les trois paniers du haut.]
« Notre besoin est simple : je souhaite trois instances de Commandes. Toutes exécutent la même version. Ce nombre est une consigne que nous choisissons. C'est ce qu'on appelle l'état souhaité, ou desired state. »
[Pointer les deux paniers et la place vide ; laisser compter.]
« Combien d'instances sont actuellement en fonctionnement sur ce schéma ? Et combien en manque-t-il ? »
[Attendre les deux nombres : deux, une.]
[1:00–2:30]
« Le nombre deux représente l'état réel observé, ou actual state. Le nombre trois représente l'état que nous voulons. Nous ne changeons pas notre besoin parce qu'une instance a disparu. Nous devons rapprocher ces deux états. Le matin, c'est nous qui avons constaté l'écart et effectué l'action. »
[Pointer les trois symboles du haut et les deux symboles actifs du bas ; faire calculer 3 − 2 = 1. Demander à un autre stagiaire.]
« Si trois instances existent déjà, faut-il en créer une quatrième ? Et si je change ma consigne de trois à deux ? »
[Attendre ; aucune création dans le premier cas, réduction dans le second, en supposant les instances conformes.]
[2:30–4:00]
« Attention, le nombre ne dit pas tout. Une instance peut être lancée mais ne pas être prête à recevoir des demandes. Le nombre souhaité, le nombre de Pods existants et le nombre de Pods prêts sont des informations différentes. Nous allons les observer cet après-midi. Dans ce dessin, on suppose que les deux instances représentées sont prêtes. »
« Notre consigne ne dit pas encore sur quelle machine chaque instance doit se trouver. C'est un autre problème que Kubernetes nous aide à résoudre. Regardons comment le système réagit. »

## S37 — 13:37–13:42 (5 min)
[0:00–1:20, suivre les flèches du dessin, de la consigne à la réalité.]
« Kubernetes est un orchestrateur. Nous lui déclarons un état souhaité, par exemple trois instances de notre service Commandes. Des composants du cluster observent l'état enregistré, comparent cet état avec notre objectif et déclenchent des actions pour les rapprocher. Cette boucle est appelée réconciliation. »
[Pointer l'instance absente et la nouvelle instance ; préciser que le dessin simplifie.]
« Supposons qu'un Pod de Commandes géré par un Deployment disparaisse. Le système constate qu'il manque un Pod et cherche à en créer un nouveau. Le nouveau Pod n'est pas forcément le même : il peut avoir un nouveau nom, une autre adresse IP et être placé sur un autre Node. Nous parlerons des composants précis après la création du cluster. Pour l'instant, retenez la consigne, l'observation et la correction. »
[1:20–3:15, question et reformulation.]
« Est-ce que Kubernetes va nécessairement réussir à remettre trois instances prêtes ? Par exemple, si l'image n'existe pas, que se passe-t-il ? »
[Attendre deux propositions. Reformuler.]
« Kubernetes peut demander la création d'un Pod, mais si le Node ne peut pas obtenir l'image, le conteneur ne démarre pas. Si les ressources sont insuffisantes, un Pod peut rester en attente. Et si notre application contient une erreur, Kubernetes ne réécrit pas le programme. L'orchestrateur ne garantit pas que toute action réussit. »
« Autre exemple : si un processus dans un conteneur s'arrête, le kubelet peut demander au runtime de le redémarrer selon la politique applicable. Ce n'est pas forcément la création d'un nouveau Pod. On distingue ces deux situations. »
[3:15–5:00, poser la question à un troisième stagiaire.]
« Si je débranche la seule machine qui héberge tout mon cluster de laboratoire, Kubernetes pourra-t-il continuer à faire fonctionner notre boutique sur cette machine ? »
[Attendre ; non.]
« Voilà. La réconciliation est utile tant que l'infrastructure nécessaire fonctionne. Elle ne crée pas de ressources physiques supplémentaires. Trois instances ne garantissent pas la haute disponibilité si toutes dépendent de la même machine. »
« Nous allons justement utiliser un cluster avec plusieurs nœuds logiques pour voir leur rôle. Avant de le créer, comparons trois environnements possibles. »

## S38 — 13:42–13:45 (3 min)
[0:00–1:00, montrer le poste/VM et les trois nodes internes.]
« Un cluster Kubernetes est un ensemble de composants de gestion et d'un ou plusieurs nœuds capables d'exécuter des charges. Dans notre laboratoire, une VM Ubuntu héberge Docker. Avec k3d, nous allons lancer des nœuds K3s dans des conteneurs Docker : un server et deux agents. K3s est une distribution Kubernetes ; k3d facilite son exécution locale. Docker, ici, héberge les conteneurs qui représentent les nœuds. À l'intérieur, K3s utilise containerd pour nos charges. »
[1:00–2:10, pointer datacenter puis cloud.]
« Dans un datacenter, on peut installer Kubernetes sur plusieurs machines physiques ou virtuelles distinctes, par exemple avec K3s ou kubeadm. Il faut gérer notamment les machines, le réseau, les mises à jour et le stockage. Dans le cloud, on peut également installer son cluster sur des VM, ou utiliser un service Kubernetes géré. Dans ce dernier cas, une partie de la gestion du control plane est prise en charge par le fournisseur. Les responsabilités exactes dépendent du service. »
[2:10–3:00, question.]
« Dans notre cours, trois Nodes veulent-ils dire trois VM indépendantes ? »
[Attendre ; non.]
« Nous avons une seule VM par environnement de laboratoire, et plusieurs Nodes logiques à l'intérieur. Nous pourrons observer le placement de Pods sur différents Nodes, mais ce n'est pas un test de panne de trois serveurs physiques. L'API et les objets Kubernetes que nous allons apprendre restent les mêmes dans les grandes lignes. Avant de créer ce cluster, revenons une dernière fois à notre environnement Docker. »

## S39 — 13:45–13:50 (5 min)
[0:00–0:45, afficher commande et distribuer fiche, sans résultat.]
« Ouvrez votre terminal dans votre VM de formation. Nous allons uniquement lire l'état actuel, pas arrêter de conteneur et pas modifier le réseau. Utilisez la commande docker ps indiquée. Elle affiche les conteneurs en cours d'exécution. Regardez les colonnes IMAGE, STATUS et NAMES ; retrouvez vous-mêmes le conteneur Commandes parmi les lignes. »
[0:45–2:15, laisser chacun exécuter. Circuler.]
« Identifiez l'instance Commandes qui fonctionne, sans compter le monolithe ni les anciennes instances arrêtées. Notez le nombre et le tag de son image : class-1.1 si notre scénario a réussi, la version applicative est 1.1. Les images golden prévues pour Kubernetes n'ont pas été remplacées. »
[Si permission refusée, utiliser une session Docker prévue par le formateur ; si état différent, noter réel et demander aide. Ne pas recréer.]
[2:15–3:45, faire calculer.]
« Si je souhaite trois instances de Commandes de cette même version, combien en manque-t-il ? Écrivez votre réponse et dites quelles tâches restent à faire si ces instances doivent être réparties sur plusieurs nœuds. Vous n'avez pas à lancer les instances maintenant. »
[3:45–4:30, correction orale rapide ; réponse attendue dans corrigé, adapter au nombre observé.]
« Nous savons lire l'état réel. Nous avons une consigne, mais Docker ps ne transforme pas cette consigne en état réel. Kubernetes va nous permettre de décrire un objectif et de le maintenir, dans la limite des ressources et des configurations disponibles. »
[4:30–5:00, annoncer suite.]
« Maintenant nous allons créer notre propre cluster de laboratoire. Nous garderons les images et les conteneurs du matin. Notre première vérification sera très simple : voir les trois Nodes et vérifier que Kubernetes peut communiquer avec eux. Nous ne déployons pas encore CloudShop. »
[Noter temps réel, erreurs et nombre de réponses. Transition J1-PM-02.]

