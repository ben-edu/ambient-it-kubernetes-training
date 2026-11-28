# C04c — revue pédagogique J2 (28/11/2026)
[REVIEWED_DRAFT] Base 24e6fb6f2384d8604d2b39aa73df9320543553c2. 11 blocs, S75–S162 (88 slides), 17 rubriques. 66 fichiers de ressources consultés (storyboards et TP/PREP détaillés, scripts FR/FA/corrections en sections/extraits ciblés), 11 générateurs examinés par en-têtes et scènes ciblées ; pas lecture exhaustive de chaque phrase ni nouveau rendu. Jour 2 : 84T/126P matin et 84T/126P après-midi, 420 min = 168T/252P (40.00%/60.00%) prévues. 32/44 rubriques J1+J2 documentées, 162/248 IDs, 840 min planifiées ; aucun PASS nouveau. TIMETABLE inchangé. 
## Traçabilité documentaire
| ID | Support / activité | Critère observable et limite |
|---|---|---|
| J2-01 | S75–79, Pod un/multi-conteneur et états | distinguer Pod/image/conteneur, phase/STATUS/Ready ; multi-conteneur conceptuel |
| J2-02 | S81–85, get/describe/logs/exec | label, UID, log réel, fichier VERSION même Pod ; lecture, pas TP de modification |
| J2-03 | S86–95, ConfigMap A→B et Secret fictif | même UID Pod lit A, nouveau lit B, env+volume probe et Succeeded, retour défaut ; pas chiffrement au repos prouvé |
| J2-04 | S96–104, ClusterIP/NodePort/LoadBalancer/headless | DNS/VIP, NodePort local si isolation, IP headless et six GET ; LB observation seulement |
| J2-05 | S100–105, deux Services temporaires et UI | UID/ports/HTTP/DNS, retrait et base inchangée ; gate réseau ouverte |
| J2-06 | S80–85, labels/selector | prédire 3+1, comparer endpoints et labels ; aucun label de Pod géré modifié |
| J2-07 | S106–109, S128–130/S140–143 | choisir stratégie déclarative/contrôleur et déploiement ; pas production réelle |
| J2-08 | S107/S110, Job calcul fini | Complete, code0, résultat exact ; calcul borné, pas benchmark intensif/exactly-once |
| J2-09 | S110–114/S115–118 | create YAML et distinction spec/status ; ne pas réappliquer fichier J1 |
| J2-10 | S108–109/S111–114 | RS autonome puis DS 1 par nœud éligible, propriétaires UID, retrait |
| J2-11 | S112/S117 | scale RS 1→3 avec précondition/UID, Ready et placement ; pas HPA |
| J2-12 | S120–127 | Fluentd collectors/receiver, deux marqueurs source/central sur nœuds distincts ou PARTIAL ; pas stockage durable |
| J2-13 | S128–132/S134–135 | Deployment et RS, stratégie 25%→1/0, template/readiness ; pas garantie zéro coupure |
| J2-14 | S133–136 | update 1.0→1.1, trafic pendant fenêtre si couverture, INFO/ORDER/logs ; mesure échantillonnée |
| J2-15 | S137–139 | rollback vers révision réelle, template v1.0 et résultat métier ; pas restauration des données |
| J2-16 | S140–147 | blue/green puis deux versions, patch selector, 30 réponses, retour/cleanup ; pas poids configuré ni bascule métier réelle |
| J2-17 | S148–158 | Git R1/R2 SHA, Argo auto-sync et drift acceptée/retour, UID/endpoints/ordre ; pas nouveau push/branche suivie testé dans ce TP |
## Corrections et continuité
1. [OBSERVED] C04b édition S74 a cassé le pin c62c342f81d921df38350999dda21dd4a2d93d77 des 21 générateurs J2/J3. Restauration exacte du blob à teaching/assets/j1-pm-06/build.py, variante C04b blob 22444b864863f0c3e3eca0594f71484a5984d4d8 préservée dans build-c04b.py ; BLOCK_INDEX et storyboard pointent vers variante pour livraison. 21 pins et chemins par lecture source concordent ; pas exécution/génération nouvelle. Ne pas changer base immuable.
2. S78/S161 contrôle kubeconfig existant/non symlink puis guard avant appels réseau. S82–84 UID du Pod avant logs/exec. S90 create --save-config refuse collision, UID CM comparé avant apply B ; UID Secret/probe relevés sans valeur, avant retrait vérifier identité et références restantes. Contrôles non atomiques ; VM exclusive. S112 --current-replicas=1 et UID du RS autonome. S90/S112 sources visuelles adaptées (commande courte S112 illustrative).
3. [Gate réseau](C04C_NETWORK_GATE.md) : preuve fournisseur et locale exigée, pas de route/port mapping/pare-feu modifié. S101–103 si non prouvée, pas de création/probe des deux Services, car cleanup nominal exige les deux. S104 observe LB existant seulement ; S105 si aucune création, fermeture A, garde et métier ; si une création, retour ciblé UID. LB non créé/non testé : limite J2-04. 
4. S120 envoi Digiforma à 13h, reprise 13h30, administration mesurée à part. Fluentd hostPath /var/log/pods readOnly et root ; globs limitent collecte configurée, non droits de lecture. Données fictives, VM exclusive, pas de preuve TLS/HA/durabilité. Structure complète exigée en J2 fin/J3, transport deux nœuds prouvé séparément ; installation omise/partielle bloque passage nominal. 
5. Rolling : LOGDIR privé, STOP mktemp, contrôle identité B avant C, 90s trafic vs attente 120s ; vérifier timestamps et couverture réelle, 0 erreur échantillonnée ≠ disponibilité continue. S144/S147 conserver RELEASE_SESSION distincte ; CANARY_PARTIAL même si exit0. 
6. GitOps : SESSION séparée, STOP sur mktemp/clone/collision, aucun write/push ; images locales ≠ Git offline, HTTPS VM et repo-server requis. AppProject n'est pas frontière d'isolation ; installation cluster-wide. R1/R2 épinglés, comparaison concept branche vs SHA ; preuve historique ADV-03d de push distincte. Ne pas ajouter exercice push sans accord et dépôt isolé. S153 deux attentes 180s : risque important pour créneau 5 min ; mesurer, arbitrer PREP/CLASS en C05, pas d'installation cachée.
7. S161/J3 : état nominal 1 Catalogue/3 Commandes v1.0, deux Services ClusterIP, config effective initiale, aucun temporaire, tunnel fermé ; GitOps R2 deux Commandes v1.0 et Service, Argo 7 Ready, Fluentd 3 collectors et receiver1. SESSION baseline.json/ids.json originale, pas de recréation. Le check J3 appelle exactement day-end/check.sh (read-only) ; installation logging absente ou état Argo non conforme => STOP avant stockage. Un marqueur structurel ne valide pas les preuves historiques transport/HTTP/selfHeal. Après pause/nuit, changement d'UID possible : diagnostiquer, pas de baseline neuve.
8. [Fiche commandes](../day-02/COMMANDS_J2_FR.md) : explications et sécurité ; chemins exacts dans les TP. 
## Écarts et priorités à mesurer/arbitrer
- P0 : snapshot fournisseur et isolation non confirmés ; cache C03 installation et import des 13 images futures non rejoués. Pas d'intervention VM.
- P1 : HPA C04b hors pack et non testé ; LB observation ; GitOps branche/push non réalisé par stagiaires ; Fluentd réel et transport à mesurer. Syllabus n'impose pas explicitement un nouveau push par stagiaire (matrice), ne pas le présenter comme réalisé.
- P1 : temps réels et PREP : ConfigMap 3 rollouts + UID, 25 min Job/RS/DS, 20 min Fluentd avec 2 waits120s, 45 min update/rollback avec 2 fenêtres90s, 20 min releases avec plusieurs probes/cleanup, 35 min Argo avec 2 waits180s + sync. Les limites d'attente ne sont pas durées mesurées. Si dépassement, modifier plan après replay et arbitrage, pas supprimer garde. 
- P1 : S90/S112/S119/S120 modifiés dans code source, aucun nouveau rendu, les rendus historiques restent distincts ; S61/64/67/74 C04b aussi ouverts. Contrôler toutes les slides en export final et PowerPoint Windows/file://, aucun gate formateur présumé.
- P2 : évaluation formative par compétence, 3 inscrits confirmés/max4 ; pas résultats individuels dans Git. Aucun cockpit ou pack final à cette étape.
NEXT C04d : J3 S163–S248, 10 blocs, 12 rubriques, Grafana unifié encore ouvert, maintien J2 state, puis synthèse C04e. Aucun fichier labs, C03 ZIP ou TIMETABLE modifié. 
