# J1-AM-02 — Monolithique versus microservices : observer d'abord, expliquer ensuite

**Version 0.2 — scénario révisable, NON exécuté sur ENV-01.**
**Source officielle** : annexe Ambient IT « Formation Kubernetes », 08/09/2026, Jour 1 : « Application monolithique versus Micro-services » (J1-01). Ce scénario prépare J1-02 « 12 facteurs » et J1-03 « Faire évoluer une application vers les micro-services » ; **la source officielle n'impose pas cette démonstration Python particulière**.
**Horaire provisoire** : 09:15–09:40 (25 min), source canonique `../TIMETABLE.json`.

## Règle de conception du formateur [DECISION 23/11/2026]
**Pas d'exercice autonome dès la première minute.** Le formateur introduit brièvement le problème, montre une application *réelle*, fait reproduire **avec lui** ses observations et son incident, puis explicite le vocabulaire et seulement ensuite questionne les participants. Cycle : **voir → faire ensemble → constater → comprendre → vérifier**.

## Objectif observable, annoncé oralement
« À la fin de cette séquence, vous saurez reconnaître une application monolithique et une architecture à plusieurs services, et expliquer comment une panne et les dépendances influencent leur fonctionnement. »

## Préparatifs techniques hors des 25 min [PREP]
- VM Linux avec `python3` disponible **à confirmer sur ENV-01 et sur les postes stagiaires** ; pas besoin d'écrire du Python, d'installer Kubernetes ou de construire des images.
- Distribuer à l'avance **[demo.py](demo-architecture/demo.py)** avec les supports pédagogiques. Ne pas dépendre d'un `git clone` du dépôt privé du formateur en direct.
- Chaque stagiaire exécute l'exemple sur **sa propre VM** (les ports restent locaux à la VM) ; à défaut, le formateur fait une démonstration par partage d'écran avec questions d'observation, en distinguant le statut TP/DEMO.
- Le programme est une **simulation volontairement minimale** d'une application de réservation, pas une conception de production : ports 18080 (monolithe), 18081 (catalogue), 18082 (réservations), interface **127.0.0.1 seulement**. Prévoir une copie neuve et vérifier qu'aucun de ces ports n'est déjà occupé.
- Avant l'ouverture pédagogique, vérifier le fichier : `python3 -m py_compile demo.py`. Réaliser le cycle complet et nettoyer ; ne pas prétendre que le TP est validé sur ENV-01 tant que ses sorties ne sont pas reçues.

## Script complet enseignant — français oral + gestes précis

### 09:15–09:19 — Présentation très courte (4 min)
**Dire :**
> « Nous allons partir d'une application de réservation. Elle permet de consulter un catalogue et de réserver une prestation. »
>
> « Dans la première version, les deux fonctions sont exécutées par un seul programme. C'est notre exemple monolithique. »
>
> « Dans la deuxième version, le catalogue et les réservations fonctionnent dans deux programmes séparés. Ils doivent communiquer par le réseau. »
>
> « On va lancer les deux versions ensemble, puis provoquer une petite panne pour voir la différence. »

**Montrer seulement deux dessins très simples** : un rectangle contenant Catalogue + Réservations ; puis deux rectangles Catalogue ↔ Réservations. Aucun vocabulaire Kubernetes, Pod, Node ou Docker n'est requis ici.

### 09:19–09:23 — Monolithe : première observation guidée (4 min)
**Dire :** « Ouvrez le terminal, placez-vous dans le dossier du fichier que vous avez reçu. Je fais les commandes avec vous. »

```bash
python3 demo.py start-monolith
python3 demo.py observe-monolith
```

**Résultat attendu** : un seul processus écoute sur `127.0.0.1:18080`, avec deux URL `/catalogue` et `/reservations` qui répondent **HTTP 200**.

**Dire pendant que les résultats s'affichent :**
> « Regardez : une seule application répond aux deux demandes. Nous avons deux fonctionnalités mais un seul programme à démarrer et à arrêter. »

### 09:23–09:27 — Deux services : deuxième observation guidée (4 min)
```bash
python3 demo.py start-microservices
python3 demo.py observe-microservices
```

**Résultat attendu** : les programmes Catalogue (`18081`) et Réservations (`18082`) répondent. `/reservations` appelle le Catalogue en HTTP avant de donner sa réponse ; l'ensemble fonctionne tant que cette dépendance est disponible.

**Dire :**
> « Cette fois, nous avons deux processus indépendants. Le service de réservation contacte le service catalogue pour répondre. Il y a donc une communication entre services. »

### 09:27–09:30 — Panne volontaire, ensemble (3 min)
```bash
python3 demo.py stop-catalogue
python3 demo.py observe-microservices
```

**Résultat attendu** :
- `/catalogue` ne répond plus (connexion refusée) ;
- `/health` du service Réservations répond toujours **HTTP 200** : son processus fonctionne encore ;
- `/reservations` répond **HTTP 503** : ce parcours dépend de Catalogue, indisponible.

**Dire :**
> « Le service réservations tourne toujours, mais il ne peut plus terminer cette opération sans le catalogue. Voilà une différence importante : séparer les services permet d'agir sur leurs processus séparément, mais cela crée aussi des dépendances réseau. »

**Attention pédagogique** : ne pas annoncer que « les microservices restent tous fonctionnels quand un autre tombe » ; l'exemple prouve précisément le contraire pour la requête dépendante.

### 09:30–09:37 — Exploiter ce qu'ils viennent de voir (7 min)
**Poser oralement, en montrant la sortie du terminal :**
- « Dans le monolithe, combien de programmes avions-nous lancés ? » → Un, avec deux fonctionnalités.
- « Dans la deuxième version, combien de processus tournent ? » → Deux.
- « Est-ce que le service Réservations est complètement arrêté après la panne ? » → Non : `/health` répond, mais `/reservations` échoue à cause de sa dépendance.
- « Quel avantage et quel nouveau problème voyons-nous ? » → Déploiement/gestion séparés possibles ; dépendances, réseau et observabilité plus complexes.

**Compléter** : le découpage en microservices n'est pas forcément préférable dans tous les projets. Plusieurs réplicas d'un même programme ne deviennent pas automatiquement plusieurs microservices. Une démonstration sur un seul hôte **ne prouve ni scalabilité réelle ni haute disponibilité physique**.

**Si le temps le permet (bonus, pas obligatoire)** : arrêter le monolithe et observer que ses deux fonctions cessent de répondre.
```bash
python3 demo.py stop-monolith
python3 demo.py observe-monolith
```

### 09:37–09:40 — Conclusion, vérification, transition (3 min)
**Dire :**
> « Nous venons d'observer deux modèles d'architecture. Un monolithe regroupe ici les fonctions dans un seul programme. Avec plusieurs services, nous pouvons les gérer séparément, mais nous devons aussi gérer leurs communications et leurs pannes. »
>
> « La prochaine question, c'est : comment construire et configurer ces applications pour qu'elles fonctionnent bien dans le cloud ? C'est le lien avec les principes des douze facteurs. »

**Question de vérification**, seulement après observation : « Si le service Catalogue s'arrête, pourquoi notre service Réservations ne peut-il plus donner la réponse normale ? »

## Nettoyage de l'environnement — à faire par le formateur et les stagiaires
```bash
python3 demo.py cleanup
```
Arrête les trois processus du TP et libère les ports (aucun objet Kubernetes ou conteneur Docker n'a été créé dans cette séquence).

## Validation et suivi
- [LOCAL ASSISTANT TEST] Syntaxe Python et cycle start/observe/stop/cleanup **exécutés avec succès dans un environnement isolé d'essai**, pas sur ENV-01 ; détails dans [journal de test](../../tests/DEMO_ARCHITECTURE_LOCAL_2026-11-23.md).
- [OPEN] `python3` disponible sur VM ENV-01 ? Ports libres ? Résultat réel et temps de quatre participants ? À mesurer.
- [OPEN] Version stagiaire distribuée via Ambient IT/ZIP, sans accès au dépôt GitHub privé.
- [NOT_TESTED] Aucun résultat fourni depuis la VM ENV-01, aucun chronométrage réel de session et aucun ID de couverture officielle encore passé.
- [PROPOSAL] Le contenu et les temps peuvent être simplifiés, allongés ou déplacés ; maintenir la couverture de J1-01..03 et la limite de 21 h. **Ne pas forcer un ratio fixe théorie/pratique dans chaque demi-journée.**

## Étape suivante du fil rouge
J1-02 — « 12 facteurs » et qualité cloud-native ; relier aux paramètres, port, journaux et indépendance du processus observés. Puis Docker et containerd, sans exiger la connaissance de Python pour comprendre la première démonstration.
