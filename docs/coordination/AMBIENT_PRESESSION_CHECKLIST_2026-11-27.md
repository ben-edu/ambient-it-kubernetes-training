# Ambient IT — checklist Aurélia pour session Kubernetes du 7 au 9 décembre 2026

**État du 27/11/2026. Source** : email Aurélia GOOLJAR du 27/11/2026 « Important - pour bien préparer ta session » ; pièces jointes **Guide à destination de nos formateurs - Juillet 2025.pdf** (9 p.), **Ambient_IT_Template_2025.pptx** (61 slides) et **evaluation_qcm-de-validation-des-acquis-kubernetes (5).pdf** (1 p.), consultées via Gmail. Lien public template en ligne https://slides.com/adapteach/ambient-it-template également consulté. Note privée au formateur, **aucun secret ni nom de participant**.

## Digiforma — constat utilisateur à consigner
- [USER-OBSERVED, 27/11/2026] Dans l'espace formateur, **seulement deux participants visibles**, alors que Matthias avait annoncé **4 inscrits** le 23/11. L'écart doit être vérifié par Ambient IT, sans conclure que les deux autres ont été désinscrits.
- [USER-OBSERVED, 27/11/2026] Pour ces deux lignes aucun résultat de questionnaire/test n'apparaît ; **Progress Test = « — »**. Interpréter comme **aucune progression/résultat visible à cette date**, pas comme une preuve du comportement individuel (ouverture/absence d'ouverture).
- [ACTION AVANT COURS] Demander à Aurélia de vérifier les effectifs de Digiforma et **relancer les questionnaires de positionnement**. L'enseignant calibrera l'enseignement selon profils si des réponses arrivent ; sinon tour de table initial.

## Vérification rapide des 10 points du mail
| Point | Objet exact | Résultat actuel / décision |
|---|---|---|
| 0 | Guide formateur + premières 4 slides du modèle Ambient IT | **Consultés**. Guide juillet 2025 : accueil 15 min avant ; tour de table ; alternance démonstration/TP ; premier TP vers 1 h ; 20 min minimum fin de cours pour évaluations ; 30–50 slides/jour et fond clair recommandés, non contractuels. Première slides PPTX : titre, présentation organisme, présentation formateur, tour de table / attentes. L'usage du template **n'est pas obligatoire**. |
| 1 | Envoyer slides pour simple relecture | **EN COURS** ; communiquer par mail **semaine du 30/11 au 06/12**, aucune livraison effectuée dans cette action |
| 2 | Pré-requis techniques, restriction poste des entreprises | **EN COURS** : Ubuntu DaaS mise à disposition par Pascal et clonage envisagé ; confirmer accès stagiaires, navigation/SSH et état final VM avant instructions |
| 3 | Répondre à tous au mail « Organisation & Prérequis d'installation » envoyé 6 jours avant | **À FAIRE** vers 01/12 ; ne pas inventer un email d'organisation qui n'est pas encore apparu ; donner la méthode DaaS finale plutôt que demander Docker local si VM hébergée |
| 4 | Mode dégradé : DaaS ou AnyDesk, risques quota Docker Hub IP mutualisée | **NOTÉ** ; DaaS déjà obtenu, clones non encore confirmés ; envisager préchargement d'images et possibilité de support |
| 5 | Incohérences éventuelles programme/objectifs | **SURVEILLANCE** : alignement au programme contractuel à maintenir ; aucun changement de programme demandé |
| 6 | QCM de fin de formation à valider ou remplacer, avec réponses | **ANALYSÉ** : QCM joint 5 questions très fondamentales sur container vs VM, rôle Kubernetes, Pod, kubectl et kubectl create ; pas représentatif de l'ensemble des thèmes 3 jours. [Nouvelle proposition 12 questions et corrigé](../../teaching/evaluation/QCM_KUBERNETES_PROPOSITION_2026-11-27.md) créée, **à approuver par formateur puis transmettre semaine prochaine** |
| 7 | Satisfaction à remplir à chaud | **PENDANT CLASSE** : questionnaire envoyé automatiquement le **09/12 à 16h**, réserver du temps avant 17h |
| 8 | Émargement Digiforma | **PENDANT CLASSE** : emails automatiques 9h et 13h les 7, 8 et 9 décembre ; faire signer chaque demi-journée |
| 9 | Digiforma : positionnement, QCM, satisfaction | **VÉRIFIÉ PARTIELLEMENT** ; seulement deux noms et aucun résultat visible au 27/11 ; demander vérification / relance |
| support | Incident >5 min | **PENDANT CLASSE** : appeler Ambient IT **01 48 10 09 46** |

## QCM d'origine — appréciation limitée au contenu observé
Le document original est un **QCM à 5 questions**, une seule réponse par question, sur les fondements Kubernetes. La commande `kubectl create` apparaissant dans Q5 est très large pour « créer un déploiement » : une formulation précise du type `kubectl create deployment <nom> --image=...` serait plus rigoureuse. Aucun corrigé explicite visible dans ce PDF. Le formateur doit **valider ou remplacer** officiellement l'évaluation : recommandé QCM complémentaire plus représentatif, pas nécessairement un audit de 44 sous-rubriques.

## Points à demander à Aurélia dans l'email de réponse
- Remercier, signaler la consultation du guide et des premières slides du template.
- Annoncer envoi des slides semaine prochaine, sans affirmer qu'ils sont complets.
- Confirmer coordination avec Pascal/DaaS, prérequis communiqués dans le fil « Organisation & Prérequis » quand accès/VM clones confirmés.
- Mentionner **deux participants seulement visibles dans Digiforma et tiret de progression pour chacun au 27/11**, demander contrôle des inscriptions et une relance.
- Dire QCM original reçu/revu, **proposition de QCM élargi en préparation** (ou joindre le corrigé si validé) et retour la semaine prochaine.
- Confirmer avoir noté émargements 09h/13h, QCM + satisfaction 16h dernier jour, support >5 min ; cohérence programme respectée.
- Ne pas déclarer QCM approuvé, VM clonées, slides envoyées, ou questionnaires remplis tant que non constatés.

## Sources
- Original email et pièces jointes Gmail de l'utilisateur, message du 27/11 09:01 CET.
- [QCM de remplacement v0.1](../../teaching/evaluation/QCM_KUBERNETES_PROPOSITION_2026-11-27.md).
- [État DaaS](../architecture/AMBIENT_DAAS_BASE_VM_2026-11-26.md).
- [Programme / couverture](../requirements/SYLLABUS_COVERAGE.md).

## Réponse d'Aurélia reçue après le retour du formateur (27/11/2026)
- [SOURCE — message reproduit par l'utilisateur] Aurélia confirme **3 inscrits confirmés pour le moment** (et non 4), et précise avoir **relancé la personne qui n'avait pas encore répondu au questionnaire de positionnement**.
- [USER-OBSERVED antérieurement] Le formateur voyait **2 participants dans Digiforma** et des tirets « — » pour Progress Test. Les raisons exactes de l'écart de visibilité restent [OPEN] ; ne pas supposer que le troisième apparaîtra automatiquement.
- [SOURCE] Elle attend toujours **le support de présentation et le QCM la semaine suivante** : du 30/11/2026 au 06/12/2026. Aucune autre demande d'action immédiate dans ce message.
- [DECISION PROPOSÉE] **Aucune réponse supplémentaire nécessaire** à ce simple accusé de réception ; se concentrer sur support et QCM, puis réexaminer Digiforma après la relance.
- [IMPACT CAPACITY] DaaS : nombre actuellement confirmé = **3 stagiaires**, mais garder la capacité prévue de **4 postes stagiaires + 1 poste formateur** en cas de quatrième inscription / pour respecter l'accord de provisionnement. Ne pas supprimer une VM de secours sans coordination avec Pascal.

## Point de situation au 02/12/2026 — nouvelles preuves Gmail + gates

- [PROVIDER CONFIRMED, courriel du 01/12 à 16h56 CET] Pascal YU : « J'ai effectué un snapshot de ta VM (158). Tu peux donc poursuivre tes tests. » **Snapshot réalisé pour la VM dont le numéro est 158**. L'identifiant exact du snapshot, l'état invité au moment du snapshot et **une restauration réussie ne sont pas prouvés**. Garder la gate restauration active. Ne pas appeler cela « snapshot n° 158 ».
- [USER SENT, 27/11 à 15h39 CET] Le formateur a demandé à Pascal de faire un snapshot **mais d'attendre avant les clones**, puis de permettre une répétition complète J1–J3, la restauration et finalement le clonage sur feu vert explicite. Les validations de rehearsal complet, de la restauration et de l'indépendance des clones ne sont pas documentées au 02/12.
- [EMAIL OBSERVED, 01/12 à 11h49 CET] Ambient IT a envoyé le fil **« [Classe Virtuelle] Organisation & Prérequis d’installation : Kubernetes - Du 07/12 au 09/12 - Interentreprises »** aux **trois participants**, avec copie au formateur. Il donne 07–09/12, 09h–12h30 et 13h30–17h, connexion visio 08h45 le premier jour et 15 min avant reprise PM, DaaS depuis navigateur, **accès individuels à préciser**, émargements. Le lien et les informations nominatives ne doivent pas être recopiés dans le dépôt public ni les livrables stagiaires sans besoin.
- [NEXT AVANT COURS, PRIORITÉ] Répondre **à tous** à ce fil comme demandé par Aurélia, préciser que les TP sont sur DaaS et que les comptes individuels seront transmis par Ambient IT ; indiquer navigateur, accès réseau, son/micro, **ne pas imposer Docker en local**. Ne pas communiquer les identifiants partagés du formateur.
- [NEXT AVANT COURS, PRIORITÉ] Envoyer le support de cours pour simple relecture et QCM validé/corrigé (ou le QCM original explicitement validé) à Aurélia, **attendus semaine 30/11–06/12**. Aucun envoi de ces livrables vérifié dans les mails examinés au 02/12 ; le RUNBOOK indique export/révision/QA non terminés à sa dernière édition.
- [RECOMMANDATION DE MAIL PASCAL — NON ENVOYÉE] Le remercier du snapshot **de la VM 158**, réserver **quatre VM indépendantes stagiaires** même si trois inscrits seulement à date, et **une VM formateur**. Demander la procédure de restauration/rollback, accès DaaS individuels, individualisation comptes/réseau/SSH, et **ne donner feu vert définitif de clonage qu'après validation de l'image propre**. Prévoir un test d'ouverture de chaque session avant le 07/12.
- [EN CLASSE] Arrivée visio 08h45 ; émargements automatiques à 09h et 13h ; à 16h mercredi 09/12, QCM Digiforma puis satisfaction, réserve de 20 min avant 17h ; appui support si incident >5min.


## Confirmation utilisateur — QCM envoyé le 02/12/2026
- [USER-CONFIRMED] Le formateur a **envoyé à Aurélia** l'email de transmission du QCM Kubernetes **8 questions** avec les **deux pièces jointes CORRIGE.pdf et CORRIGE.docx**. La version APPRENANT n'était pas nécessaire comme pièce jointe. Ceci est une déclaration utilisateur, non une vérification d'intégration dans Digiforma.
- [NEXT PRIORITÉ ADMINISTRATIVE] **Préparer et transmettre les supports de présentation** à Aurélia pour simple relecture avant le 07/12. Au dernier audit du RUNBOOK, 248 slides/33 blocs existent au niveau sources, mais exports finaux, contrôles visuels, liens et séparation apprenant/formateur ne sont pas validés. **Ne pas envoyer des sources privées ni affirmer que le deck est prêt**.
- [Déjà envoyé, déclaration utilisateur] Email à Pascal autorisant le clonage de 4 postes stagiaires en conservant la VM formateur ; reply-all des prérequis DaaS envoyé aux participants. État de clonage effectif non confirmé.
