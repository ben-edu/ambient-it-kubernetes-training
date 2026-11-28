# Script oral FR — J2-PM-01 (S120–S127)
[DRAFT] 40 minutes prévues ; 20 théorie, 20 pratique. Émargement inclus au début, temps à mesurer. Illustrations conceptuelles. VM dédiée isolée et données fictives uniquement, accord du formateur avant installation.

## S120 — 13:30–13:35
[0–1 min : contrôler émargement Digiforma envoyé à 13h, vérifier retour à 13h30 des participants, demander de ne pas lancer de commandes.]
« Bonjour, nous reprenons notre boutique CloudShop. Ce matin, nous avons appris à lire les logs d'un Pod avec kubectl logs, à maintenir des réplicas et à créer un DaemonSet. Nous avons maintenant un nouveau problème : comment observer notre application dans son ensemble, quand plusieurs instances sont réparties dans le cluster ? »
[1–3 min : pointer Catalogue et les Commandes illustrés, puis les feuilles.]
« Nous attendons un Catalogue et trois Commandes. Sur ce dessin, je montre trois des quatre Pods pour rendre le principe lisible. Le placement est un exemple, pas le placement garanti par Kubernetes. Lorsqu'une instance reçoit une requête, le code Python de CloudShop écrit un événement JSON sur sa sortie standard. Le runtime de conteneur conserve cette sortie dans des fichiers de logs sur le nœud. Kubernetes permet de lire ces logs avec kubectl logs. Mais si nous avons plusieurs Pods sur plusieurs nœuds, leurs fichiers sont dispersés. Et si un Pod est remplacé, les anciens logs peuvent devenir difficiles à retrouver ou être supprimés. »
[3–4 min : question, attendre une réponse.]
« Si une commande échoue, comment savez-vous quel Pod l'a reçue ? Est-ce pratique d'ouvrir les logs de chaque Pod un par un ? » [Attendre : il faut identifier l'instance ; peu pratique à grande échelle.]
[4–5 min : transition.]
« Nous voulons un point de lecture commun. Pour obtenir cela, nous devons d'abord collecter les événements là où ils sont produits. Vous connaissez déjà un contrôleur adapté à ce besoin. »

## S121 — 13:35–13:40
[0–2 min : suivre chaque fichier vers le collecteur local.]
« Quel contrôleur vise un Pod sur chaque nœud éligible ? » [DaemonSet.] « Exactement. Nous déployons un agent Fluentd sur chaque nœud de notre cluster k3d. Un agent lit les fichiers locaux, il n'a pas besoin de contacter chaque application pour lui demander ses logs. Quand un autre Pod apparaît, Fluentd peut découvrir les fichiers correspondants au chemin configuré. Le plugin tail lit les nouvelles lignes ; le pos_file enregistre la position de lecture. Dans notre configuration, les fichiers de position sont dans un emptyDir du Pod collecteur. Ils ne constituent pas un stockage durable après remplacement du Pod. »
[2–4 min : expliquer hostPath et montrer la limite du dessin.]
« Pour lire les fichiers du nœud, l'agent monte /var/log/pods avec hostPath en lecture seule. Ici, les nœuds sont des conteneurs k3d sur une VM, et nous parlons du chemin à l'intérieur de ces nœuds. Nous utilisons le même modèle que notre essai historique, avec un agent root mais non privilégié, sans élévation de privilèges, sans capacités Linux ajoutées et sans token de ServiceAccount monté automatiquement. Attention : root et hostPath restent sensibles. Le filtre de chemins limite ce que Fluentd collecte mais ne constitue pas un contrôle d'accès. Même en lecture seule, il peut accéder à des fichiers du nœud. Ce TP est autorisé seulement sur notre VM de formation isolée et avec des logs fictifs. »
[4–5 min : reformuler et question.]
« Est-ce que le DaemonSet veut dire trois Pods sur trois machines physiques ? » [Non, trois nœuds logiques dans une VM.] « Et un agent sur un nœud peut-il lire les fichiers d'un autre nœud par ce montage local ? » [Non.] « Il faut donc envoyer les événements à une destination commune. »

## S122 — 13:40–13:45
[0–2 min : pointer les trois flèches et Service.]
« Notre architecture possède deux rôles Fluentd. Le collecteur lit les fichiers et transmet les événements. Le receiver les reçoit. Les agents utilisent le plugin forward pour envoyer les événements sur le port TCP 24224. Ils connaissent le nom DNS du Service fluentd-receiver dans le namespace cloudshop-logging, pas le nom d'un Pod particulier. Le Service ClusterIP donne un accès interne au receiver, qui est un Deployment à un seul réplica. Nous réutilisons donc les objets étudiés ce matin. »
[2–4 min : pointer receiver et rappeler ConfigMap.]
« Les deux configurations sont dans une ConfigMap montée dans les Pods. Dans le collector, tail lit uniquement les fichiers Catalogue et Commandes du namespace cloudshop grâce aux deux motifs de chemins. Le buffer mémoire garde temporairement des événements avant l'envoi. Sa limite est de huit mébioctets par collecteur, et en cas de saturation, la configuration peut supprimer les anciens chunks. Le receiver reçoit les événements et les écrit sur sa propre sortie standard. Nous pouvons alors lire un flux central avec kubectl logs. Attention : ceci n'est pas Elasticsearch, Loki ou un entrepôt de logs. Il n'y a pas de stockage durable ni moteur de recherche. Une rotation, un redémarrage, une saturation ou une panne peuvent entraîner des pertes. »
[4–5 min : question sécurité.]
« Est-ce que ClusterIP rend le trafic chiffré ou authentifié ? » [Non.] « Nous n'exposons aucun port sur Internet ; le forward de ce TP n'a ni TLS ni authentification. Le namespace n'isole pas automatiquement le réseau. En production, il faut une autre conception de sécurité, de rétention et de capacité. Voyons maintenant comment prouver que notre collecte fonctionne. »

## S123 — 13:45–13:50
[0–2 min : montrer le document et les quatre champs, annoncer exemple.]
« Cette ligne sur la slide est un schéma, pas une sortie de terminal. Fluentd conserve le chemin source avec path_key source_path. Le champ message contient la ligne CRI brute, avec l'horodatage, le flux stdout ou stderr, le marqueur de ligne et le contenu. Notre application écrit son propre JSON à l'intérieur de cette ligne. On peut retrouver component, instance, version, method, path, status et duration_ms. L'instance correspond au nom du Pod dans notre configuration. La version est celle de l'application, pas la version Fluentd. »
[2–4 min : expliquer la prédiction.]
« Pour tester sans commande commerciale et sans modifier l'application, nous allons envoyer une requête GET vers un chemin inexistant, avec un marqueur unique dans le chemin. Elle doit renvoyer 404 volontairement. Ne confondons pas ce 404 attendu avec un incident. Si nous retrouvons ce même chemin, le statut 404, la même instance, le bon composant, la version 1.0 et le chemin CRI d'origine dans les logs centraux, nous avons une preuve de transport de cet événement. Nous voulons deux événements depuis deux nœuds différents. Si tous les Pods sont sur un seul nœud, nous ne pouvons pas démontrer une collecte distribuée ; nous noterons seulement une collecte locale. Nous ne changeons pas le placement pour fabriquer un résultat. »
[4–5 min : demander prédiction.]
« Un receiver Ready suffit-il à prouver la réception ? » [Non.] « Deux lignes identiques provenant du même nœud prouvent-elles une collecte distribuée ? » [Non.] « Passons à la manipulation ; elle commencera par la vérification de l'état réel après la pause. »

## S124 — 13:50–13:55
[0–1 min : terminal B, dossier logging, vérifier accord isolation.]
« Nous sommes dans notre VM de formation, pas dans un cluster professionnel. Je confirme d'abord que l'environnement est isolé et que les données sont fictives. Si ce point n'est pas établi, ne créez pas de collecteur. Ouvrez le dossier logging et vérifiez le kubeconfig dédié. Le tunnel Catalogue doit rester fermé. »
[1–3 min : participants lancent guard-start.sh.]
« Tapez bash guard-start.sh. Ce garde reprend la vérification du cluster et de CloudShop du matin. Il vérifie aussi qu'aucun contrôleur temporaire du TP précédent ne reste, que le namespace cloudshop-logging n'existe pas, que le port du tunnel est libre et que l'image Fluentd est déjà importée sur les trois nœuds. Il vérifie ensuite les chemins CRI correspondant aux vrais Pods et à leurs UID. Nous ne téléchargeons pas d'image pendant ce TP. Le cache est préparé hors classe. »
[3–5 min : observer, comparer, stopper si erreur.]
« Relevez les chemins et les nœuds, ainsi que l'état des Deployments et Services. Le script ne prouve pas l'isolation réseau, ni toutes les permissions d'accès au fichier dans le futur collecteur. Si une vérification échoue, conservez la sortie, n'installez rien. Ne changez ni le pare-feu, ni les permissions des fichiers, ni la configuration d'admission. Si tout est conforme et que je confirme l'autorisation, nous pouvons créer les objets. »

## S125 — 13:55–14:00
[0–2 min : lire fluentd.yaml, pointer les quatre objets.]
« Ouvrez fluentd.yaml. Regardez la ConfigMap : receiver.conf et collector.conf. Le chemin de collecte est limité à nos Pods Catalogue et Commandes du namespace cloudshop. Le Deployment receiver utilise une sonde TCP sur 24224 ; le DaemonSet monte les fichiers du nœud en lecture seule. Les deux utilisent la même image Fluentd avec imagePullPolicy Never. Si une image n'est pas disponible, Kubernetes ne la téléchargera pas automatiquement. Les ressources sont bornées dans le manifeste, mais cela ne donne pas une mesure de capacité. »
[2–4 min : créer puis relever identités.]
« Tapez kubectl create ns cloudshop-logging. Ce namespace sépare les noms des objets, pas automatiquement leur accès réseau. Notez son UID. Puis kubectl create -f fluentd.yaml. Cette commande crée la ConfigMap, le Service, le Deployment et le DaemonSet. Si un objet existe déjà, elle peut échouer ; une création partielle est possible. Dans ce cas, ne répétez pas la commande. Notez les UID des objets créés avec la fiche. »
[4–5 min : lancer les attentes, poursuivre au besoin S126.]
« Attendez le rollout du receiver et du collector avec les délais indiqués. Nous voulons un receiver prêt et trois collectors prêts sur les trois nœuds logiques. Si un Pod est Pending ou si une admission refuse hostPath, gardez le message. Ne donnez pas de privilège supplémentaire pour forcer le résultat. »

## S126 — 14:00–14:05
[0–1 min : si rollout réussi, lire get pods et annoncer le test.]
« Vérifiez les Pods et le Service. Les trois agents doivent apparaître sur les trois nœuds attendus, et le receiver doit être disponible. Maintenant lancez bash verify.sh. Ce script revérifie l'état CloudShop et la convergence des objets de logging. Il attend brièvement la découverte des fichiers, puis choisit Catalogue et, si possible, un Pod Commandes sur un autre nœud. »
[1–3 min : observer marqueurs et sortie centrale.]
« Il envoie une requête GET locale dans chaque Pod choisi, avec un chemin unique. Nous attendons 404. Le script cherche ensuite les mêmes événements dans les logs du receiver, en vérifiant le chemin source et les champs JSON. Regardez SOURCE et CENTRAL : les valeurs doivent correspondre. Il ne faut pas générer d'autres requêtes pour remplir la fiche. Le script attend les lignes pendant un délai borné. »
[3–5 min : interpréter résultat et test métier.]
« DISTRIBUTED_LOGS_PASS signifie que les deux sources sont sur des nœuds distincts et que le script a retrouvé leurs événements. LOCAL_LOG_ONLY_PARTIAL signifie qu'une source locale seulement a été testée. Dans les deux cas, vérifiez aussi la fin de la commande et le test métier CloudShop : ce marqueur ne prouve pas l'état de toute l'application. Si une ligne manque ou si l'application n'est plus conforme, gardez les sorties et appelez-moi. Pas de relance automatique. »

## S127 — 14:05–14:10
[0–2 min : get pods,svc ; comparer snapshots et observations.]
« Affichez maintenant les Pods et Services dans cloudshop-logging, puis les Deployments, Pods et Services CloudShop. Notez le placement réel, l'état du receiver et des collecteurs, le résultat de notre commande simulée et les éventuels écarts. Comparez au snapshot de départ. Le test métier vérifie seulement un chemin et un instant. Si les métriques sont disponibles, relevons les ressources, sans en déduire une capacité maximale. »
[2–4 min : faire expliquer le flux et les limites.]
« Décrivez le trajet d'un événement : application, fichier CRI, collector local, Service, receiver, stdout central. Quelle preuve avons-nous recueillie ? Quelles limites subsistent ? » [Attendre : un ou deux marqueurs réellement observés, pas de rétention durable ni preuve de zéro perte, pas de TLS/auth.] « L'essai précédent avait réussi dans un autre namespace ; ce qui compte ici, ce sont vos sorties réelles. »
[4–5 min : transition.]
« Nous allons conserver cette installation pour le reste du cours. Ne supprimez pas le namespace ni les Pods. Gardez aussi CloudShop avec un Catalogue et trois Commandes version 1.0. Cet après-midi, nous mettrons Commandes à jour et nous reviendrons à une version précédente. Les journaux pourront nous aider à comprendre les changements. Demain, nous approfondirons Fluentd et la collecte dans le cadre de l'observabilité, en adaptant les sources si nécessaire, sans réinstaller inutilement le même outil. En cas d'écart non résolu, nous arrêtons avant la prochaine mutation. »

[C04c — S121/S124] « Le montage est en lecture seule, mais le processus peut lire le dossier monté. Les chemins configurés limitent ce que Fluentd collecte normalement, pas ses permissions de lecture. C'est pour cette raison que nous n'utilisons que notre VM isolée et des données fictives. » Si gate absente, pas d'installation ; plan B documentaire et état J3 non prêt. Deux sources sur deux nodes logiques = preuve de transport distribuée, pas de durabilité ni d'isolation par namespace.
