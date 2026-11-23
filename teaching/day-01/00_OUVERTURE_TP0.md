# Jour 1 — Ouverture pédagogique et TP0 (conception/essai simultanés)

**État : PREPARED — non exécuté, durée non mesurée.** Date de préparation : 2026-11-23.
Source contractuelle : annexe Kubernetes Ambient IT (08/09/2026), J1-01 à J1-09 ; guide formateur (20/05/2025).
Dépendance : `infrastructure/PREFLIGHT_READONLY.md` et snapshots avant toute écriture.

## Mode de travail [DECISION]
La conception du cours, le rafraîchissement technique du formateur et les essais réels **progressent ensemble à chaque micro-étape**. Pas de parcours d'apprentissage formateur indépendant puis réécriture ultérieure du cours. Chaque expérience donne lieu à : (a) notion en français simple, (b) commande précise et résultat, (c) correction/dépannage, (d) durée mesurée et ressources, (e) version utilisable comme fiche TP/slides ; aucune réussite sans sortie réelle.

L'infrastructure de test actuelle est une seule VM ENV-01 (Debian 12 avec K3s déjà présent). Cible pour la création dans le cours : cluster multi-Node **k3d** sur cette VM uniquement, **sous réserve** de disponibilité Docker, ressources/ports, absence de dépendances essentielles de l'ancien K3s et sauvegarde/récupération validée. Aucune suppression K3s autorisée/actée à ce stade. Ne pas créer une deuxième VM par défaut.

## Déroulement projeté de l'ouverture (non mesuré)
| Heure cible | Activité | Syllabus | Nature | Preuve / vérification |
|---|---|---|---|---|
| 09:00–09:08 | Objectifs du jour, application fil rouge et questions de départ | J1-01/03 | Mini-discussion | Reformuler : monolithe vs microservices |
| 09:08–09:18 | Exemple concret de parcours HTTP : fonctions groupées vs composants séparés | J1-01/03 | Schéma + conversation | Pouvoir identifier deux responsabilités applicatives |
| 09:18–09:28 | TP0 : observer la VM et l'outil Docker **déjà installé chez les stagiaires** | J1-04, prérequis | TP | Docker disponible, ou incident explicité |
| 09:28–09:43 | 12-factor et principes image/conteneur/runtime (vue d'ensemble) | J1-02/04 | Mini-cours | Expliquer image vs conteneur, configuration externe |
| 09:43–10:15 | Premier vrai TP Docker : obtenir et exécuter une image, inspection/logs | J1-05/06 | TP | Sortie effective encore à valider |
| Après 10:15 | Dockerfile/image, registres, puis création du cluster k3d et déploiements | J1-07/15 | À découper/tester | Pas d'horaire figé avant répétition |

Horaires indicatifs ; les 21 h contractuelles et le ratio 60 % TP/40 % théorie se mesurent et s'ajustent sur le programme complet. Prévoir corrections et pauses.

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

## Micro-étape actuelle du formateur — P1/READ-ONLY
**Cette vérification est un préflight instructeur hors des 21 h de classe, et précède toute désinstallation éventuelle du K3s présent.** Sur ENV-01 uniquement, ne pas lancer sur production :
```bash
date -Is
hostnamectl
nproc
free -h
df -h /
for c in docker k3d k3s kubectl; do command -v "$c" || true; done
systemctl is-active docker k3s || true
sudo k3s kubectl get nodes
```
Les commandes ne sont pas destructives ; `sudo` peut demander une authentification. Masquer nom d'hôte/IP/identifiants avant transmission. Les sorties serviront à décider s'il faut préserver, reconstruire ou désinstaller K3s **après snapshot testé**. Pour l'instant, l'état des données et du rollback est inconnu ; **ne rien supprimer**.

## Risques et critères d'arrêt
- L'ENV-01 avait K3s et des Pods Argo CD/démo ; le script de désinstallation K3s supprime datastore local et volumes persistants locaux (docs K3s : https://docs.k3s.io/installation/uninstall). Aucune désinstallation sans inventaire et rollback.
- k3d requiert Docker et `kubectl` selon la documentation officielle https://k3d.io/stable/ ; une création de cluster peut changer le contexte kubeconfig par défaut. Nous choisirons un kubeconfig isolé et des paramètres réseau adaptés **après préflight**.
- 2 vCPU / 7,8 GiB RAM ancienne observation : aucune garantie de taille adaptée à plusieurs nœuds logiques et aux autres outils ; mesurer.
- Les tests J1-01 à J1-15 restent **NOT_TESTED** tant que leurs observations ne sont pas disponibles.

## Pour chaque prochaine micro-étape
Créer fiche : terme à expliquer (français oral + explication persane au formateur), commande, machine, préconditions, comportement attendu, résultat réel anonymisé, erreurs/correction, durée de chaque sous-partie, mesure ressources, évaluation de l'apprenant, statut, prochaine action. Synchroniser test log, couverture et HANDOFF.
