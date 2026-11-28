# Script oral FR — J2-AM-02 (S79–S85)
[DRAFT] 30 minutes prévues, à chronométrer. 10 min théorie, 20 min manipulation/observation/correction. Terminal B et état conforme de J2-AM-01. Toutes les valeurs de la slide sont des exemples ou attendus ; les vrais résultats appartiennent aux stagiaires.

## S79 — 09:15–09:20
[0–1 min : rappeler le Pod présenté en S76 ; montrer les trois états en haut.]
« Nous avons vu qu'un Pod contient un ou plusieurs conteneurs. Maintenant nous voulons comprendre ce que Kubernetes nous dit sur son état. Un Pod peut être Pending : il est accepté par Kubernetes, mais ses conteneurs ne sont pas encore tous prêts à démarrer, par exemple parce qu'il attend un nœud ou une image. »
[1–2 min : pointer Running, puis les phases terminales.]
« Running veut dire que le Pod est lié à un nœud, que les conteneurs sont créés et qu'au moins un est en cours d'exécution ou en train de démarrer ou de redémarrer. Cela ne veut pas dire que l'application est prête à répondre. Un Pod peut aussi finir avec la phase Succeeded si ses conteneurs se terminent avec succès, ou Failed si au moins un se termine en échec et qu'ils sont tous arrêtés sans redémarrage prévu. Unknown existe aussi, par exemple si Kubernetes ne peut pas obtenir son état. Le dessin ne montre qu'une trajectoire possible. Nos Deployments CloudShop exécutent des services durables, pas des tâches conçues pour terminer. Nous verrons les Jobs plus tard. »
[2–4 min : montrer les deux zones READY.]
« Dans kubectl get pods, la colonne STATUS est un affichage synthétique ; elle peut afficher ContainerCreating ou CrashLoopBackOff, qui ne sont pas des phases du Pod. Regardez maintenant READY. Dans notre Pod à un seul conteneur, zéro sur un signifie que ce conteneur n'est pas prêt. Un sur un signifie qu'il est prêt. Notre manifeste utilise une sonde HTTP /health sur le port 8080. Si elle ne réussit pas, le conteneur peut fonctionner sans être prêt. La condition Ready du Pod dépend aussi des éventuelles autres conditions de préparation. Nous n'avons pas ajouté de readiness gates ici. »
[4–5 min : question et transition.]
« Un Pod Running 0/1 peut-il servir normalement toutes les commandes ? » [Non, on ne le suppose pas ; pas normalement éligible via le Service avec notre configuration.] « Et un Pod Ready 1/1 garantit-il toutes les commandes ? » [Non, une sonde et une fonction métier sont deux vérifications différentes.] « Il faut donc savoir trouver le bon Pod avant de le diagnostiquer. »

## S80 — 09:20–09:25
[0–2 min : pointer l'étiquette puis les trois Pods verts.]
« Depuis hier, nous avons trois Pods Commandes. Leurs noms sont différents et peuvent changer avec les remplacements. Si nous cherchons uniquement par nom, il faut connaître chaque nom. Kubernetes propose des labels : de petites étiquettes de type clé égale valeur. Dans CloudShop, la clé est app. La valeur est commandes pour nos trois Pods de Commandes, catalogue pour le Pod Catalogue. Les trois Pods peuvent avoir exactement le même label app=commandes. Ce label n'est donc pas un identifiant unique. »
[2–4 min : suivre la loupe et les branches.]
« Le selector est une condition pour retrouver des objets. Ici la condition est app=commandes. Les trois Pods verts correspondent ; le Pod bleu ne correspond pas. Le filtre ne déplace ni ne crée de Pod. Kubernetes utilise aussi les labels pour d'autres objets. Un Service, par exemple, a un selector pour retrouver les Pods candidats à recevoir le trafic. Le Deployment et le ReplicaSet ont leurs propres selectors de gestion. C'est pour cela qu'il ne faut pas changer au hasard des labels utilisés par ces objets. Notre exercice va afficher et filtrer les labels existants, sans les modifier. »
[4–5 min : faire prédire.]
« Si je sélectionne app=catalogue, combien de Pods dois-je trouver dans notre état de départ ? Et avec app=commandes ? » [Attendre ; 1 et 3.] « Vérifions sur vos machines, puis gardons le nom d'un seul Pod pour les commandes suivantes. »

## S81 — 09:25–09:29
[0–1 min : terminal B ; garde DaaS selon TP et arrêt si écart.]
« Reprenez le terminal de formation. Le contexte et le cluster doivent être ceux que nous venons de vérifier. Lancez notre garde habituelle. Si elle échoue, arrêtez-vous. Nous ne recréons rien. »
[1–2 min : première commande.]
« Tapez kubectl get pods -n cloudshop --show-labels. Vous connaissez déjà get et le namespace. Show-labels ajoute la colonne des labels. Cherchez app=commandes et app=catalogue. Vous pouvez voir aussi pod-template-hash, ajouté par le Deployment ; gardez-le tel quel. »
[2–3 min : deuxième commande et variante de la fiche.]
« Maintenant kubectl get pods -n cloudshop -l app=commandes. L'option -l, c'est le selector de labels. Nous demandons une liste filtrée à Kubernetes. Vous devriez retrouver trois Pods. Changez seulement la valeur de la condition dans la commande de lecture : app=catalogue. Combien voyez-vous ? » [Comparer avec prédiction.]
[3–4 min : chacun choisit un nom Commandes de la liste, pas Catalogue.]
« Les Pods A, B et C sur la slide sont des exemples. Copiez le vrai nom d'un Pod Commandes prêt dans vos notes. Ne confondez pas le label app=commandes, le nom du Service commandes et le nom du Pod. Gardez cette cible pour le reste du TP. Si le nombre est inattendu, signalez-le et ne modifiez aucun label. »

## S82 — 09:29–09:33
[0–1 min : saisir le nom avec read -r POD dans le même terminal, vérifier get du Pod et labels, selon fiche.]
« Pour ne pas recopier le long nom à chaque commande, nous allons le conserver dans une variable du terminal, POD. Tapez read -r POD, puis saisissez le nom exact du Pod Commandes choisi et validez. Cette variable existe dans votre terminal, pas dans Kubernetes. Dans les commandes suivantes, dollar POD entre guillemets représente ce nom. Vérifiez que la commande get retourne le Pod choisi, app=commandes et Ready. Sinon arrêtez-vous. »
[1–3 min : montrer les trois zones de la slide, exécuter describe.]
« Tapez kubectl describe pod, puis la variable POD entre guillemets et -n cloudshop, comme sur l'écran. Describe nous donne beaucoup plus de détails que get. Retrouvez le nom, le nœud et les labels. Descendez vers Controlled By : notre Pod est géré par un ReplicaSet. Retrouvez Containers, Image et State. Dans notre scénario nous attendons l'image Commandes 1.0. Regardez Ready et Restart Count. Puis Conditions et Events. Les événements peuvent nous aider à comprendre pourquoi un Pod n'est pas prêt. »
[3–4 min : contrôle.]
« Si vous ne voyez pas d'événement récent, cela peut être normal. Les événements ne constituent pas un historique illimité. Notez le nœud, l'image et le nombre de redémarrages réellement affichés. N'utilisez pas un ancien nom si le Pod a disparu depuis la sélection. Appelez-moi. » [Ne pas diffuser de sorties contenant des informations sensibles ; lab fictif.] « Maintenant, regardons ce que le programme écrit. »

## S83 — 09:33–09:37
[0–1 min : pointer le Pod et la flèche vers les logs.]
« Describe décrit l'objet Kubernetes et ses événements. Logs, lui, donne accès aux sorties standard et d'erreur du conteneur que Kubernetes peut récupérer. Ce sont deux sources différentes. Nous lisons les logs du même Pod. »
[1–3 min : exécuter.]
« Tapez kubectl logs, la même variable, le même namespace, et --tail=5. Tail signifie que nous demandons au plus les cinq dernières lignes, pour ne pas afficher tout le journal. Dans notre application CloudShop, les requêtes produisent des lignes JSON avec component, version, instance, method, path, status et duration_ms. Lisez une ligne réelle si elle existe. Quel composant l'a écrite ? Quel chemin a été demandé ? Quel statut est visible ? Duration_ms est un temps côté application, pas la latence complète vue par le navigateur. »
[3–4 min : interpréter et répondre.]
« Si vous voyez GET /health avec 200, c'est la réponse à une vérification de santé. Ce n'est pas une commande client. Vous pouvez voir une autre route ou un événement startup ; ne forcez pas la sortie à ressembler à la slide. Si rien ne s'affiche ou si une erreur apparaît, notez-le ; nous vérifierons l'état du Pod. Nous ne générons pas de requêtes supplémentaires dans ce bloc. » [Comparer deux observations et distinguer logs / événements.] « Pour aller un peu plus loin, nous allons lire un fichier dans le conteneur. »

## S84 — 09:37–09:41
[0–1 min : pointer terminal puis conteneur.]
« kubectl exec permet d'exécuter une commande dans le conteneur d'un Pod. Ici nous voulons seulement lire le fichier /app/VERSION. Le Dockerfile de Commandes écrit ce fichier lors du build. Ce n'est pas une installation ou un changement de configuration. »
[1–3 min : détailler la commande et laisser chacun exécuter.]
« Tapez kubectl exec, puis dollar POD entre guillemets, -n cloudshop, deux tirets, puis cat /app/VERSION. Les deux tirets séparent les options de kubectl de la commande lancée dans le conteneur. Cat affiche le contenu du fichier. Nous n'avons pas besoin d'un terminal interactif ici. Nous attendons 1.0 parce que c'est notre version du jour 1. Notez la vraie valeur. Si vous avez plusieurs conteneurs dans un autre Pod, il faut identifier celui que vous voulez, avec l'option -c suivie de son nom ; dans CloudShop aujourd'hui, chaque Pod n'en a qu'un. »
[3–4 min : question et prudence.]
« Où s'exécute cat ? Sur votre Ubuntu ou dans le conteneur Commandes ? » [Dans le conteneur.] « Et est-ce que cat change le fichier ? » [Non.] « Exec pourrait aussi lancer des commandes qui écrivent ou modifient une application ; ce n'est pas ce que nous faisons. Ne lancez pas de shell, d'installation ou de commande de modification. Si le fichier est absent ou la version différente, notez le problème. »

## S85 — 09:41–09:45
[0–2 min : relier schéma et commande.]
« Revenons aux labels. Tapez kubectl describe svc commandes -n cloudshop. Svc est l'abréviation de Service. Repérez Selector et les informations d'endpoints si elles sont affichées. Notre selector est app=commandes. Comparez avec le filtre de S81. C'est le même critère, mais pas la même opération : votre get sélectionne des objets pour les afficher ; le Service utilise son selector pour définir ses destinations candidates. »
[2–3 min : lire les IP et EndpointSlices selon la fiche.]
« Regardez les Pods avec l'option wide, puis les EndpointSlices qui portent le label kubernetes.io/service-name=commandes. Comparez les adresses. Kubernetes suit aussi l'état de préparation des endpoints. La fiche demande de lire ready et terminating dans le YAML si nécessaire. Nous attendons les trois destinations prêtes, sans imposer leur ordre. Le label seul ne garantit pas qu'un endpoint soit prêt ni que chaque requête réussisse. »
[3–4 min : correction et transition.]
« Quelles commandes avons-nous utilisées aujourd'hui ? Get pour la liste, describe pour les détails, logs pour les sorties de l'application et exec pour lancer une commande. Les labels nous ont permis de retrouver les Pods sans connaître tous leurs noms. Nous n'avons changé ni label ni Deployment. Vérifiez que Catalogue reste à un sur un et Commandes à trois sur trois. Gardez le cluster. Dans le bloc suivant, nous allons changer une configuration de manière déclarative, sans reconstruire l'image. »
[Noter temps, vrais noms, versions, logs, états, écarts et compréhension. Aucun PASS nouveau avant répétition.]

[C04c — S82–84] « Notez aussi l'UID du Pod par la commande ciblée de la fiche. Un nom ne suffit pas toujours à identifier un objet. Avant de lire les logs et la version, vérifiez que c'est toujours le même objet ; si l'UID change, nous notons une observation interrompue, pas un résultat fabriqué. » L'ajout d'un contrôle UID doit être chronométré. Aucun label d'un Pod géré modifié.
