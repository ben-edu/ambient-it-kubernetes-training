# C04b — revue pédagogique J1-PM (28/11/2026)
[REVIEWED_DRAFT] Base f58be1ef989cdcbf1530f5a29c5422419fcf330a. Pas de nouveau PASS. Six blocs, S35–S74, 40 IDs ; 7 rubriques J1-09..15. 210 min = 84 théorie et 126 pratique prévues. Jour 1 entier 420 min = 163T/257P (38,81%/61,19%), non mesurées. TIMETABLE inchangé ; QCM, pauses, PREP et délais réels à arbitrer. C04a source exacte récupérée et versionnée (voir audit précédent).
## Couverture documentaire
| ID | Support / activité | Critère observable et limite |
|---|---|---|
| J1-09 | S38–46, lire YAML et créer cluster local k3d ; datacenter/cloud conceptuels | guard puis 3 objets Node Ready, endpoint local, état AM conservé ; pas création cloud/datacenter réelle |
| J1-10 | S40–49, S53, S70 | identifier control plane, scheduler, contrôleurs, kubelet/CRI/containerd, réseau ; relier Node et runtime ; SQLite attendu, backend non observé |
| J1-11 | S50–53 + S58 | get vs apply, identité/droit/admission/persistance/réconciliation ; /version et can-i ; accepté ≠ Ready |
| J1-12 | S54–59, S67, S71–73 | 2 images × 3 stores, Pods Ready et ≥2 nœuds logiques réellement utilisés ; cohabitation possible, pas HA physique |
| J1-13 | S59–61, S71–73 | get/describe/logs/exec et DNS/HTTP/total/version ; preuve d'objets ≠ preuve métier |
| J1-14 | S62–66 | Service/EndpointSlices, navigateur Ubuntu loopback et commande réelle ; port-forward ≠ publication publique ou équilibrage |
| J1-15 | S64, S67–74 | scale manuel 1→3, 30 POST/compteurs, remplacement d'un Pod sans changement de consigne ; HPA objectif transverse distinct, ouvert |
15/15 rubriques J1 présentes dans sources. Ni toutes validées techniquement ni pédagogiquement. Les 3 tests de distribution logique, réponses des trois instances et récupération de Pod sont distincts.
## Corrections
- Retained C02 avant preflight de création (quatre images golden plus lock préservé), contrôle fichier privé ordinaire/non symlink et guard destination avant cluster-info. Guards et manifestes C03 non modifiés. Si redirection kubeconfig échoue, fichier vide possible, STOP. API lue avant mutation. 
- S40–46 topologie 1 server/2 agents/1 serverlb et auxiliaires possibles ; compter objets Node, pas conteneurs. Metrics-server visible ≠ API metrics disponible.
- S47–53 datastore K3s mono-server SQLite/Kine attendu, pas preuve backend ; can-i SelfSubjectAccessReview ne change pas rôles ; app.yaml exemple, vrai manifeste S58.
- S54–61 distinguer class-* et golden, nombre distinct de nœuds Ready, logs stdout/stderr ≠ traces OTel ; S61 titre corrigé.
- S62–68 scale précondition --current-replicas=1 (source CLI courte explicitement illustrative), garder namespace et guards, ne pas exécuter deux commandes scale. S64 distinguer HPA/ReplicaSet/Service ; [protocole HPA](C04B_HPA_PROPOSAL.md) candidat et manifeste hors C03. Pas de nouvelle ressource dans CloudShop ; pas de couverture pratique revendiquée. Répartition 30/0/0 puis 9/12/9 historiques ; non garantie. 
- S69–74 parole conditionnelle si TP échoue, fermer seulement tunnel A à fin J1 (ss), garder cluster/1-3/2 Services/AM et kubeconfig ; J2 rappel lecture seule, J2 Services rouvre tunnel. PREP import_future C03 après J1, créneau à mesurer/arbitrer, pas de tâche cachée.
- [Fiche commandes](../day-01/COMMANDS_PM_FR.md) : rôle/options/effets, garde et ordres du TP prioritaires.
## Écarts transversaux
HPA : CloudShop initial sans CPU requests ; Metrics API à vérifier. Proposition isolée 1–3, CPU limitée, charge bornée, retour et cleanup ciblés, aucune exécution. Voir [proposition](C04B_HPA_PROPOSAL.md). LoadBalancer : S104 observe traefik/ServiceLB ; K3s ServiceLB utilise ports hôte disponibles, création non autorisée ; preuve isolation NodePort indépendante, à revoir C04c. Source https://docs.k3s.io/networking/networking-services. 
Version : SRC-01 annonce dernière version stable. Le 28/11 la page officielle https://kubernetes.io/releases/ liste branche 1.37 (1.37.2 publiée 13/10 selon page consultée, calendrier du prochain patch non preuve de publication), et 1.35 encore supportée ; lab v1.35.5-k3s1 verrouillé, ne pas l'appeler dernier stable. Arbitrage avec formateur/organisme et tests avant tout changement ; pas de modification cache/version actuelle. 
Grafana multi-signaux reste ouvert C04d. 
## Rendu et limites
Six générateurs source consultés : en-têtes S35–74, scènes et commandes ciblées. Les rendus antérieurs par bloc sont historiques ; les fichiers PPTX/PDF PM ne sont pas présents localement dans cette session. S61, S64/S67 et S74 modifiés dans sources ; pas de nouveau rendu complet ni test Windows. Nouveau gate visuel ouvert, ne pas prétendre 40 slides fraîchement rendues. C04a générateur exact versionné et original local contrôlé. Pas de revue exhaustive de chaque phrase des 36 documents ni de schéma pixel par pixel ; revue documentaire ciblée, temps et maîtrise FR à répéter. Pas d'exécution de HPA, syntaxe serveur, snapshot, DaaS, lab ou clone ; aucune modification TIMETABLE ou ZIP C03. 
NEXT C04c : J2 (11 blocs), enchaînement réel, sécurité NodePort, LoadBalancer, GitOps et temps, puis J3 et arbitrages. Rendu des quatre slides modifiées et contrôle visuel global restent à effectuer avant livraison finale.
