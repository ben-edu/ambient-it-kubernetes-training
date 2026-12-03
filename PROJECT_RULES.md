# PROJECT_RULES — contrat de travail humain / assistant

## Décision formateur — 03/12/2026 : parcours CLASS court, ressources à deux niveaux
Pour chaque demi-journée, réduire les commandes apprenant à celles qui enseignent la notion ou produisent l'effet/observation indispensable. Éviter arguments redondants, filtres/formatages complexes, inspections répétées et formulaires de relevé de fin de séquence (statuts, champs de saisie, export de notes). Questions orales et observations utiles restent. Préserver les gardes indispensables, contraintes de sécurité, versions, état initial et préconditions de mutation ; ne pas simplifier en supprimant une protection. Déplacer les diagnostics, commandes longues d'inspection et contrôles complémentaires vers le conducteur privé ; conserver explications FR/FA, corrections et procédures détaillées, en distinguant clairement parcours principal et compléments non obligatoires. Le formateur choisit le rythme et les démonstrations, les durées restent indicatives. Ne jamais présenter une deuxième mutation comme une étape à rejouer. Toute alternative de test doit être indiquée comme alternative, pas comme doublon. Le parcours CLASS principal des deux guides doit être identique ; pas de PREP, secrets ou corrigés chez l'apprenant. Appliquer J1-AM V2 puis J1-PM V2 et J2/J3 après retour du formateur. Voir [journal V2](teaching/consolidation/C05C_J1_AM_V2_2026-12-03.md).

## Décision applicable dès le 24/11/2026
[STRATEGY](docs/pedagogy/STRATEGY.md) et [VISUAL_DESIGN_SYSTEM](docs/pedagogy/VISUAL_DESIGN_SYSTEM.md) obligatoires : CloudShop fil rouge, unité demi-journée ; J1-AM trois thèmes théoriques visuels puis cinq thèmes Docker intégrés, pas de terminal avant TP hors contrôle accès. Cycles courts à l'intérieur des TP et autres séquences, non un TP par notion. Six ressources distinctes obligatoires, storyboard, échantillon visuel validé, contrôle de chaque slide rendue. Cette décision prime les formulations antérieures incompatibles sans modifier le syllabus.

## Exigence impérative de conception détaillée — décision du formateur du 24/11/2026
Un extrait de deux lignes, une phrase illustrative ou le texte de la slide ne constitue jamais un script oral complet. Les explications courtes pendant les essais sont des notes provisoires, non des ressources livrables. Pour chaque demi-journée, concevoir chaque séquence et chaque slide dans l'ordre réel de classe, avec IDs canoniques et temps prévus (puis mesurés en répétition).
- Préparation du formateur en persan : compréhension du mécanisme, prérequis, pourquoi/quoi/comment, limites, interprétation des sorties, erreurs fréquentes et réponses aux questions.
- Script oral français intégral, naturel, de niveau linguistique accessible au formateur : introduction, explication progressive, exemples concrets, transitions, questions exactes, réponses attendues et reformulations. Pas de résumé elliptique à compléter au dernier moment ; contenu proportionné au temps et au rôle de chaque slide.
- Mise en scène synchronisée : ce qui est dit, montré, dessiné, révélé, cliqué ou exécuté, avec identifiants des slides et visuels, actions du formateur et des apprenants distinctes, pauses, prédictions et vérifications.
- Démonstrations/TP : état initial, commandes essentielles exactes et options expliquées, commandes PREP et validation séparées, résultats attendus et constatés distingués, erreurs/dépannage, plan B, critères de réussite et correction séparée.
- Double gate indépendant : validation technique réelle du lab ET capacité du formateur à expliquer et conduire chaque séquence en français lors d'une répétition. Aucun support final accepté sur la base d'un test technique seul ; aucun script validé parce qu'une courte phrase figure dans le chat. Relecture et approbation explicites du formateur. Les six ressources, le syllabus et le timing canonique restent obligatoires.

## Source of truth et provenance
1. **GitHub privé est le référentiel de travail**. Les chats sont des interfaces, pas des archives fiables. Chaque décision durable va dans un fichier.
2. **Sources officielles externes restent les références contractuelles** ; le dépôt contient une interprétation/traçabilité et peut nécessiter une relecture des pièces originales. Ne pas modifier le programme contractuel.
3. Chaque affirmation étiquetée : `[SOURCE]`, `[OBSERVED]`, `[PROPOSAL]`, `[OPEN]` ou `[DECISION]` avec date si utile.
4. Ne jamais confondre le programme **Kubernetes (3 jours)** avec **Kubernetes Avancé**, **Docker** ou **Prometheus & Grafana** (formations distinctes).
5. Une vérification documentaire n'est pas un test technique.

## Conception pédagogique vivante — décision du formateur du 23/11/2026
- **Dès la première minute**, le cours est conçu avec script oral français, objectifs de chaque demi-journée, activités pratiques et suivi du temps ; la révision technique du formateur et les essais réels **font partie du même cycle de conception**, pas de deux projets successifs.
- La **révision itérative est normale** : revenir sur les horaires, le script et les TP après toute mesure/erreur, sans déclarer une version « figée » prématurément.
- La référence opérationnelle est `teaching/COURSE_RUNBOOK.md` ; la source canonique des horaires/IDs est `teaching/TIMETABLE.json` (vérifier via `python3 tools/check_timetable.py`).
- Commencer par **un seul concept familier** et une explication courte, sans supposer une connaissance de code ou d'outils annexes. Employer un schéma ou une observation guidée simple ; **les commandes viennent seulement lorsqu'elles servent le concept**. Ne jamais introduire un script massif ou des dépendances nouvelles comme premier contact. Pas d'exercice autonome avant une démonstration compréhensible. Mesurer le temps réel lorsque le TP technique commence, puis réviser les fiches et tests GitHub.
- Distinguer **préparation technique avant session** (ex. convertir la VM K3s test en Docker/k3d) des **séquences pédagogiques du cours**. Le programme officiel commence par microservices/12-factor, puis conteneurs, puis création de cluster.
- Les scripts de classe et durées sont marqués **provisoires jusqu'à répétition** ; les 44 thèmes officiels restent tous traçables et aucune durée réelle n'est inventée.
- Le ratio 60 % pratique / 40 % théorie est mentionné par le programme officiel comme **objectif global**, pas un modèle figé de 126/84 minutes par demi-journée. Le confort d'apprentissage et la couverture réelle des rubriques dans les 21 h pilotent les ajustements ; distinguer manipulation participante et démonstration passive.

## Exécution micro-étape par micro-étape
1. Définir objectif mesurable, commande exacte, machine ciblée et conséquence attendue.
2. **D'abord lecture seule** et identification de l'état initial.
3. Prendre un snapshot/backup validé avant changement qui risque de dégrader le lab.
4. Indiquer explicitement si la commande **écrit/installe/supprime/redémarre**, et son retour arrière. Obtenir accord pour les changements risqués.
5. Donner des **commandes exactes et les critères de succès** ; pas d'instruction vague du type « configure Kubernetes ».
6. Attendre les sorties de l'utilisateur ; **ne jamais simuler leur exécution** ni déclarer « testé » sans preuve.
7. En cas d'erreur : constater, diagnostiquer, corriger, re-tester, consigner.
8. Fermer la micro-étape dans test log + HANDOFF, puis passer à la suivante.

## Architecture et pédagogie
- Respecter **toutes** les rubriques de l'annexe Ambient IT du 08/09/2026.
- Distinction transparente entre **TP apprenant**, **démo guidée**, **notion expliquée** : imposer un objectif observable et un exercice concret aux éléments prioritaires.
- Cible de **60 % pratique** sur les 21 heures.
- Cours = cycles courts explication/manipulation/observation/diagnostic.
- Produire ensemble : guide instructeur, support apprenant, corrigé, scripts reproductibles, questions de validation.
- Choisir composants uniquement si une compétence du programme en dépend : Jenkins/Harbor/HAProxy hors sujet par défaut.
- Ne jamais présenter réplication de Pods sur un seul hôte comme haute disponibilité de l'infrastructure ; StatefulSet seul n'est pas réplication PostgreSQL.

## Sécurité et confidentialité
- La prod est séparée et intouchable par défaut.
- Ne jamais écrire de token K3s, kubeconfig privé, clé SSH, login de stagiaire, RIB, contrat confidentiel brut, URL de signature DocuSign ou noms privés dans Git.
- Ne pas ouvrir publiquement port 6443, SSH, Harbor ou outils admin sans conception réseau et validation explicite.
- Ne pas exposer d'identifiants en output ; les masquer dans les preuves.
- Tester namespaces/RBAC/quota si multi-tenant, sans supposer qu'un namespace seul isole tout.
- Pas d'actions directes sur le lab sans sorties/accord de l'utilisateur ; les outils GitHub ne prouvent pas l'état du lab.

## Gestion de changement
- Mise à jour minimale des fichiers concernés, sans duplication des mêmes faits partout.
- Après chaque écriture : relire dans GitHub, vérifier les liens et l'état HANDOFF.
- ADR dans `docs/decisions/` avant toute décision structurante (VM vs Proxmox, outil multi-nœud, exposition réseau).
- Statut de lab uniquement : NOT STARTED, PREPARED, EXECUTED_FAIL, EXECUTED_PASS, REVALIDATION_REQUIRED.
- Une preuve doit citer date, système, versions, commande, extraits expurgés et résultat.

## Communication
- Français professionnel, court et précis pour Ambient IT.
- Explications d'accompagnement à l'utilisateur en persan clair ; éviter de mélanger sans structure le texte de droite à gauche et les noms techniques.
- Ne pas envoyer d'email ni signer de contrat sans confirmation explicite.
- Les dates/promesses externes doivent être conservatrices, vérifiées et ancrées dans un test.

## Livraison approuvée le 24/11/2026
Appliquer [DELIVERY_ARCHITECTURE](docs/pedagogy/DELIVERY_ARCHITECTURE.md) : trois packs séparés + ZIP formateur complet, PPTX par jour, HTML hors ligne et PDF, sources Git, IDs stables, exports cohérents, séparation physique des corrigés et secrets. Ne pas déclarer cockpit ou exports prêts avant tests. La validation finale reste distincte de l'accord sur l'architecture.

## Correction du langage visuel — 24/11/2026
[DECISION] Le formateur refuse S01–S08 v0.1 et exige des illustrations/symboles compréhensibles directement, non des listes ou rectangles textuels. Appliquer VISUAL_DESIGN_SYSTEM v0.2, gate de revue visuelle avant nouvelle séquence ; ne pas confondre changement de couleur avec changement de composition. Conserver le script complet, la fidélité technique et la séparation théorie/TP.


[DECISION formateur — 27/11/2026] Rejet de la qualité graphique des maquettes S35–S39 initiales et des longues commandes CLI avec arguments sur les slides. Le formateur approuve explicitement la direction visuelle du nouvel exemple image « Pourquoi Kubernetes ? » (illustrations reconnaissables, serveurs, conteneurs, opérateur, états souhaité/réel, flux, hiérarchie typographique). Cette approbation concerne la direction artistique, non l'exactitude de l'image ni l'ensemble des supports. Ne pas utiliser l'image raster comme slide finale : recomposer en éléments éditables autant que possible, conserver le modèle officiel SRC-03 après inspection. Corriger le nombre incohérent d'instances dans l'exemple avant/après, conserver la même topologie ou expliciter le changement ; dire que Kubernetes cherche à rapprocher l'état réel de l'état souhaité sous conditions, sans garantir réparation ou placement sur trois nodes. Une idée dominante par slide, pas de grille de texte systématique. CLASS : privilégier commandes courtes et progressives (ex. docker ps ; éviter --format et filtres longs sans objectif pédagogique), expliquer chaque option indispensable. Mettre les commandes de sécurité/configuration longues dans des fichiers de lab documentés ou fiches de référence, sans masquer les concepts que les stagiaires doivent maîtriser. PREP distinct de CLASS. Réviser S35–S39 et synchroniser storyboard, script FR, guide FA, TP et correction avant J1-PM-02 ; appliquer rétroactivement la règle lors de la consolidation J1-AM et à toutes les séquences suivantes. Aucun changement de VM, aucun PASS nouveau. Gate de revue visuelle et répétition maintenu.
