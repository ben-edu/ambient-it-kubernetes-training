# Script oral FR — J2-AM-03 (S86–S95)
[DRAFT] 50 minutes prévues ; 15 théorie, 35 pratique et correction. Les crochets décrivent gestes/actions. Les exemples affichés ne sont pas des captures. Terminal B VM dédiée ; tunnel A Catalogue à fermer s'il existe avant rollout. Ne pas exécuter sur un environnement réel pendant conception.

## S86 — 09:45–09:50
[0–2 min : revenir à la boutique, montrer l'image et le message.]
« Hier, nous avons construit des images pour nos deux composants. Nous avons aussi changé le message de Catalogue en fournissant une variable d'environnement au conteneur Docker. Aujourd'hui, nous voulons faire la même chose dans Kubernetes. Imaginez que nous devions adapter notre message de bienvenue pour une formation, puis pour une autre équipe. Devons-nous modifier le code source, reconstruire l'image, puis la distribuer à chaque fois ? »
[Attendre les propositions ; pointer l'image 1.0.]
« Dans CloudShop, Catalogue lit la variable SHOP_MESSAGE au démarrage. Si elle n'existe pas, il utilise Bienvenue dans CloudShop. L'API /info renvoie cette valeur et l'interface l'affiche. Cette configuration fait partie du comportement, mais ne doit pas obligatoirement faire partie de l'image. »
[2–4 min : suivre les deux flèches.]
« Kubernetes nous propose un objet ConfigMap. Il contient des données de configuration non sensibles sous forme de clés et de valeurs. Il a un nom et appartient à un namespace. Nous allons créer une ConfigMap dans cloudshop avec une seule clé, SHOP_MESSAGE. Le template du Deployment Catalogue pourra référencer cette clé. Lors de la création d'un conteneur, Kubernetes fournit la valeur demandée. Nous ne changeons ni le code, ni le Dockerfile, ni l'image. Nous changeons la configuration du déploiement. »
[4–5 min : question.]
« Est-ce que créer une ConfigMap suffit à changer la boutique si aucun Pod ne la référence ? » [Non.] « Il faut donc distinguer le stockage de la configuration de son injection dans le conteneur. »

## S87 — 09:50–09:55
[0–2 min : montrer le chemin supérieur.]
« Premier mode : la variable d'environnement. Dans le YAML du conteneur, env définit les variables. Avec valueFrom et configMapKeyRef, nous demandons la valeur d'une clé d'une ConfigMap. Il faut donner le nom de l'objet et la clé. Cette valeur est fournie au démarrage du conteneur. Si nous modifions ensuite la ConfigMap, le processus déjà démarré ne reçoit pas automatiquement une nouvelle variable. Pour notre application, il faudra remplacer le Pod afin que le nouveau conteneur lise la nouvelle valeur. »
[2–4 min : montrer chemin inférieur.]
« Deuxième mode : un volume monté sous forme de fichiers. On peut projeter les clés d'une ConfigMap comme des fichiers dans le conteneur. Kubernetes peut actualiser le contenu monté, avec un délai de propagation. Cela ne veut pas dire que l'application relit le fichier : elle doit savoir le faire. Un montage avec subPath ne reçoit pas ces mises à jour. Il existe aussi envFrom pour injecter plusieurs clés ; nous utiliserons un seul env explicite pour voir exactement ce qui change. »
[4–5 min : faire prédire.]
« Si la valeur est A dans le conteneur et que je change seulement la ConfigMap en B, quel message vais-je lire juste après, si c'est toujours le même conteneur ? » [A.] « C'est précisément ce que nous allons vérifier. Le volume ConfigMap reste un exemple expliqué aujourd'hui ; le TP sur notre application utilise env. »

## S88 — 09:55–10:00
[0–2 min : montrer verrou et clé factice.]
« Nous avons parfois des données qui ne doivent pas être visibles de tous : par exemple un mot de passe de base de données ou un jeton. Pour ces données, Kubernetes possède un objet Secret. Il peut aussi être injecté comme variable ou comme fichier. Attention : le nom Secret ne signifie pas que tout est automatiquement protégé. Les valeurs de data sont représentées en base64, ce qui est un encodage réversible, pas un chiffrement. stringData permet de fournir du texte qui sera encodé par l'API ; ce n'est pas une solution de protection. »
[2–4 min : pointer contrôles.]
« Il faut limiter qui peut lire les Secrets, et qui peut créer ou modifier des Pods capables d'utiliser ces données. On peut configurer le chiffrement au repos dans le stockage de Kubernetes. Nous n'avons pas vérifié ce réglage sur notre lab et nous n'allons pas le modifier. Il faut éviter de mettre les valeurs dans Git, dans des logs ou dans une commande réelle qui pourrait rester dans l'historique du terminal. »
[4–5 min : expliquer le test distinct.]
« Notre CloudShop actuel ne demande aucun mot de passe. Nous n'allons pas inventer une authentification qui n'existe pas. Nous créerons une valeur publique volontairement factice, puis un petit Pod de test qui vérifie qu'elle arrive par une variable et un fichier. Il ne publie aucun Service et ne possède pas les labels de CloudShop. Ce n'est pas une isolation réseau. Le programme affichera seulement un marqueur de succès, pas la valeur. » [Question : base64 peut-il être décodé ? Oui.]

## S89 — 10:00–10:04
[0–1 min : terminal B, dossier de configuration ; fermer A par Ctrl+C uniquement si le tunnel Catalogue est actif.]
« Avant de toucher à la configuration, nous devons connaître notre point de départ. Si vous avez encore le terminal du tunnel de Catalogue ouvert, arrêtez seulement le port-forward avec Ctrl+C dans ce terminal. Cela ne supprime pas le Pod. Nous allons remplacer Catalogue plusieurs fois ; un port-forward attaché à un ancien Pod peut se fermer. Nous utiliserons le test interne, qui ne dépend pas du navigateur. »
[1–3 min : exécuter guard-start.sh puis show-message.sh.]
« Dans le dossier configuration, lancez bash guard-start.sh. Il vérifie la VM dédiée, le cluster, les réplicas, les Services et leurs endpoints, la configuration initiale de Catalogue et l'absence de collision avec les trois noms de notre exercice. Si une vérification échoue, arrêtez-vous. Il ne crée ni ne supprime rien. Lancez ensuite bash show-message.sh. Ce script trouve le seul Pod Catalogue actif et prêt, exécute une requête GET /info dans son conteneur et affiche le nom, l'UID, le nœud, l'imageID et les informations publiques de l'application. »
[3–4 min : relevé.]
« Notez le message réellement lu. Nous attendons Bienvenue dans CloudShop et la version 1.0. Notez également les trois noms de Commandes et les Services. Si ce point de départ diffère, ne lancez pas la suite avant mon contrôle. »

## S90 — 10:04–10:10
[0–2 min : lire config-a.yaml et appliquer.]
« Ouvrez config-a.yaml avec cat. Regardez apiVersion, kind, metadata et data. Nous créons un objet ConfigMap, nommé cloudshop-config, dans le namespace cloudshop. Il contient SHOP_MESSAGE avec la valeur CloudShop - Jour 2 A. Tapez kubectl create --save-config -f config-a.yaml. Create refuse un objet du même nom. --save-config mémorise la définition initiale pour la future commande apply ; -f indique le fichier. Notez le vrai UID de la ConfigMap. Regardez l'objet avec get configmap. Pour l'instant, aucun conteneur ne consomme cette clé. »
[2–4 min : lire catalogue-config.patch.yaml et exécuter patch.]
« Maintenant lisez catalogue-config.patch.yaml. Nous ne redécrivons pas tous les objets. Ce fichier est un patch stratégique, ciblé sur le template du Deployment Catalogue. Le conteneur se nomme catalogue. Nous ajoutons SHOP_MESSAGE avec valueFrom, configMapKeyRef, le nom de notre ConfigMap et la clé. La variable ORDERS_URL existante doit rester en place. Tapez la commande patch exacte de votre fiche. Elle ne modifie que le Deployment catalogue. Comme le template des Pods change, le Deployment lance un rollout. »
[4–6 min : attendre rollout status et lire résultat.]
« Attendez le résultat de rollout status avec le délai prévu. Regardez describe deploy catalogue pour vérifier la référence et ORDERS_URL. Lancez ensuite bash show-message.sh. Relevez le nouveau nom, l'UID, l'imageID, la version et le message. Nous attendons A et la version 1.0. Comparez l'image avec la valeur initiale. Nous n'avons exécuté aucun build. Si l'imageID diffère ou si la référence n'est pas correcte, notons l'écart sans conclure que les images sont identiques. » [STOP si rollout ou message non conforme.]

## S91 — 10:10–10:15
[0–1 min : faire prédire avant d'afficher B.]
« Nous avons maintenant A dans Catalogue. Si nous appliquons un nouveau fichier ConfigMap avec B, sans modifier le Deployment, pensez-vous que le message va changer tout de suite ? Notez votre prédiction. »
[1–3 min : lire et appliquer config-b.yaml.]
« Regardez config-b.yaml : même kind, même namespace, même nom, même clé. Seule la valeur change. Appliquez ce fichier. Nous ne créons pas une deuxième ConfigMap. Relisez cloudshop-config avec get -o yaml ; cette ConfigMap ne contient que notre message public. La valeur de l'objet doit être B. »
[3–5 min : show-message et comparaison.]
« Lancez à nouveau bash show-message.sh. Comparez le nom et l'UID au Pod qui affichait A. Si c'est toujours le même Pod et qu'il affiche A, nous avons une observation concrète : la valeur est changée dans l'objet Kubernetes, mais la variable du processus n'a pas été actualisée. Si le Pod a été remplacé entre-temps, le test n'isole plus l'effet de la ConfigMap : notez ce fait, ne fabriquez pas le résultat. Nous allons maintenant demander un remplacement contrôlé. »

## S92 — 10:15–10:20
[0–2 min : expliquer et exécuter.]
« Tapez kubectl rollout restart deploy/catalogue -n cloudshop. Cette commande demande un redémarrage du déploiement en modifiant son template, ce qui entraîne la création d'un nouveau Pod. Ce n'est pas la reconstruction de l'image. Commandes garde trois réplicas. Nous ne touchons pas aux Services. »
[2–4 min : rollout status et show-message.]
« Attendez le rollout status, puis relisez /info avec le script. Comparez l'ancien et le nouveau nom et UID. Le nouveau conteneur doit lire B au démarrage. La référence d'image 1.0 reste la même et nous comparons aussi les imageID réellement observés. Si le runtime les représente différemment, ne présumez pas leur égalité. Regardez les noms des Pods Commandes et les Services. »
[4–5 min : conclusion.]
« Nous avons séparé changement de configuration et changement de code. Nous avons observé avant et après convergence, pas mesuré chaque instant pendant le rollout. Nous n'affirmons donc pas qu'il n'y a eu aucune coupure. La configuration non sensible est comprise ; passons maintenant à la donnée fictive. » [Ne pas relancer un rollout échoué.]

## S93 — 10:20–10:24
[0–2 min : montrer la valeur factice dans la fiche et expliquer la commande complète.]
« La commande est kubectl create secret generic cloudshop-training-secret. Generic crée ici un Secret de type Opaque. Avec --from-literal nous donnons une paire clé-valeur, LAB_TOKEN et une valeur publique qui dit clairement qu'elle n'est pas une vraie information d'authentification. Nous ne ferions pas cette démonstration avec un vrai mot de passe dans le terminal. Exécutez exactement la ligne de la fiche. Si le Secret existe déjà, arrêtez-vous, ne l'écrasez pas. »
[2–4 min : get secret.]
« Tapez kubectl get secret -n cloudshop. Repérez notre nom, le type et le nombre de données. Le tableau n'affiche pas la valeur. Ne demandez pas -o yaml ni un décodage de la valeur. Ne confondez pas cette prudence avec un contrôle d'accès : une personne autorisée pourrait lire le Secret. Nous allons vérifier qu'un conteneur peut recevoir la donnée sans l'imprimer. »

## S94 — 10:24–10:29
[0–2 min : lire le manifeste, pointer deux chemins.]
« Regardez secret-probe.yaml. C'est un Pod temporaire, nommé cloudshop-secret-probe, avec un label de lab qui ne correspond ni à app=catalogue ni à app=commandes. Nous réutilisons une image Python déjà importée, Commandes 1.0, mais remplaçons sa commande : il ne lance pas le service Commandes. Il ne reçoit pas de token de ServiceAccount automatique. Dans env, secretKeyRef référence la clé LAB_TOKEN. Dans volumes, un volume Secret projette cette clé comme un fichier monté en lecture seule. Le conteneur tourne sans privilège root. Le petit programme fourni compare les deux valeurs à la valeur factice attendue ; aucune programmation n'est demandée. »
[2–4 min : create, wait, logs.]
« Exécutez kubectl create -f secret-probe.yaml. Attendez la phase Succeeded avec la commande wait de la fiche. Ce Pod est une tâche courte, avec restartPolicy Never ; après succès, l'affichage Completed est normal. Lisez ses logs : le marqueur SECRET_INJECTION_PASS doit apparaître, sans valeur imprimée. En cas d'échec ou de timeout, gardez les événements et les logs, ne recréez rien automatiquement. »
[4–5 min : question.]
« Est-ce que cette preuve démontre le chiffrement au repos de Kubernetes ? » [Non, seulement l'injection et la lecture attendues.] « Et est-ce que CloudShop utilise maintenant ce Secret ? » [Non, test distinct.] « Nous allons nettoyer ce que nous avons créé et retrouver la configuration de départ. »

## S95 — 10:29–10:35
[0–2 min : retirer la référence, attendre, relire.]
« Tapez kubectl set env deploy/catalogue SHOP_MESSAGE- -n cloudshop. Le tiret à la fin du nom supprime cette seule définition d'environnement du template. ORDERS_URL doit rester. Attendez le rollout status, puis bash show-message.sh. Le message par défaut doit revenir. Vérifiez la référence absente dans describe deploy catalogue. Ne réappliquez pas le manifeste complet du jour 1 : il remettrait Commandes à un seul réplica. »
[2–4 min : nettoyage ciblé, seulement si les résultats sont conformes et objets identifiés.]
« Nous pouvons maintenant supprimer les trois objets temporaires créés par ce TP, dans l'ordre de la fiche : Pod de test, Secret, ConfigMap. Nous n'effaçons pas le namespace ni les Deployments. Nous avons retiré la référence ConfigMap avant de supprimer l'objet. Vérifiez le nom et l'UID relevé à la création avant chaque commande. Un nom seul ne suffit pas si l'objet a été remplacé. Vérifiez aussi l'absence de référence restante dans d'autres charges. Si doute, arrêtez-vous et appelez-moi. En cas d'erreur, arrêtez-vous et gardez les preuves ; pas de --force. »
[4–6 min : contrôle final et transition.]
« Regardez les Deployments et les Services. Catalogue doit être à un sur un et Commandes à trois sur trois. Comparez les trois noms Commandes et les adresses des Services à vos notes initiales. Lancez le test d'ordre interne utilisé hier : nous attendons une commande simulée HTTP 200, total cinq mille centimes, version 1.0. Notez les vraies sorties. La configuration effective est revenue au départ, pas nécessairement les mêmes UID ni l'historique des ReplicaSets de Catalogue. Nous laissons le tunnel fermé ; le prochain TP étudie les Services. » [Si le temps manque, ne pas déclarer la clôture ; résoudre sous contrôle avant mutation du TP suivant.]

[C04c, S91/S93/S94] Avant apply B comparer UID CM ; relever UID du Secret par JSONPath metadata.uid seulement (pas de valeur), puis UID du Pod à create. Si l'objet a été recréé ou le fichier est inconnu, STOP. Référence commandes exacte dans TP.
