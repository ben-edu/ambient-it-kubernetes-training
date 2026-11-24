# Critères d'acceptation — labs et session

## Complétude du syllabus
- Chaque ID dans `SYLLABUS_COVERAGE.md` doit avoir au moins une activité concrète et un emplacement support.
- Les exemples **conceptuels** ne remplacent pas les travaux pratiques explicitement demandés dans l'annexe.
- Les activités à forte complexité sont chronométrées, et le chemin de secours doit garder la finalité pédagogique.

## Qualité technique
- Départ depuis environnement nettoyé ou snapshot connu et documenté.
- Exécution sans accès prod, sans secret réel, sous droits correspondant au stagiaire.
- Preuves observables : deployments Ready, endpoints testables, réplicas vérifiés, PVC écrite puis relue, métrique visible, logs retrouvés, synchronisation GitOps vérifiée.
- Pour le multi-node : prouver visibilité de plusieurs nodes et placement des pods ; ne pas parler de véritable HA si tous sont sur le même hyperviseur.
- Pour « BD distribuée » : distinguer StatefulSet, stockage persistant, réplication applicative, failover ; ne jamais confondre ces éléments.
- Le prototype comprend contrôle de consommation CPU/RAM/disque, temps de pull images et temps de réinitialisation.

## Qualité pédagogique
- Prévoir points de contrôle fréquents, bonus pour avancés, correction collective et aide aux débutants.
- Respecter 21h, 60/40 au total et horaire 9h-12h30 / 13h30-17h.
- QCM final 5 questions / 4 choix / une bonne réponse (si aucun fourni).
- Les supports sont lisibles, basés sur le modèle de l'organisme, avec démos et commandes testées.
- Un guide participant (pas de commandes dangereuses sans avertissement) et un corrigé formateur distincts.

## Gate ressources
- Exigence VM Ambient IT = **ressources testées**, pas chiffres pris d'une recommandation générique.
- Confirmations attendues : nombre VM, CPU, RAM, disk, sudo, SSH, réseau sortant, réseau inter-VM et isolation, snapshots/réinstallation, machine formateur, droits de création de clusters.
- Scénario de panne réseau et restauration prêt.

## Critère de clôture
Seulement quand les tests PASS documentés, supports finalisés, accès prestataire et participants vérifiés, rôle Digiforma clarifié, informations prérequis transmises et date confirmée.

## Gate supplémentaire approuvé 24/11/2026
- Les six ressources de [STRATEGY](../pedagogy/STRATEGY.md) sont présentes, indexées et cohérentes par demi-journée : PPTX, script oral avec IDs slides, guide pédagogique, TP apprenant, corrigé séparé, environnement reproductible.
- [VISUAL_DESIGN_SYSTEM](../pedagogy/VISUAL_DESIGN_SYSTEM.md) appliqué en théorie et TP ; échantillon approuvé avant production en série ; inspection de chaque slide rendue et des guides, provenance/licences, contraste, exactitude et cohérence, aucune fausse capture.
- Formateur approuve explicitement la version finale après répétition ; la production d'un fichier ne suffit pas.

## Gate de maîtrise du formateur — décision 24/11/2026
Indépendant du gate technique : vérifier couverture du script oral français complet par slide/séquence, explications persanes, actions et visuels synchronisés, commandes utiles expliquées, interactions, réponses attendues, correction, plan B, transitions et temps. Répétition du déroulé par le formateur et approbation explicite ; des phrases isolées ou des sorties de commandes ne suffisent pas. Pas de validation présumée. Voir PROJECT_RULES.md.

## Gate de livraison — décision 24/11/2026
Appliquer les tests de [DELIVERY_ARCHITECTURE](../pedagogy/DELIVERY_ARCHITECTURE.md) : HTML offline file://, séparation physique des packs, cohérence des IDs, ZIP et manifest, ouverture et rendu des exports, test poste cible. Tous ouverts.

## Gate visuel renforcé — 24/11/2026
S01–S08 v0.1 rejetées. Exiger objets reconnaissables, image dominante utile, relation lisible sans paragraphe, texte limité à labels/titre, cohérence avec preuve et script ; inspection du rendu, puis validation explicite de l'échantillon v0.2 avant J1-AM-03. Le modèle officiel reste à inspecter. Pas de validation présumée.

[DECISION 24/11] Accord global de poursuite S01–S08 v0.2.1 après consultation, réserve esthétique explicite ; gate de production finale et modèle officiel restent ouverts. Ne pas imposer nouvel arrêt pour la même revue, mais maintenir contrôle visuel de chaque livraison.
