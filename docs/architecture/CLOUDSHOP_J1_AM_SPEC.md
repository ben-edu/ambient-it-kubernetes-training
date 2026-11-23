# CloudShop — spécification fonctionnelle et architecture J1-AM v0.1

[DECISION 2026-11-24] Spécification v0.1 approuvée explicitement par le formateur. Prototype [PREPARED](../../labs/cloudshop/README.md), non exécuté. Ce document définit des résultats attendus, pas des résultats observés. Références : [stratégie](../pedagogy/STRATEGY.md), [design](../pedagogy/VISUAL_DESIGN_SYSTEM.md), [syllabus](../requirements/SYLLABUS_COVERAGE.md), [acceptation](../requirements/ACCEPTANCE_CRITERIA.md), [runbook](../../teaching/COURSE_RUNBOOK.md), [calendrier](../../teaching/TIMETABLE.json). L'ADR-0002 valide la méthode, non les choix techniques proposés ici.

## 1. Objectif et périmètre
Une boutique fictive en français, volontairement minimale, avec deux responsabilités métier : **Catalogue** (consulter produits et prix) et **Commandes** (valider une quantité, calculer un total, renvoyer une confirmation simulée). Même expérience métier en monolithe et microservices. Pas de paiement, inscription, authentification, stock, panier complexe, base de données, gateway autonome, service supplémentaire ou apprentissage du langage de programmation en J1-AM. Les étudiants exploitent et modifient des artefacts préparés, pas le code métier. Aucune donnée personnelle ni transaction réelle.

## 2. Interface visible — maquette textuelle, non capture
Une seule page « CloudShop — Boutique de démonstration » : trois cartes avec produit/prix, sélection d'un produit et quantité (1 par défaut), bouton « Commander », zone de confirmation ou erreur. Exemple déterministe :

| Identifiant | Produit | Prix EUR |
|---|---|---:|
| P01 | Clavier | 25,00 |
| P02 | Souris | 15,00 |
| P03 | Casque | 40,00 |

Exemple : Clavier × 2 → « Commande simulée acceptée — 50,00 € ». Pas de promesse de sauvegarde ni d'historique en J1. Les noms, montants et parcours restent identiques dans les deux variantes.
Sous la zone métier, panneau discret « Informations laboratoire » : mode monolithe/services, version et instance des composants **ayant réellement répondu**, message de configuration ; absence d'information = indisponible/inconnue, pas vert fictif. Ne pas afficher secrets, adresses privées ou variables arbitraires. En panne Commandes, la page et les produits restent disponibles ; erreur en français et nouvelle tentative manuelle possible. L'UI ne présente pas un cache comme un résultat courant.
Visuel : Catalogue bleu #487FB5 (sac), Commandes vert pétrole #238C81 (panier), infrastructure gris #64748B, incident rouge #DC5252 avec texte et icône. Les frontières de déploiement sont explicites.

## 3. Architecture comparée
A — Monolithe : navigateur → HTTP → une application (un processus, une image et un conteneur dans ce TP) regroupant page web, module Catalogue et module Commandes ; appel interne de fonction, pas de réseau entre modules. Arrêt du conteneur = plus de page, ni catalogue, ni commande.
B — Microservices : navigateur → HTTP → Catalogue (page web, produits et petit adaptateur HTTP intégré) → HTTP → Commandes. Deux processus, deux images, deux conteneurs, déploiements indépendants. Catalogue fournit la page et la lecture de produits, valide l'identifiant et transmet un produit/prix normalisé à Commandes. Commandes valide la quantité, calcule et retourne la confirmation. Pas d'appel retour ni de gateway séparée, pas de CORS : le navigateur n'appelle que Catalogue. Ce petit adaptateur est un compromis pédagogique explicite, pas une recommandation d'architecture e-commerce de production. Catalogue n'implémente pas le calcul métier Commandes. La variante monolithe fait la même opération par appel interne. Les contrats métier sont communs et versionnés ; un service ne lit pas le stockage de l'autre.

Diagrammes de principe (à convertir plus tard en SVG éditable selon le design system) :

    Navigateur
        | HTTP
    +---v----------------------------------+
    | CloudShop monolithe                  | 1 unité de déploiement
    | UI + Catalogue -- appel --> Commandes |
    +--------------------------------------+

    Navigateur
        | HTTP
    +---v----------------+      HTTP       +-------------+
    | Catalogue + UI     | --------------> | Commandes   |
    +--------------------+                 +-------------+
    1 unité de déploiement                 1 unité de déploiement

Séquence : représenter d'abord les deux responsabilités dans une boîte, isoler Commandes (frontière + appel HTTP), conserver les deux fonctions et observer la différence opérationnelle. La séparation n'impose pas Docker ; Docker emballe/exécute, Kubernetes orchestre. Un service métier n'est ni un conteneur ni un objet Service Kubernetes.

## 4. Contrats observables proposés
| Interface | Résultat nominal / erreur attendus |
|---|---|
| GET / | 200 page boutique, identique fonctionnellement dans A/B |
| GET /api/products | 200 liste des trois produits, prix en centimes entiers, ordre stable |
| POST /api/orders (product_id, quantity) | 200 confirmation simulée, product_id, quantity, total_cents, order_version ; P01 × 2 → 5000 |
| POST /api/orders inconnu / invalide | 404 produit inconnu ; 400 quantité non entière/hors 1..10 ou requête invalide |
| POST /api/orders si Commandes arrêtée (B) | 503, message explicite « Service Commandes indisponible » ; timeout borné proposé 2 s, sans retry automatique |
| GET /health sur chaque processus | 200 si processus capable de répondre localement ; distinct de la disponibilité de la chaîne métier |
| GET /info sur chaque processus | 200 identité, version d'image applicative, instance, configuration non sensible autorisée |
| POST /internal/orders (Commandes, réseau lab uniquement) | Contrat interne produit/prix normalisé + quantité ; même calcul et validation de quantité ; pas une API publique sécurisée |

Format JSON et erreurs stables. Les tests comparent les champs métier, pas les identifiants techniques de variante/instance/version. Prix en centimes, aucun calcul flottant ni effet de bord durable. Requêtes de test uniquement synthétiques. Logs stdout/stderr avec composant, version, méthode, chemin, statut, durée ; aucune donnée sensible. Liveness locale ≠ readiness future ≠ réussite métier. Prévoir requête de corrélation et instrumentation ultérieure sans déployer de stack J1-AM.

## 5. Configuration et images
[PROPOSAL] Trois images locales nommées cloudshop-monolith:1.0, cloudshop-catalogue:1.0, cloudshop-commandes:1.0 ; variante Commandes:1.1 conserve le contrat et ajoute une confirmation textuelle visible « Merci pour votre commande » et un marqueur de version. Version non modifiable par simple variable d'environnement ; tags non réutilisés après publication, digest enregistré. Même image Catalogue pendant le changement de Commandes ; pas de rebuild Catalogue. Variables non sensibles SHOP_MESSAGE (bannière), ORDERS_URL (Catalogue en B, cible http://commandes:8080 sur réseau Docker). Valeurs par défaut et erreurs explicites si URL invalide ; modifier SHOP_MESSAGE en recréant le conteneur à image inchangée, pas en modifiant son filesystem. En interne chaque processus écoute 8080 ; ports hôte proposés 18080 (A), 18081 (B Catalogue), exclusivement 127.0.0.1 ; aucun port hôte pour Commandes, accès diagnostic depuis réseau lab. Navigateur distant via tunnel SSH local si validé ; curl depuis VM et partage d'écran comme secours ; aucun port public nouveau. Un réseau bridge nommé cloudshop-lab, résolution du nom commandes, aucun lien avec la production.
Le runtime exact, base image épinglée, fichiers de build, outil de test HTTP et registre sont à choisir à l'étape prototype ; dépendances minimales, code préparé, pas de Docker Compose obligatoire. Un registre de test privé à accès restreint et un pull public (image publique de référence approuvée) sont à tester ; registre local isolé possible, ne pas assimiler « local » à « privé authentifié ». Pas de Harbor personnel ni publication anonyme de code privé. Pull du monolithe depuis une distribution autorisée et préparée, archive OCI/Docker contrôlée comme secours (load n'est pas pull). Tester pull/push et digest si la modalité choisie le permet ; expliquer la différence d'accès public/privé même en secours. Aucun identifiant réel dans Git ou capture.

## 6. Progression J1-AM et objectifs vérifiables
Horaires uniquement dans TIMETABLE v0.5, provisoires ; aucun terminal dans les trois thèmes théoriques (hors vérification accès à l'accueil).

| Bloc | IDs officiels | Activité et résultat attendu |
|---|---|---|
| J1-AM-01 | J1-01,03 | Accueil, objectifs, montrer boutique, faire nommer deux fonctions. |
| J1-AM-02 | J1-01 | Deux schémas comparables, prédire conséquences d'une mise à jour et d'une panne ; distinguer frontière logique et déploiement. |
| J1-AM-03 | J1-02,03 | Expliquer 12 facteurs, extraction de Commandes en conservant contrat, prédictions sur réseau et configuration. |
| J1-AM-04 | J1-04,05,06 | Docker/containerd (moteur, runtime, image/conteneur), pull/run monolithe, vérifier UI et commandes, ps/logs/exec/inspect, stop puis start, observer indisponibilité globale. |
| J1-AM-05 | J1-06,07 | Build des deux images à partir de Dockerfiles préparés, lancer réseau et services, refaire les mêmes actions, config sans rebuild, remplacer seulement Commandes 1.0→1.1, panne/reprise Commandes. |
| J1-AM-06 | J1-08 + consolidation J1-04..07 | Comparer registre public et accès privé, pull/push selon protocole validé, vérifier image/version/digest ; correction et synthèse : dépendances, redémarrages et multiplication des conteneurs → besoin d'orchestration. |

Pas de kubectl, Pod, manifeste Kubernetes ou création de cluster avant J1-PM. La théorie peut annoncer la suite sans manipuler les objets.

## 7. Les douze facteurs — traçabilité, pas certification
Les intitulés correspondent au cadre 12-factor (https://12factor.net/). Regroupement didactique propre au cours, non officiel. Expliquer les 12 en théorie ; les démonstrations partielles sont signalées.

| Facteur | Exemple CloudShop / traitement prévu |
|---|---|
| I Codebase | Code versionné ; une base de code par application logique, monorepo pédagogique possible avec artefacts distincts ; GitOps J2. |
| II Dependencies | Dépendances déclarées et isolées dans les builds ; inspection Dockerfile. |
| III Config | SHOP_MESSAGE et ORDERS_URL hors code ; changement sans rebuild J1, ConfigMap/Secret J2. |
| IV Backing services | Commandes consommée via URL configurable ; base de données attachée J3. |
| V Build, release, run | Image immuable, configuration au lancement, distinction build/run J1 ; release et rollback J2. |
| VI Processes | Calcul de commande stateless J1 ; état durable externe J3. |
| VII Port binding | HTTP sur 8080, mappage hôte J1. |
| VIII Concurrency | Processus/instances indépendants ; scale J1-PM. |
| IX Disposability | Stop/start, arrêt gracieux et récupération à mesurer J1, remplacement J2. |
| X Dev/prod parity | Même image/contrat dans les environnements lab, expliquer limites ; jamais utiliser la prod. |
| XI Logs | stdout/stderr et docker logs J1, agrégation J2/J3. |
| XII Admin processes | Tâches ponctuelles dans environnement/version cohérents ; Job dédié J2. |

## 8. Matrice d'acceptation du prototype — toutes les cases NOT STARTED
| ID | Manipulation / preuve à recueillir | Critère attendu |
|---|---|---|
| CS-01 | Pull ou voie de secours explicitée, run monolithe, UI + requêtes | 3 produits et total P01×2 = 5000 ; image et instance identifiées |
| CS-02 | ps/logs/exec/inspect ; stop puis start A | accès global impossible après stop, retour 200 après start ; sortie réelle, pas capture simulée |
| CS-03 | Build séparé, réseau, run Catalogue/Commandes B | deux images et conteneurs ; résolution DNS ; mêmes résultats métier que A, entrées invalides comprises |
| CS-04 | Recréer Catalogue avec SHOP_MESSAGE différente | bannière change, image ID identique, contrat inchangé |
| CS-05 | Remplacer seulement Commandes 1.0→1.1 | confirmation change, total identique, Catalogue ID conteneur et image inchangés |
| CS-06 | Stop Commandes puis requêtes Catalogue et commande | page + produits 200, commande 503 dans délai borné, Catalogue /health 200, puis succès après reprise ; pas de faux statut sain global |
| CS-07 | Pull public, accès privé autorisé et refus non autorisé si authentifié, push/pull test selon solution | distinction vérifiée, digest contrôlé, aucun credential enregistré ; si seulement démo, le signaler et expliquer limites |
| CS-08 | Reset ciblé puis replay depuis état connu | uniquement ressources CloudShop supprimées/recréées ; pas de prune global, mêmes résultats et durée mesurée |
| CS-09 | Chronométrer pull/build/run/panne/reset, CPU/RAM/disque avant/pendant/après | mesures datées ENV-01, versions, taille images, pics observés et contexte ; aucune extrapolation prématurée 4+1 VM |
| CS-10 | Test navigateur distant via accès autorisé + terminal de secours | interface accessible sans exposition publique, vérification individuelle ; limites consignées |

Chaque preuve : date, machine, versions, commande exacte et cible, effet/rollback, sorties expurgées, résultat attendu/réel, durée. Définir scripts de test et reset après revue. Vérifier sur ENV-01 avec l'utilisateur ; pas de test local assistant présenté comme ENV-01. Les tests passants du prototype n'impliquent pas automatiquement réussite pédagogique ni capacité J3.

## 9. Évolution trois jours — réservations de conception, non implémentées
J1-PM : mêmes images et contrats, déployer Catalogue/Commandes, DNS de Service et replicas, observer répartition ; nœuds k3d logiques ≠ hôtes physiques indépendants.
J2 : configuration/Secrets fictifs, labels, Jobs, contrôleurs, versions 1.0/1.1, logs, rollback, GitOps ; mécanismes canary/blue-green à concevoir et mesurer. Aucun ajout arbitraire d'un troisième service.
J3 : faire évoluer Commandes vers enregistrement réellement persistant de commandes synthétiques, volumes, base distribuée avec réplication prouvée si revendiquée ; ajouter instrumentation logs, métriques et traces sur flux Catalogue→Commandes, visualiser et diagnostiquer. Aucun choix de SGBD, opérateur ou stack figé ici. Anticiper essais lourds avant jalon 30/11.

## 10. Revue et prochaine micro-action
[DECISION 24/11] Accord explicite reçu. Voir [journal ENV-01](../../tests/CLOUDSHOP_ENV01.md) ; prochaine étape PREP-00, lecture seule. Les critères ci-dessus restent attendus.
Le formateur doit valider simplicité de la boutique, responsabilités et sens de dépendance, comportement identique nominal, scénario panne, changement de version et progression. Après accord explicite : définir prototype minimal et protocole PREP/CLASS sur ENV-01, choisir runtime/image/registre selon reproductibilité et accès, produire le code et faire exécuter la première micro-action de test avec preuve. Aucun PPTX ni script oral final à ce stade ; les six ressources prévues par la stratégie restent obligatoires. Ne pas modifier le timing, les états des tests ou le dimensionnement avant mesures.
