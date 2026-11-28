# J1-PM-06 — Diagnostic, auto-réparation et bilan J1
[DRAFT 28/11/2026] 16:35–17:00, 10 min théorie / 15 min TP prévues ; J1-12/13/15. Continuation stricte de PM05 : 1 Catalogue, 3 Commandes v1.0, deux Services ClusterIP, cluster cloudshop-k8s 3 nœuds logiques, conteneurs Docker AM conservés. Tunnel A conservé si fonctionnel, terminal B pour TP.
| Slide | Temps | Objectif / conduite | Contrôle observable |
|---|---|---|---|
| S69 | 16:35–16:39 (4 T) | Avant / suppression / convergence : 3→2→3 possible, A/B/C→A/D/C, même consigne Deployment | prédire ce qui change et ce qui reste |
| S70 | 16:39–16:43 (4 T) | Deployment et ReplicaSet, API, scheduler, kubelet/runtime, readiness ; relations de contrôle, pas messages directs | identifier ReplicaSet comme contrôleur de remplacement |
| S71 | 16:43–16:47 (4 P) | lire contexte, Deployments, Pods, Services/endpoints ; choisir un nom réel | 3/3 et 1/1, relever noms/nœuds |
| S72 | 16:47–16:54 (7 P) | une suppression normale via script gardé, comparaison avant/après, attente bornée | ancien UID absent, nouveau UID/nom, deux survivants et Catalogue conservés |
| S73 | 16:54–16:58 (4 P) | contrôle endpoints, test métier interne et navigateur | 3 endpoints prêts, HTTP200, 5000 centimes, version 1.0 et instance courante ; UI réelle séparée |
| S74 | 16:58–17:00 (2 T) | bilan image→conteneur→Pod→Service→réplicas ; transition J2 | expliquer consigne/état, fermer tunnel A local, conserver environnement |
Visuels natifs originaux : [générateur S69–S74](../../assets/j1-pm-06/build-c04b.py), couleur Catalogue bleue, Commandes vert pétrole, cible supprimée rouge ; noms A/B/C/D et boutique stylisée explicitement illustratifs. Pas de capture fabriquée. Modèle officiel SRC-03 non appliqué à ce brouillon. Script oral FR et guide FA synchronisés.
[Script](SCRIPT_FR.md) · [Guide](GUIDE_FA.md) · [TP](TP_FR.md) · [Correction](CORRECTION_FR.md) · [PREP](PREP_LAB.md) · [Lab](../../../labs/day-01/recovery/README.md).
[Preuve K3D-05](../../../tests/K3D_ENV01.md) : ENV-01, 26/11, gpr6b→7cmsq, deux survivants, Catalogue inchangé, 3 endpoints et POST 200 ; delete+rollout 32.092 s, pas durée d'indisponibilité. Nouveau parcours CLASS PREPARED uniquement. Pas de panne de nœud, HA physique, HPA ni garantie zéro interruption. Le support doit être joué avec le vrai résultat du stagiaire et non les noms illustratifs.
Sources conceptuelles : https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/ ; https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ ; https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ ; https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/ .

[C04b] S74 : fermer seulement port-forward A, état cluster préservé ; import futur C03 PREP à arbitrer. Les preuves historiques ne sont pas une preuve de réussite du jour, les paroles de bilan restent conditionnelles.

[C04c] Le candidat C04b S74 est dans build-c04b.py ; build.py reste la base historique immuable épinglée des générateurs suivants. Ne pas confondre les deux exports ; rendu C04b ouvert.
