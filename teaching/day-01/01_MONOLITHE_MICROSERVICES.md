# J1-AM-02 — Début simple : pourquoi monolithe et microservices ?

**Version 0.3 — 23/11/2026, PROPOSAL, non répétée en classe.**
**Exigence officielle** : J1-01 « Application monolithique versus Micro-services » (annexe Ambient IT, 08/09/2026). Les J1-02 (12 facteurs) et J1-03 (évolution vers microservices) seront approfondis ensuite.
**Créneau proposé** : **09:15–09:25 (10 minutes)**. Horaire canonique : `../TIMETABLE.json`.

## Décision après retour du formateur
L'exemple Python `demo-architecture/demo.py` est **retiré du parcours pédagogique actif**. Il est conservé au dépôt comme **historique expérimental non retenu** et ne doit pas être distribué aux stagiaires ni présenté comme un prérequis. Les commandes `python3`, ports, statuts HTTP et processus de cette démonstration apportaient une charge cognitive inutile au premier sujet.

**Principe** : une seule idée à la fois, contexte familier, explication très courte, dessin en direct fait par le formateur avec participation orale des élèves, puis une question de vérification. **Pas de code, pas de terminal, pas de nouvelle installation, pas de tâche autonome au départ.** La première vraie manipulation informatique viendra dans la séquence Docker après mise en contexte.

## Une idée et un exemple
Imaginez un site de réservation de rendez-vous avec deux fonctions :
1. Voir les prestations.
2. Réserver un rendez-vous.

**Important** : le site visible au navigateur ne prouve pas son architecture interne. Les deux dessins suivants sont deux façons *hypothétiques* de réaliser **la même interface**, pas la description technique d'un site existant.

### Dessin A (monolithique)
```text
Utilisateur / navigateur
          |
     Application
  +-------------------+
  | Voir prestations  |
  | Réserver          |
  +-------------------+
```
Un seul ensemble applicatif déployé ensemble. Cela ne dit pas nécessairement « un seul serveur physique » ni « une seule fonction ».

### Dessin B (plusieurs services)
```text
Utilisateur / navigateur
          |
   +-------------------+ 
   | Service Catalogue |
   +-------------------+
          |
    Communication
          |
   +-------------------+
   | Service Réservation|
   +-------------------+
```
Plusieurs composants applicatifs qui **peuvent** être déployés séparément et doivent gérer leurs échanges. Les limites de services sont des choix de conception ; ce schéma est volontairement simplifié.

## Conduite orale en français (10 minutes, à éprouver)
**09:15–09:18 — Nommer un exemple familier, expliquer.**
> « Prenons un site de réservation. On peut consulter des prestations et réserver un rendez-vous. Vous connaissez ce type de site. »
>
> « On peut construire ces deux fonctions dans une seule application que l'on déploie ensemble. C'est un exemple d'application monolithique. »

**09:18–09:22 — Dessiner avec eux, pas leur donner un exercice.**
Le formateur trace le dessin A à l'écran et pointe les deux fonctions :
> « Regardez, ici nous avons une application avec deux fonctions. »

Il trace ensuite le dessin B en séparant deux responsabilités :
> « Et ici, nous avons deux services séparés. On peut les faire évoluer séparément. Mais ils doivent communiquer. »

**09:22–09:25 — Une question, observation et transition.**
> « Si nous voulons modifier seulement la réservation, quelle est la différence entre les deux dessins ? »

Attendre une réponse courte :
- Monolithe : dans cet exemple, l'ensemble est déployé comme une unité.
- Microservices : le service Réservation peut évoluer indépendamment **si ses contrats et dépendances le permettent**.
- Compromis : communications et exploitation plus complexes, ce n'est pas automatiquement mieux.

Conclure :
> « Voilà l'idée essentielle : Kubernetes n'oblige pas à utiliser des microservices. Il nous aide à exécuter et gérer des applications conteneurisées. Nous allons maintenant voir les bonnes pratiques des applications conçues pour le cloud, puis nous les exécuterons avec Docker. »

## Critère de compréhension
À la fin de ces 10 min, un apprenant doit pouvoir dire : « Dans un monolithe, ces fonctions sont déployées ensemble ; avec plusieurs services, elles peuvent être déployées séparément, avec des échanges à gérer. »

Ne pas introduire ici : API détaillée, ports HTTP, disponibilité/HA, découpage du code, Python, YAML, Pod, Node, cluster ou orchestration avancée. Ces mots apparaîtront lorsqu'ils auront une utilité **visible** dans les TP à venir.

## État et gestion du temps
- [PROPOSAL] 10 minutes au lieu de 25 ; durée de répétition **non mesurée**.
- Le temps dégagé est réservé, provisoirement, au TP Docker de consolidation en fin de matinée. Pas de quota rigide de pratique/théorie par demi-journée ; respecter le programme complet dans 21 h.
- [NOT_TESTED] Aucune répétition avec quatre participants, aucune validation définitive.
- La méthode reste révisable ; le formateur peut encore alléger les deux schémas après première répétition.

## Transition vers J1-02 et J1-03
Le monolithe/microservices est **une porte d'entrée**, pas une fin en soi. Passer à une sélection progressive des principes « 12 facteurs », en les reliant ensuite à une manipulation Docker simple : une image, un conteneur, un résultat observable, une modification de configuration. C'est dans ce TP que démarre le travail en terminal.
