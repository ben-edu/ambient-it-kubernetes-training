# J1 — Première vraie séquence de classe : monolithe vs microservices

**Préparation pédagogique — version 0.1, NON TESTÉE.** Horaires pilotés par `../TIMETABLE.json` ; bloc J1-AM-02, prévu 09:15–09:40 (25 min). Cible officielle J1-01 et J1-03. Ne pas confondre cette séquence avec l'installation préalable de Docker sur la VM de lab.

## Résultat attendu (langage étudiant)
« Je peux expliquer pourquoi une application en un seul déploiement (monolithe) peut être divisée en services autonomes et identifier les limites d'une telle séparation. »

## Déroulé provisoire — théorie + action immédiate
- **09:15–09:20, 5 min :** Expliquer une application fictive de réservation : `catalogue`, `réservation`, `statut`. Dans un monolithe, tout peut être livré ensemble. Dans une architecture microservices, ces fonctions **peuvent** être livrées indépendamment et communiquer par API. Ne pas affirmer que tout monolithe est mauvais ni que chaque fonction doit devenir microservice.
- **09:20–09:30, 10 min : TP très court sans installation système.** Chaque stagiaire dessine deux blocs : (A) une application unique avec trois responsabilités ; (B) trois services distincts plus les échanges réseau entre eux. Il indique ce qui se passe lorsqu'on doit seulement mettre à jour la fonction « catalogue ». L'objectif est une décision d'architecture, pas la maîtrise de Kubernetes à ce stade.
- **09:30–09:37, 7 min :** Comparer les réponses : unités de déploiement, isolation des changements, communication et problèmes apportés par la distribution (réseau, données, monitoring).
- **09:37–09:40, 3 min :** Vérification orale avant le thème 12-factor : « Une application avec trois Pods Kubernetes est-elle nécessairement composée de trois microservices ? » **Non** : Pod = ressource d'exécution, microservice = découpage applicatif.

## Paroles du formateur — français simple (brouillon)
« Imaginez une application de réservation. Elle permet d'afficher les services, de réserver et de consulter le statut. Si tout est dans une seule application que l'on déploie ensemble, on parle d'architecture monolithique. »

« On peut aussi séparer ces fonctions en plusieurs services. Chaque service a une responsabilité et communique avec les autres par le réseau. C'est une approche microservices. »

« Maintenant, à vous : dessinez les deux architectures et expliquez ce qui change si nous voulons modifier seulement le catalogue. Vous avez dix minutes. »

« Kubernetes ne transforme pas automatiquement un monolithe en microservices : c'est d'abord un choix de conception applicative. Nous utiliserons ensuite des conteneurs pour exécuter notre application. »

## Critère de réussite, temps et statut
- Critère : différencier **architecture du code**, **unité de déploiement** et **Pod** ; citer au moins un bénéfice et un coût des services distribués.
- Temps : 25 min **cible seulement**, non mesuré en condition de classe.
- `actual_*` non renseigné ; statut `PREPARED`, **PAS EXECUTED_PASS**.
- Le projet fil rouge doit avoir un exemple exécutable ultérieur. Son code n'a **pas** encore été choisi ou testé.

## Ensuite (ordre officiel)
J1-02 : principes 12-factor ; J1-04 à J1-08 : Docker/containerd, images, interaction, Dockerfile et registry ; J1-09 : création de cluster k3d (après-midi). Le **premier terminal Docker apprenant** viendra après les explications initiales, sur une VM préparée avant session.

## Règle PREP ≠ CLASS
**PREP (avant le 7 décembre)** : enlever K3s de la VM de lab, installer Docker Engine, régler accès SSH et les versions, créer/snapshotter les modèles, valider les exercices.
**CLASS (à partir de 09:00)** : accueil, objectifs, microservices et premier exercice ci-dessus. Pas de `apt update`, `dpkg-query`, clé GPG ou réinstallation de l'OS dans la classe, sauf incident exceptionnel.
