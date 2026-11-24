# J1-AM-02 — script oral intégral
[DRAFT] Les crochets sont des actions, pas des paroles. Horaires proposés, non mesurés. Ne pas utiliser le terminal.

## S04 — 09:15–09:17 : même boutique
[Afficher S04 ; pointer les produits, puis la commande.]
« Prenons notre boutique CloudShop. Imaginez que vous voulez acheter un clavier. Vous ouvrez la boutique, vous consultez les produits et vous choisissez un clavier à vingt-cinq euros. Vous en voulez deux. Combien allez-vous payer ? »
[Attendre la réponse, 5 secondes.]
« Cinquante euros. Dans notre exemple, la commande est simulée : il n'y a pas de paiement réel et nous ne gardons pas encore les commandes dans une base de données. Maintenant, regardons ce que fait l'application. Quelle fonction nous permet de voir les produits et leurs prix ? »
[Réponse attendue : le catalogue.]
« Oui, le catalogue. Et quelle fonction vérifie la quantité, calcule le total et confirme la commande ? »
[Réponse : les commandes. Si silence, pointer les deux blocs et donner les noms.]
« Nous avons donc deux responsabilités différentes. Le client voit une seule boutique. Mais nous, nous allons nous intéresser à la manière dont cette boutique est construite. Ces deux responsabilités peuvent être organisées de plusieurs façons. Commençons par une application monolithique. »

## S05 — 09:17–09:20 : monolithe
[Afficher S05. Tracer ou suivre la grande frontière d'un doigt ou du pointeur ; montrer le navigateur en dehors, puis les deux modules à l'intérieur.]
« Dans une architecture monolithique, nous regroupons les fonctions de l'application dans une même unité de déploiement. Regardez cette grande boîte. Elle représente notre application CloudShop. À l'intérieur, nous avons le catalogue et la gestion des commandes. Le navigateur envoie une requête à cette application. Quand le client choisit deux claviers, le module Catalogue connaît le produit et le prix. Il demande au module Commandes de calculer le total. Dans notre exemple, cet appel se fait à l'intérieur du même programme. Nous n'avons pas besoin d'envoyer une requête HTTP entre ces deux modules. »
[Suivre la flèche interne, puis revenir à la frontière.]
« Attention, un monolithe peut être bien organisé. On peut avoir plusieurs modules et un code très propre. Le mot monolithe ne signifie pas que tout le code est mélangé. Ce qui compte ici, c'est que nous livrons et déployons l'application comme un ensemble. Dans notre petit laboratoire, cet ensemble correspond à un seul processus et, plus tard, à un seul conteneur. Ce n'est pas une définition universelle : une application monolithique peut avoir plusieurs instances. »
« Imaginons que nous voulons changer uniquement le message de confirmation des commandes. Est-ce que nous allons déployer seulement le module Commandes dans cette architecture ? »
[Attendre 5–10 s ; réponse : non, nouvelle version de l'unité entière. Reformuler si besoin.]
« Ici, non. Nous changeons une partie du code, mais nous déployons une nouvelle version de l'ensemble de l'application. Cela peut être simple et parfaitement adapté à un petit projet. Regardons maintenant une autre organisation. »

## S06 — 09:20–09:23 : microservices
[Afficher S06 ; pointer l'ancienne frontière mentalement, puis les deux nouvelles.]
« Nous gardons exactement la même boutique et les mêmes responsabilités. Mais cette fois, nous séparons le catalogue et les commandes en deux services que nous pouvons déployer séparément. Le navigateur communique avec Catalogue. Dans notre démonstration, Catalogue fournit aussi la page web. Quand le client passe une commande, Catalogue transmet les informations nécessaires au service Commandes par une requête HTTP. Commandes vérifie la quantité, calcule cinquante euros et renvoie sa réponse à Catalogue. Catalogue transmet ensuite la confirmation au navigateur. »
[Suivre flèches aller et retour avec le pointeur.]
« Il y a donc une différence importante : avant, nous avions un appel interne au même programme ; maintenant, nous avons un échange sur le réseau entre deux programmes. Pour que cela fonctionne, les deux services doivent respecter un contrat : quelles informations on envoie, ce que la réponse contient, et comment on signale une erreur. Si nous changeons ce contrat sans prévenir l'autre service, nous pouvons casser l'application. »
« Est-ce que le navigateur doit maintenant appeler directement le service Commandes ? »
[Réponse attendue : non, dans CloudShop le navigateur passe par Catalogue.]
« Non, pas dans notre exemple. C'est Catalogue qui communique avec Commandes. D'autres architectures existent, mais nous gardons celle-ci pour apprendre progressivement. Un microservice n'est pas un conteneur : c'est une partie de l'application organisée autour d'une responsabilité et déployable séparément. Les conteneurs nous aideront à l'exécuter, mais ils ne créent pas automatiquement cette architecture. Voyons maintenant les conséquences de cette séparation. »

## S07 — 09:23–09:27 : évolution et panne
[Avant de montrer les résultats, poser la question, ou dessiner les deux boîtes. Afficher S07 après prédiction.]
« Première situation : je veux modifier uniquement le message de confirmation. Dans notre architecture à deux services, qu'est-ce que je dois remplacer ? »
[Attendre 10 s. Réponse : Commandes, si contrat compatible.]
« Oui, le service Commandes. Si son contrat reste compatible, Catalogue n'a pas besoin d'être redéployé. Dans notre laboratoire, nous l'avons réellement vérifié : Commandes est passée de la version un point zéro à un point un, Catalogue est resté à la version un point zéro et la commande a toujours donné cinquante euros. Attention : cela ne veut pas dire que la mise à jour a été faite sans interruption. Nous verrons comment mieux gérer ces mises à jour plus tard. »
« Deuxième situation : le programme monolithique s'arrête. Pouvez-vous encore consulter les produits ? Pouvez-vous commander ? »
[Attendre. Réponse attendue : non pour l'unique instance de notre exemple.]
« Dans notre exemple, non. Les deux fonctions se trouvent dans le même processus, donc si cet unique processus est arrêté, il ne peut plus répondre. Maintenant, imaginons que seul Commandes s'arrête dans la version microservices. Pouvez-vous encore consulter les produits ? Et pouvez-vous commander ? »
[Attendre réponses, puis pointer la partie Catalogue et le bloc Commandes marqué arrêté.]
« Dans CloudShop, Catalogue peut encore afficher la page et les produits. Mais il ne peut pas terminer une commande sans Commandes. Nous l'avons observé dans le laboratoire : la lecture des produits répondait normalement, avec le code HTTP deux cents ; la commande répondait cinq cent trois, service indisponible. Après le redémarrage de Commandes, la commande a de nouveau réussi. Vous allez vérifier ce comportement pendant les travaux pratiques. »
« Donc séparer deux services peut limiter l'effet d'une panne, mais ne supprime pas les dépendances. Un service peut être en fonctionnement et une fonction métier peut être indisponible. C'est une différence très importante pour la suite de la formation. »

## S08 — 09:27–09:30 : faire un choix
[Afficher S08, pointer les colonnes.]
« Alors, quelle architecture est la meilleure ? Cela dépend du besoin. Un monolithe est souvent plus simple à déployer, à tester localement et à diagnostiquer, surtout quand le projet et l'équipe sont petits. Nous pouvons aussi lancer plusieurs instances du monolithe si nous avons besoin de plus de capacité. Mais lorsque les responsabilités doivent évoluer séparément, nous devons souvent redéployer davantage de code que nécessaire. »
« Les microservices permettent de faire évoluer et, lorsque l'application le permet, d'ajouter des instances d'un service indépendamment des autres. En revanche, nous devons gérer des échanges réseau, plusieurs versions, plusieurs déploiements et des erreurs possibles entre services. Il y a davantage de choses à surveiller. »
« Si vous avez une petite application, une seule équipe et peu de changements indépendants, quelle architecture pourriez-vous choisir pour commencer ? »
[Attendre 5–10 s. Monolithe raisonnable, pas réponse absolue.]
« Oui, c'est souvent un bon point de départ. Et si la partie Commandes doit évoluer très fréquemment sans modifier Catalogue ? »
[Attendre. Réponse : séparer peut être pertinent si le coût est justifié.]
« Très bien. Ce n'est pas le nombre de boîtes qui rend une application meilleure. C'est la façon dont son architecture répond au besoin. Pour la suite, retenez trois choses : les fonctions métier peuvent rester identiques, les unités de déploiement changent, et les dépendances réseau doivent être maîtrisées. »
[Transition, 09:29:40 environ.]
« Maintenant que nous comprenons pourquoi séparer des services, voyons comment concevoir une application qui reste facile à déployer, à configurer et à exploiter. C'est le rôle des bonnes pratiques que nous allons découvrir avec les douze facteurs. »
