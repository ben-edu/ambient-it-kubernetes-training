# Script oral FR — J3-PM-01 (S207–S215)
[DRAFT] 45 min, 15 T/30 P. Crochets = gestes/pauses, non prononcés. Émargement 13:30 intégré au début. Les schémas sont conceptuels ; lire les sorties réelles.
## S207 — 13:30–13:35
[0–1 min : contrôler émargement envoyé à 13h, reprise 13h30.]
« Cet après-midi, nous allons rendre notre système plus observable. Ce matin nous avons distingué les logs, les métriques et les traces. Commençons par les logs. Hier, nous avons déjà installé Fluentd pour suivre les mises à jour de CloudShop. Nous allons garder ce même déploiement, et vérifier plus précisément le chemin d'un événement. »
[1–3 min : montrer les trois nodes.]
« Imaginez une application qui tourne sur plusieurs nœuds. Chaque conteneur écrit ses logs. Si nous cherchons un incident en ouvrant chaque Pod à la main, cela devient difficile quand les instances se multiplient ou changent. Nous voulons un point de collecte commun. Ici, le DaemonSet fluentd-collector place un collecteur sur chacun de nos trois nœuds logiques. Ce sont trois nœuds dans la même VM, pas trois machines indépendantes. Le Deployment fluentd-receiver gère un récepteur unique. Le Service ClusterIP sur le port TCP 24224 donne aux collecteurs une adresse stable pour envoyer leurs événements. »
[3–5 min : question et transition.]
« Pourquoi choisir un DaemonSet pour lire les fichiers locaux des nœuds plutôt qu'un Deployment de trois replicas quelconques ? » [Attendre : un collecteur sur chaque nœud éligible.] « Est-ce que le récepteur unique garantit la haute disponibilité ? » [Non.] « Sur le dessin, les documents représentent des sources possibles ; nous vérifierons les vrais placements de nos Pods. Maintenant suivons un événement de bout en bout. »
## S208 — 13:35–13:40
[0–2 min : suivre les flèches.]
« Dans CloudShop, Catalogue et Commandes écrivent une ligne JSON après une réponse HTTP. L'application écrit sur stdout. Kubernetes et son runtime rendent ces logs accessibles dans des fichiers au niveau du nœud, au format CRI. Notre collecteur monte le répertoire /var/log/pods en lecture seule. Il utilise le plugin tail pour suivre les fichiers qui correspondent aux deux motifs de CloudShop. Nous ne lisons pas les logs PostgreSQL ni les logs du namespace GitOps avec cette configuration. »
« Le collecteur conserve dans source_path le chemin du fichier, qui contient notamment le nom du Pod et son UID. L'UID est utile parce qu'un objet recréé peut avoir un nom similaire. Le parseur none laisse la ligne CRI comme message. Le fichier pos_file garde les positions de lecture ; ici il est dans un emptyDir, donc il ne survit pas à la suppression du Pod collecteur. Le plugin out_forward transmet vers le Service du récepteur. Le récepteur utilise in_forward puis écrit le message sur stdout. »
[2–4 min : montrer le stockage et le flux.]
« Nous avons deux chemins de lecture : kubectl logs du Pod source, et kubectl logs du récepteur. Nous voulons retrouver la même ligne avec le même horodatage d'origine et le même contenu. Ce n'est pas une trace distribuée : nous retrouvons un événement et sa copie. »
[4–5 min : prédiction.]
« Si le récepteur est Ready, avons-nous la preuve qu'il reçoit le log d'un Pod précis ? » [Non, besoin d'un événement retrouvé.] « Pourquoi ne pas lire tous les logs de tous les namespaces ? » [Coût, données sensibles, pertinence.] « Regardons les limites de ce transport. »
## S209 — 13:40–13:45
[0–2 min : pointer les chunks du buffer.]
« Le collecteur n'envoie pas forcément chaque ligne immédiatement et seule. Le buffer regroupe des événements en chunks. Dans notre configuration, le buffer est en mémoire, avec une limite de huit MiB, des chunks limités à 256 KiB et un flush configuré à une seconde. Cette valeur est un intervalle de configuration, pas une garantie de livraison en une seconde. Le délai de retry est limité à 60 secondes. Si le buffer est plein, drop_oldest_chunk autorise l'abandon des chunks les plus anciens pour accepter de nouveaux événements. »
[2–4 min : pointer la perte possible et stdout.]
« Le buffer mémoire n'est pas un stockage durable. Si le processus s'arrête, des données peuvent être perdues. Le receiver écrit sur stdout ; les logs peuvent tourner et disparaître. Notre TP ne met pas en place de base de logs avec recherche et rétention garanties. Nous n'avons pas non plus configuré TLS et authentification du protocole forward. Le lab doit rester isolé et ne contenir que des données fictives. Un namespace n'est pas à lui seul une frontière réseau. »
[4–5 min : question.]
« Si deux messages arrivent correctement aujourd'hui, pouvons-nous dire qu'aucun message ne sera jamais perdu ? » [Non.] « Nous allons tester des événements limités, et écrire la conclusion en fonction des preuves. Nous ne provoquerons pas une saturation ni une panne de collecte. »
## S210 — 13:45–13:50
[0–1 min : terminal B, vérifier quatre sessions.]
« Gardez vos sessions GitOps, volumes, StatefulSet et PostgreSQL. Nous ne recréons pas le cluster après la pause. La fiche indique comment créer un dossier privé LSESSION avec mktemp et exporter les cinq variables de session dans le terminal. Cela permet d'utiliser des commandes courtes pendant le TP. Ne recréez aucune des quatre anciennes sessions. »
[1–3 min : plan.]
« Lancez bash collect.sh plan. Le script réutilise le contrôle final de PostgreSQL, qui relit les objets J2, les données et le streaming de la base, et les volumes précédents. Il vérifie ensuite le Fluentd existant, ses UID, ses collecteurs, le receiver et les fichiers CRI de CloudShop. Il conserve un relevé de cette expérience sans remplacer les références précédentes. »
[3–5 min : lire PLAN.]
« Le plan choisit Catalogue et, si possible, un autre Pod sur un nœud différent. Lisez les noms réels, leurs nœuds et les deux marqueurs. Si un seul nœud source est disponible, nous ne forcerons pas un déplacement pour fabriquer le résultat. Nous noterons la limite. Si le contrôle échoue, stop et diagnostic. Si le plan est conforme, nous pouvons examiner la configuration. »
## S211 — 13:50–13:55
[0–2 min : afficher manifeste et get.]
« Exécutez cat ../../day-02/logging/fluentd.yaml. Cat affiche le contenu, ne crée rien. Retrouvez la ConfigMap et ses deux configurations, le DaemonSet, le Service et le Deployment. Maintenant affichez kubectl get ds,deploy,svc,cm -n cloudshop-logging, puis les Pods avec -o wide. Les raccourcis ds, deploy, svc et cm représentent DaemonSet, Deployment, Service et ConfigMap. »
[2–4 min : faire identifier motifs et buffer.]
« Dans collector.conf, cherchez path : les deux motifs de fichiers concernent seulement Catalogue et Commandes. Puis source_path, pos_file, refresh_interval, forward et buffer. Dans receiver.conf, cherchez forward en entrée et stdout en sortie. Le montage hostPath est en lecture seule ; le collecteur tourne en root avec des capacités supprimées, ce qui ne suffit pas à en faire une configuration de production. Vérifiez le port 24224 et les trois collecteurs. »
[4–5 min : question.]
« Si nous exécutons à nouveau create -f sur ces objets, que se passe-t-il ? » [Collision.] « Nous les avons déployés hier ; il n'est pas nécessaire de les recréer pour tester la collecte. Ne lancez ni create ni apply. Passons au test. »
## S212 — 13:55–14:00
[0–2 min : prédire.]
« Nous allons générer une requête HTTP GET vers un chemin qui n'existe pas dans notre application. Ce chemin commence par /j3-logging- et contient une valeur aléatoire différente par cible. Le code doit répondre 404. Cette erreur est volontaire : elle ne signifie pas que le site est en panne. Nous choisissons un chemin unique pour retrouver l'événement sans confondre avec les health checks ordinaires. »
[2–4 min : emit.]
« Lancez bash collect.sh emit. Le script recontrôle les identités et vous demande une confirmation. Avec mon accord, tapez EMETTRE LOGS. Il enregistre la tentative avant d'exécuter un seul GET dans chaque Pod ciblé, sur son adresse locale 127.0.0.1:8080, sans proxy. Il n'ouvre aucun port externe et n'envoie aucune commande d'achat. Le but est de créer un événement dans le log de l'instance choisie, pas de tester le routage d'un Service. »
[4–5 min : relever.]
« Lisez HTTP_SOURCE : nœud, Pod, composant, marqueur et réponse HTTP. Nous attendons 404 pour chaque cible. Si une commande échoue après une première émission, ne recommencez pas : nous gardons les preuves et l'état réel. Si les réponses sont conformes, nous cherchons maintenant les logs. »
## S213 — 14:00–14:05
[0–2 min : collect.]
« Exécutez bash collect.sh collect. Cette commande n'envoie plus de GET. Elle lit les logs des sources avec leur horodatage et les logs du récepteur, dans une fenêtre de dix minutes et un nombre limité de lignes. Le script peut attendre environ 60 secondes en répétant uniquement les lectures ; les appels API ont aussi leurs propres limites. »
[2–4 min : comparer.]
« Pour chaque cible, il cherche la ligne source avec le marqueur exact, GET, 404, composant, version et instance. Il compare ensuite le JSON complet avec celui du message CRI reçu et vérifie l'horodatage d'origine, le chemin du fichier avec UID du Pod, stdout et le flag F de ligne complète. Dans LOG_EVIDENCE, regardez le champ source, puis les chemins central_paths. Les durées HTTP doivent correspondre à la même ligne ; ce ne sont pas des mesures du temps de transfert Fluentd. »
[4–5 min : lire résultat.]
« Si des copies sont retrouvées, elles prouvent la réception des événements précis que nous avons recherchés. Si une ligne manque, le script ne réécrit pas le log et ne recommence pas le GET. Nous allons qualifier la preuve. »
## S214 — 14:05–14:10
[0–2 min : montrer les trois résultats.]
« DISTRIBUTED_LOGS_MATCH signifie que nous avons retrouvé des événements correspondants provenant de deux nœuds distincts. LOCAL_LOG_ONLY_PARTIAL signifie qu'un seul nœud est couvert par la preuve. Cela peut être parce que nous n'avions qu'une source sur un seul nœud, ou parce qu'un autre événement manque. NO_MATCH_IN_WINDOW signifie qu'aucun événement correspondant n'a été retrouvé dans la fenêtre lue. Ce n'est pas la preuve que les logs ont été perdus définitivement. »
[2–4 min : faire remplir fiche.]
« Notez le nombre de sources réellement ciblées, les nœuds distincts réellement couverts et les copies observées. Si un événement apparaît plusieurs fois, notez-le. Cela ne permet pas de garantir une livraison exactement une fois. Si l'API ou l'état des objets est différent, le script s'arrête ; ne confondez pas cette erreur de contrôle avec une preuve de transport. Nous n'avons testé ni les logs de PostgreSQL, ni tous les nœuds nécessairement, ni une rétention durable. »
[4–5 min : question.]
« Deux événements reçus sur deux nœuds démontrent-ils que la collecte est sans perte ? » [Non.] « Peut-on conclure qu'une absence dans les dernières lignes est une panne certaine ? » [Non.] « Conservons la conclusion réelle et notre environnement. »
## S215 — 14:10–14:15
[0–2 min : final.]
« Lancez bash collect.sh final. Le script relit les contrôles de J2 et de PostgreSQL, les anciens fichiers, les cinq volumes et les identités de Fluentd et de ses sources. Il relit aussi le verdict enregistré. J3_PM01_RETAINED indique que l'état a été conservé selon les contrôles, avec le verdict du transport. Ce n'est pas une nouvelle réception de log, et un résultat partiel reste partiel. »
[2–4 min : relever ressources et bilan.]
« Gardez les cinq dossiers de session, notamment plan.json, attempt.json et result.json. Relevez l'heure et la durée réellement nécessaires. Si les métriques de ressources sont disponibles, notez CPU et RAM du collecteur et du receiver ; sinon notez indisponible. Gardez les cinq PVC/PV, les deux instances PostgreSQL, CloudShop, Argo et Fluentd, sans supprimer ni redémarrer d'objet. »
[4–5 min : transition.]
« Nous savons maintenant suivre un événement précis. Mais pour savoir si le système a de plus en plus d'erreurs ou consomme davantage de ressources dans le temps, une collection de logs ne suffit pas à elle seule. À 14h15 nous allons installer Prometheus, choisir des cibles réelles et interroger les métriques disponibles. Nous n'allons pas inventer des métriques métier qui n'existent pas dans notre application. »

[C04d — S208/S210/S214] « Le dossier hôte est monté en lecture seule, mais cela n'empêche pas la lecture d'autres fichiers accessibles au processus. Les chemins limitent la collecte configurée, pas les permissions. » STOP si LSESSION non créée ou gate J2/DB/stockage KO. « Aucun match dans la fenêtre n'est pas une preuve de perte. Nous conservons le verdict exact et distinguons structure conforme de transport prouvé. » Ne pas réinstaller ni changer scope Fluentd.
