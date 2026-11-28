# Script oral FR — J2-PM-02 (S128–S139)
[DRAFT] 14:10–15:10 ; 15 min théorie / 45 min pratique prévues. VM dédiée isolée. Aucun résultat de classe présumé. Terminal B pour contrôle et mutation, C pour trafic, A (port-forward) fermé. Préparer les deux terminaux avant la mutation ; les passages S133→134 et S137→138 doivent être synchronisés.

## S128 — 14:10–14:15
[0–1 min : pointer Catalogue et Service, rappeler les trois Commandes.]
« Nous avons maintenant un moyen de collecter les logs. Revenons à notre boutique. Hier, nous avons déployé deux composants séparés. Nous pouvons donc changer Commandes sans reconstruire ni redéployer Catalogue. C'est l'intérêt de séparer nos services, à condition que leurs interfaces restent compatibles. »
[1–3 min : montrer le résultat 1.1 et expliquer image/template.]
« Notre image Commandes 1.1 est déjà construite. Dans le code réel, si la version vaut 1.1, on ajoute au message de confirmation les mots Merci pour votre commande. Le calcul du total ne change pas. Deux claviers valent toujours cinquante euros, le résultat reste au format JSON connu par Catalogue. Le numéro de version vient du fichier VERSION de l'image, il ne s'agit pas d'une variable de configuration injectée au démarrage. 
Nous ne modifions pas l'adresse de Service, son selector ni le nombre de réplicas voulu. Nous changeons uniquement l'image dans le template de Pods du Deployment Commandes. Le Deployment va organiser la création et le remplacement des Pods. Les logs des nouveaux Pods contiendront aussi la nouvelle version. »
[3–5 min : question, attendre réponse.]
« Si je change l'image de Commandes, dois-je changer le code de Catalogue ? » [Attendre : non si contrat compatible.] « Et quel objet dois-je modifier : le Service, un Pod isolé, le ReplicaSet géré ou le Deployment ? » [Deployment.] « Ce n'est pas le rôle du Service de mettre à jour des Pods. Voyons comment le Deployment contrôle la transition. »

## S129 — 14:15–14:20
[0–2 min : suivre les trois états illustrés.]
« Nous partons de trois Pods Commandes 1.0. Avec la stratégie RollingUpdate, le Deployment fait évoluer les ReplicaSets associés aux deux templates. Il peut créer de nouveaux Pods et retirer progressivement les anciens au lieu de tout arrêter d'un coup. Un nouveau Pod doit satisfaire ses conditions de disponibilité pour que le contrôleur poursuive la progression selon les limites prévues. La sonde de readiness HTTP sur /health aide à exclure les Pods non prêts des destinations ordinaires du Service. »
[2–4 min : calculer sur le schéma.]
« Notre manifeste initial n'a pas choisi de stratégie particulière : l'API utilise normalement RollingUpdate, avec maxSurge et maxUnavailable à 25 pour cent. Pour trois réplicas, 25 pour cent donne 0,75. MaxSurge est arrondi vers le haut, donc un Pod supplémentaire. MaxUnavailable est arrondi vers le bas, donc zéro. Le contrôleur vise ainsi trois disponibles et au plus quatre Pods hors terminaison au cours de cette transition nominale. Les Pods en cours de terminaison peuvent encore consommer des ressources ; ce n'est pas une borne absolue du nombre de processus. 
Le schéma du milieu est une possibilité, pas un ordre exact garanti. Si le nouveau Pod ne peut pas démarrer, le rollout peut rester bloqué. Si la sonde ne vérifie pas toute la logique métier, un Pod prêt peut encore répondre avec une erreur. Et des incidents de réseau ou de ressources peuvent arriver. »
[4–5 min : question.]
« Quelle différence avec une stratégie Recreate qui arrête les anciens avant de déployer les nouveaux ? » [Transition progressive contre interruption possible.] « Est-ce que maxUnavailable zéro garantit qu'aucune requête ne sera perdue ? » [Non.] « Nous allons donc mesurer des requêtes pendant la transition, sans prétendre mesurer tout le temps d'indisponibilité. »

## S130 — 14:20–14:25
[0–2 min : pointer Deployment, RS 1.0 et 1.1.]
« Lorsque le template du Deployment change, Kubernetes crée une révision. La configuration des templates est conservée dans les ReplicaSets gérés, selon la limite d'historique. Une simple variation du nombre de réplicas ne crée pas une nouvelle révision du template. Attention : une révision n'est pas la version commerciale de l'application. Notre image 1.0 peut correspondre à un numéro de révision différent de un. »
[2–4 min : pointer flèche retour.]
« Si la nouvelle version pose problème, nous pouvons choisir un template antérieur avec rollout undo. Le contrôleur effectue alors un nouveau rollout vers le template choisi. Il peut réutiliser un ancien ReplicaSet et attribuer un nouveau numéro de révision ; les anciens Pods ne reviennent pas avec leurs anciens UID. Un rollback du Deployment ne restaure pas une base de données, un Service, une ConfigMap externe ou un cluster entier. Dans notre cas, l'application ne persiste pas les commandes et les deux versions sont compatibles, donc le retour est simple à comprendre. En production, il faut vérifier les migrations, les contrats et la disponibilité des images. »
[4–5 min : faire prédire.]
« Pourquoi noter le numéro de révision avant la mise à jour plutôt que d'écrire undo vers la révision 1 sans vérifier ? » [Le numéro réel peut être différent ; le template doit être connu.] « Gardez cette règle : lire, identifier, vérifier, modifier seulement l'objet autorisé, vérifier de nouveau. »

## S131 — 14:25–14:30
[0–2 min : Terminal B, dossier rolling-update.]
« Nous n'allons travailler que dans notre VM de formation. Vérifiez le kubeconfig dédié, puis entrez dans le dossier rolling-update. Le terminal A reste fermé. Lancez bash check.sh start. La garde vérifie notre destination, l'état CloudShop du matin, l'absence des objets temporaires ciblés, le tunnel et la présence des deux images Commandes dans les trois nœuds. Les images doivent avoir été importées hors classe après la création du cluster. Ne faites pas de pull maintenant. »
[2–4 min : lire les sorties STATE, INFO, REVISION, ORDER.]
« Le contrôle utilise notre snapshot J1 et adapte seulement la version attendue. Il lit le template et la stratégie du Deployment, puis /info dans chacun des quatre Pods. Il vérifie une commande simulée via Catalogue. Nous attendons version 1.0 et le message initial. Notez le snapshot : UID des Deployments et du ReplicaSet actif, noms, UID, IP et redémarrages des Pods, Services et endpoints. Regardez aussi l'état du receiver et des collecteurs Fluentd, comparez au relevé précédent. »
[4–5 min : décision.]
« Si la garde échoue ou si l'application n'est pas dans cet état, stop. Nous ne changeons pas le nombre de réplicas ni les images pour rendre les résultats conformes à la slide. Si Fluentd a un écart, nous le diagnostiquons ; une poursuite sans preuve centrale doit être une décision explicite du formateur, avec résultat logs partiel. »

## S132 — 14:30–14:35
[0–2 min : afficher Deployment et history.]
« Tapez les commandes get et rollout history de la fiche. Nous allons lire l'annotation de révision du Deployment et le ReplicaSet actif. Le label app=commandes permet de filtrer les RS de ce composant, mais il faut aussi vérifier le propriétaire. Le script a déjà vérifié le lien entre le RS actif et le Deployment et que la révision active correspond à l'image 1.0. »
[2–4 min : saisir variables dans B.]
« Dans le terminal B, tapez read -r REV, puis saisissez le numéro réel affiché par le contrôle et par kubectl get. Cette variable sera utilisée pour le retour arrière, ne fermez pas ce terminal. Comparez au résultat de rollout history avec --revision. Relevez l'UID du RS actif dans le snapshot. Ensuite définissez IMAGE avec la référence complète de la nouvelle image, telle que dans la fiche. Cette variable ne change encore rien dans Kubernetes. Elle évite une longue commande sur la slide. »
[4–5 min : question.]
« Quel est le numéro de version de l'image ? Quel est le numéro réel de révision ? Ce sont deux choses distinctes. Si vous obtenez un résultat différent de votre première observation, arrêtez-vous. Préparons maintenant le trafic avant de changer l'image. »

## S133 — 14:35–14:40
[0–3 min : ouvrir C, exporter kubeconfig, cd, préparer dossier local et pipeline avec tee sans exécuter la commande de trafic trop tôt.]
« Dans un nouveau terminal C, utilisez le même kubeconfig dédié et le même dossier. Nous allons enregistrer les résultats dans un dossier temporaire privé avec mktemp. Activez pipefail pour que le résultat du script ne soit pas masqué par tee. Tee affiche et enregistre la sortie. Les données sont fictives ; ne publiez pas de logs individuels sur Git. 
Le script exécute du Python dans le Pod Catalogue et envoie les mêmes commandes simulées P01 quantité deux pendant environ 90 secondes. Une seule requête à la fois, une pause de 0,5 seconde après chaque réponse, sans retry automatique. Pour chaque échantillon, nous gardons heure UTC de début et fin, durée, statut HTTP, version, instance et éventuelle erreur. Il n'y a pas de débit garanti, ni mesure de charge. »
[3–5 min : expliquer coordination ; en fin de slide uniquement, préparer B et C côte à côte.]
« Ne démarrez pas le script maintenant si nous ne sommes pas prêts à modifier l'image. Préparez la commande B, sans l'exécuter. À mon signal, en fin de cette slide, lancez le trafic C. Attendez les premières réponses 1.0 valides. Gardez C actif et passez immédiatement à B. Si vous ne voyez pas une ligne valide ou si le trafic a déjà terminé, ne lancez pas la mutation. »
[Le formateur coordonne sans attendre la totalité des cinq minutes après démarrage ; noter le vrai début. Pas de second trafic concurrent.]

## S134 — 14:40–14:45
[0–1 min : dès premiers échantillons v1.0 ; accord formateur, date UTC, contrôle cible.]
« Vérifiez que le trafic tourne encore et que IMAGE contient la référence complète de Commandes 1.1. Tapez date -u pour relever l'heure, puis kubectl set image deploy/commandes commandes="$IMAGE" -n cloudshop. Deploy est l'abréviation de Deployment ; le premier commandes est son nom, le second avant le signe égal est le nom du conteneur. Le signe égal associe ce conteneur à sa nouvelle image. Nous ne changeons que cette cible. »
[1–3 min : get rs/pods, rollout status, date ; C continue.]
« Regardez les ReplicaSets et les Pods. Un nouveau template entraîne normalement un autre RS actif. Vous pouvez voir plusieurs versions pendant la transition, mais elle peut être trop rapide pour être capturée. Notez ce que vous voyez, pas ce que nous avons dessiné. Lancez rollout status avec timeout 120 secondes. Cette commande attend l'état du rollout, elle ne crée pas un nouveau déploiement. Relevez l'heure après sa fin. Le temps entre ces deux dates comprend les commandes intermédiaires ; ce n'est pas une mesure de l'indisponibilité. »
[3–5 min : vérifier résultats et expliquer écart.]
« Si un Pod est bloqué ou si le délai expire, gardez les sorties et les échantillons C. Ne relancez pas set image. Nous regarderons les événements et les images, puis déciderons d'un retour ciblé. Si la transition est réussie, attendez le contrôle métier de la slide suivante. »

## S135 — 14:45–14:50
[0–2 min : check.sh state 1.1, lire INFO et STATE.]
« Tapez bash check.sh state 1.1. Cette fois, la garde structurelle attend les trois Commandes 1.1. Nous vérifions aussi le /info de chaque Pod. Ne vous contentez pas d'une requête qui peut tomber sur une seule instance. Catalogue doit toujours être 1.0, son message initial doit être présent. La commande simulée doit être HTTP200, P01 quantité deux, total 5000 centimes, version 1.1, message enrichi et instance parmi les trois Pods actuels. »
[2–4 min : comparer UID et fin trafic.]
« Comparez au snapshot initial : même UID du Deployment Commandes, même UID et génération de Catalogue, même Pod Catalogue, mêmes Services et ClusterIP. Le ReplicaSet actif et les UID des Pods Commandes peuvent changer ; la génération Commandes augmente. Regardez C : attendez TRAFFIC_END et le code retour. Comptez les échantillons valides par version et les erreurs. Une erreur doit rester visible, même si les Pods sont maintenant prêts. »
[4–5 min : interpréter.]
« Si nous avons vu 1.0 avant et 1.1 après, nous avons des observations de transition. Si toutes les lignes sont HTTP200 avec un contrat correct, nous pouvons dire qu'aucune erreur n'a été observée sur ces échantillons. Cela ne prouve pas une disponibilité continue ni une répartition équilibrée. Si notre fenêtre s'est terminée avant le rollout, notez la couverture partielle. »

## S136 — 14:50–14:55
[0–1 min : rappeler chemin de log, si collecte disponible.]
« Les agents Fluentd doivent découvrir les fichiers des nouveaux Pods Commandes. Nous allons prouver qu'au moins un nouveau Pod envoie un événement à notre receiver central. Nous faisons cette preuve après convergence, pas pendant la transition. »
[1–3 min : lancer check.sh logs 1.1.]
« Tapez bash check.sh logs 1.1. Le script refait un contrôle stable, attend brièvement la découverte de fichiers, choisit un Pod réel et lui envoie un GET local avec un marqueur unique. Il reçoit volontairement 404. Puis il recherche la ligne correspondante au receiver et vérifie le chemin CRI contenant l'UID du Pod, l'instance, le composant, la version 1.1 et le statut. Comparez SOURCE et CENTRAL. »
[3–5 min : interpréter et diagnostic.]
« Ce 404 n'est pas une panne de la boutique. Il ne fait pas partie des erreurs de notre trafic métier. Si la ligne manque, nous ne pouvons pas prétendre avoir prouvé la collecte de cette version. Notez l'écart, regardez avec moi le diagnostic. Nous ne relançons pas aveuglément le probe et ne réinstallons pas Fluentd. Après décision du formateur, un retour sûr vers 1.0 reste possible même si la collecte seule est en échec. La preuve de rollback et la preuve de logging sont distinctes. »

## S137 — 14:55–15:00
[0–2 min : B, vérifier REV, history, guard undo.]
« Nous allons maintenant revenir volontairement à l'image 1.0. Ce n'est pas parce que la version 1.1 est nécessairement mauvaise ; c'est un exercice de contrôle. Dans B, affichez REV, le numéro noté au départ. Regardez rollout history pour cette révision. Lancez bash check.sh undo "$REV". Attention, ce script ne fait pas le rollback. Il vérifie que Commandes 1.1 est stabilisée, que la révision cible est unique, appartient au Deployment et contient l'image 1.0, que le template ne diffère pas sur d'autres éléments hors hash contrôleur, et que le RS est inactif. »
[2–4 min : comparer UID UNDO_TARGET au snapshot initial.]
« Comparez l'UID du RS cible à celui noté avant update. Si différent, ou si la révision est absente, ne continuez pas. Nous devons retrouver le bon template et comprendre l'écart. Les contrôles sont successifs : personne d'autre ne doit modifier cette application en même temps. Le retour nominal n'est pas le traitement automatique d'un rollout bloqué. »
[4–5 min : préparer C, signal synchronisé.]
« Si tout est conforme et que je confirme, préparez une seconde fenêtre de trafic dans C, distincte de la première. Démarrez seulement à la fin de la slide, juste avant le retour, puis attendez les premières réponses 1.1. Passez immédiatement à B. Si C a terminé, pas de mutation nominale avant d'avoir réglé la coordination. »

## S138 — 15:00–15:05
[0–1 min : date UTC et undo.]
« Tapez date -u puis kubectl rollout undo deploy/commandes -n cloudshop --to-revision="$REV". Cette option demande explicitement la révision que nous avons identifiée. Kubernetes remet son template en état souhaité, sans supprimer le Deployment ni le Service. »
[1–3 min : get rs/pods, status, date, history.]
« Observez les ReplicaSets et attendez la convergence. Le ReplicaSet de la première version peut être réutilisé. Mais les Pods qui ont disparu ne sont pas ressuscités : les nouveaux ont leurs propres UID. Le numéro de révision peut augmenter parce que le retour est une nouvelle modification du template. Ne comparez pas le numéro de révision avec le numéro 1.0. »
[3–5 min : lire C.]
« Laissez la fenêtre de trafic se terminer. Nous gardons toutes les erreurs et les réponses correctes, avant et après le retour. Si rollout status échoue, n'exécutez pas un autre undo au hasard. Conservez les sorties et arrêtons la progression pour diagnostiquer. »

## S139 — 15:05–15:10
[0–2 min : state 1.0, garde config, comparer.]
« Lancez bash check.sh state 1.0 et notre garde configuration. Nous voulons retrouver un Catalogue 1.0, trois Commandes 1.0, les deux Services ClusterIP, la configuration initiale et une commande simulée de cinquante euros avec le message original. Comparez les identités de Catalogue et des Services ; les UID des Pods Commandes doivent refléter les remplacements constatés. »
[2–4 min : logs si disponible et bilan trafic.]
« Si la collecte est conforme, lancez bash check.sh logs 1.0 pour retrouver un événement de la version revenue. Vérifiez SOURCE, CENTRAL et le code retour. Notez les deux fenêtres de trafic, leur couverture et toutes les erreurs. Distinguez quatre résultats : état du rollout, contrat métier, échantillonnage et collecte. Une réussite ne remplace pas une autre. »
[4–5 min : transition.]
« Nous avons appris à remplacer des Pods progressivement et à choisir un template de retour. Gardez les images, les ReplicaSets historiques, le Deployment, les Services et Fluentd. Ne réappliquez pas le YAML initial, ne supprimez rien. Dans la suite, nous étudierons une autre stratégie : maintenir deux versions distinctes et contrôler le trafic avec blue/green ou canary. Pour y aller, il faut d'abord confirmer notre état de départ réel. »
[Temps réel et écarts à consigner. Si le temps manque, garder le contrôle et traiter la reprise ; ne pas masquer une preuve manquante.]

[C04c — S133/S137] Contrôler dossier LOGDIR privé créé avec succès, destination et identité B avant de lancer C, pas de préparation lente après les premiers samples. « Si le client s'arrête avant la fin du rollout, nous avons seulement une mesure partielle. Même sans erreur sur tous les échantillons, cela ne garantit pas une disponibilité continue. » Si pas de collecte structurellement conforme, poursuivre autre thème uniquement après accord et signaler gate J3 bloquée.
