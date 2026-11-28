# C04a — revue pédagogique J1-AM, 28/11/2026
Statut REVIEWED_DRAFT, pas de PASS technique. Base 32d0432daa1941ee9ceeccc19e650ac5318f0131. Revue documentaire six blocs / 34 slides, scripts FR, guides FA, trois repères, trois TP et PREP, corrections. Temps prévus 210 min, 79 T / 131 P ; aucun temps mesuré. Pas de changement TIMETABLE, labs, manifests ou ZIP C03.

## Références officielles contrôlées
SRC-01/02/03 originaux examinés (empreintes dans SOURCE_REGISTER). Objectifs : intérêt Kubernetes/microservices, déploiement cloud-native, production, auto-scaling, HA/auto-réparation, volumes, monitoring, automatisation des versions. 44 entrées normalisées dans la matrice, 15+17+12. J1-AM 8 entrées. Guide : présence 15 min avant, introduction ~30 min, premier TP ~1h, cycles théorie/pratique 20–30/20–40 min, correction live, Q&A quotidien, plan B, accessibilité, support numérique, QCM. Ouverture 15 min + entrée dans l'architecture 15 min ; premier TP vers 10:09. Réconcilier pauses/administration et temps réel ; aucun quota mesuré. Recommandations de nombre de slides à arbitrer : 34 micro-slides le matin, 74 au J1, contre suggestion ~35–40/jour ; pas une preuve d'excès de durée ni d'acceptation. Original PPTX 13:9, 61 slides ; première 8 rendues. Aurélia permet template propre ; proposition 16:9 pour ne pas déformer les diagrammes et écran partagé. 3 inscrits confirmés, max4 ; prérequis, relecture semaine du 30/11, QCM ≥5, Digiforma selon mail 27/11. Ne pas envoyer de mail sans autorisation.

## Traçabilité réelle des ressources, non de l'exécution
| Rubrique | Slides/activité | Évaluation et limite |
|---|---|---|
| J1-01 | S04–08, S25, architecture monolithe/microservices | comparer responsabilité, déploiement, panne ; CS-05/06 historique, replay ouvert |
| J1-02 | S09–13, douze facteurs explicités | questions configuration, état, dépendances, logs ; pas certification |
| J1-03 | S14–15, S22–28 | extraction expliquée et build code fourni ; pas développement depuis zéro, pas intégration PostgreSQL |
| J1-04 | S16–17 | CLI/daemon/containerd/runtime, couche image/conteneur ; vérifier explication |
| J1-05 | S18–19 | pull Python, run image CloudShop locale, santé/produits/commande ; fallback non équivalent |
| J1-06 | S20–21, S28, S33 | ps/logs/exec/inspect/stop/start, identité et état ; observation réelle attendue |
| J1-07 | S22–23, S27 | Dockerfile, build class-*, version ; NON BUILD si fallback, lock golden intact |
| J1-08 | S29–32 | public/privé, TLS/auth local, tag/push/pull, digest/cache ; registre PREP, pas téléchargement froid prouvé |
8/8 documentées ; 0 nouveau TP validé. HPA objectif transversal OPEN ; LB à examiner J2 ; Grafana multi-signaux OPEN, ne pas qualifier metrics-only d'unification.

## Revue et modifications
S01–03 accueil, attentes, programme/horaire/émargements, groupe max4 sans présumer 4 présents ; S04–08 mêmes responsabilités, déploiement, contrat HTTP, observations historiques ; S09–15 12 facteurs, backing services et stockage distincts du TP CloudShop, concurrence et arrêt non garanti ; S16–21 relation CLI/runtime, couche écrivable, commandes lisibles, accès navigateur DaaS prioritaire, preuve santé/produit/commande et reprise ; S22–28 Dockerfile, tag classe, réseau DNS, config sans rebuild, version, panne partielle ; S29–34 public/privé, TLS/auth, digest, cache, défi et transition Kubernetes. Garde C02 inchangée, pas de cache/lock écrasé. Fiche COMMANDS_AM_FR pour options, pas d'instructions longues inutiles sur slides. Vérifier credential helper réel, logout et preuve accès lors de C05/C06. Préserver séparation formateur/apprenant.

## Candidat visuel local — rendu contrôlé
34 slides PPTX natives, 1698 formes et 0 images incorporées, 34 PDF pages, 34 SVG XML parsés, HTML 34 SVG inline. Deux passes de rendu, montage de toutes les pages inspecté ; correction des ombres, séparation DB indépendante S10, parallélisme S12, flèche retour S06, progression S20/S22, orchestration S34. Pas de capture fictive ; S07 observations historiques explicitement étiquetées. Direction visuelle proposée 16:9, validation formateur et test réel PowerPoint/Windows/file:// ouverts. Les anciens SVG référencés dans les storyboards restent en place ; ne pas les confondre avec ce candidat. Transfert GitHub exact du candidat non achevé à ce stade ; livrés en fichiers téléchargeables dans le chat. Empreintes locales :
- build.py SHA256 5a156b8e85b12d7eab0613b871d41d04063dc03b630f02ae17251feff5cb52cf ; git blob 0854007a16fea762aa3070ebfebcbea1cdc16ffe
- J1-AM-C04a_S01-S34.pptx SHA256 08387b2716303466e6e6f62a890fd8aac90c99500121f58354d0c2fb4558cd6b
- J1-AM-C04a_S01-S34.pdf SHA256 476ac5a9695dba86c19ba8ce35105d947802898b68080bd4d66510b8b98f61fc
- preview.html SHA256 4fb68b54e92a93c185ecf07b72f1f3914e2446acbbee09e85891f9c5584d4d69
Ne pas dire que les nouveaux visuels sont versionnés avant readback exact. C04a reste une revue partielle de C04 ; C04b J1-PM ensuite, puis J2/J3 et QCM/synthèse. Aucun accès VM ou email envoyé.

## Reprise C04b — 28/11/2026
[OBSERVED] Archive source locale récupérée, build.py SHA256 et Git blob identiques aux empreintes ci-dessus. Générateur exact [build.py](../assets/j1-am-c04a/build.py) versionné, blob 0854007a16fea762aa3070ebfebcbea1cdc16ffe. Les trois exports locaux ont les SHA256 attendus. Les binaires ne sont pas stockés dans Git : reproduire PPTX/SVG/HTML à partir de la source, PDF via rendu du PPTX. La date interne d'un nouveau fichier PPTX peut changer le hash binaire sans changer les scènes. Anciens SVG par bloc conservés comme historique ; les liens de TP doivent être migrés lors de l'assemblage final. Aucun gate utilisateur clôturé.
