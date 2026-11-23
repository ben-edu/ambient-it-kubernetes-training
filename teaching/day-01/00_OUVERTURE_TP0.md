# Jour 1 — Ouverture pédagogique et TP0 (conception/essai simultanés)

**État : PREPARED — non exécuté, durée non mesurée.** Date de préparation : 2026-11-23.
Source contractuelle : annexe Kubernetes Ambient IT (08/09/2026), J1-01 à J1-09 ; guide formateur (20/05/2025).
Dépendance : `infrastructure/PREFLIGHT_READONLY.md` et snapshots avant toute écriture.

## Mode de travail [DECISION]
La conception du cours, le rafraîchissement technique du formateur et les essais réels **progressent ensemble à chaque micro-étape**. Pas de parcours d'apprentissage formateur indépendant puis réécriture ultérieure du cours. Chaque expérience donne lieu à : (a) notion en français simple, (b) commande précise et résultat, (c) correction/dépannage, (d) durée mesurée et ressources, (e) version utilisable comme fiche TP/slides ; aucune réussite sans sortie réelle.

L'infrastructure de test actuelle est une seule VM ENV-01 (Debian 12, K3s actif). Le formateur a confirmé le 23/11 que c'est un lab jetable sans données importantes, **avec backup disponible**, et souhaite le convertir en environnement Docker/k3d. Cible : cluster multi-Node **k3d** sur cette seule VM, après désinstallation contrôlée de K3s et installation de Docker. Le backup est déclaré présent, mais aucun restore n'est testé. Ne pas créer une seconde VM par défaut.

## Horaire du Jour 1 — source unique dans [TIMETABLE.json](../TIMETABLE.json)

Le créneau **09:00–09:15** est réservé à l'accueil, au tour de table court et aux objectifs de la matinée. À **09:15–09:25**, exemple connu de réservation et deux schémas très simples pour distinguer monolithe/microservices, sans code ni terminal. À **09:25–10:00**, premières bonnes pratiques « 12 facteurs » en les reliant à des exemples concrets. **Les premiers TP Docker commencent ensuite vers 10:00** sur la VM déjà équipée. L'après-midi **13:30–17:00** est réservé à la création du cluster k3d, à l'architecture, kubectl et au déploiement/exposition/scaling. Toutes les durées sont **provisoires** et seront ajustées d'après des tests chronométrés.

Ne pas dupliquer les horaires par bloc ici : **le fichier JSON est leur source canonique**. Le récit complet de l'accueil et les objectifs des 6 demi-journées sont dans [COURSE_RUNBOOK.md](../COURSE_RUNBOOK.md).

## Mini-script oral français — ouverture [PROPOSAL]
« Bonjour à tous. Pendant trois jours, nous allons apprendre Kubernetes en construisant et en observant une petite application. On commence par comprendre pourquoi on utilise des conteneurs et des microservices. Ensuite, nous créerons un cluster de laboratoire, puis nous déploierons et ferons évoluer notre application. Après chaque explication, vous aurez une manipulation à faire et un résultat à vérifier. »

## Exemple introductif (ne pas prétendre qu'il est déjà codé)
Une application de réservation fictive propose trois fonctions : afficher un catalogue, enregistrer une réservation, consulter le statut. Dans un monolithe, les trois fonctions peuvent se trouver dans une même unité de déploiement. Avec des microservices, elles peuvent être séparées en services autonomes. **Ce ne sont pas trois Pods par définition** : l'architecture applicative et les objets Kubernetes sont deux niveaux différents.

## TP0 côté stagiaire — après prérequis vérifiés [PREPARED]
Objectif : identifier l'environnement Linux/Docker avant d'exécuter un conteneur.
Commandes envisagées (lecture seule) :
```bash
uname -s
docker --version
docker ps --format 'table {{.Names}}\t{{.Status}}'
```
Sortie attendue : Linux, version Docker, liste de conteneurs (éventuellement vide). Si Docker est absent, ce n'est pas une erreur du programme mais un prérequis manquant ; parcours de secours à prévoir. Ne pas considérer ces commandes comme exécutées.

## État actuel du préflight (hors heures de cours)

[OBSERVED] VM ENV-01 au 23/11/2026 13:34 CET : Debian 12 (KVM), 2 vCPU, RAM 7.8 GiB (5.3 GiB disponible), 87 GB libres, Docker et k3d absents, K3s actif avec un unique nœud Ready (`v1.36.3+k3s1`). Voir **[résultat préflight](../../tests/PREFLIGHT_ENV01_2026-11-23.md)** ; pas de secret ni Machine ID committé.

[USER STATED] VM jetable, backup pris, aucune donnée importante. La suite prévue est la désinstallation de K3s sur **ENV-01 seulement**, puis Docker et k3d. Cette opération **modifie/supprime** des composants et les volumes locaux de K3s ; la sauvegarde demeure l'option de retour arrière. La procédure exacte de restauration n'a pas été testée.

Documentation de désinstallation : https://docs.k3s.io/installation/uninstall. Toute commande reste **à exécuter par le formateur** ; jamais marquer PASS avant résultat.

## Pour chaque prochaine micro-étape
Créer fiche : terme à expliquer (français oral + explication persane au formateur), commande, machine, préconditions, comportement attendu, résultat réel anonymisé, erreurs/correction, durée de chaque sous-partie, mesure ressources, évaluation de l'apprenant, statut, prochaine action. Synchroniser test log, couverture et HANDOFF.
