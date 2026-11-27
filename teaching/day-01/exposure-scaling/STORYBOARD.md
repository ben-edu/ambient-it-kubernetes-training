# J1-PM-05 — Service, exposition et passage à l'échelle
[DRAFT 27/11/2026] 15:55–16:35, 14 min théorie / 26 min TP prévues ; J1-14/15. Entrée PM04 : 1 Catalogue, 1 Commandes v1.0 Ready, Service commandes fonctionnel, aucun Service catalogue, cluster et Docker AM conservés.
| Slide | Temps | Objectif / conduite | Contrôle |
|---|---|---|---|
| S62 | 15:55–16:00 | Service stable, selector, EndpointSlice, deux destinations illustratives | IP Pod ≠ ClusterIP |
| S63 | 16:00–16:05 | Schéma navigateur dans VM → loopback → API → Pod sélectionné | Pas de publication ni preuve de load balancing Catalogue |
| S64 | 16:05–16:09 | Avant 1 / après 3 Commandes, même Service et Catalogue | Scale manuel, pas HPA, comptes non garantis |
| S65 | 16:09–16:14 | TP : lire et appliquer manifeste catalogue, observer Services | ClusterIP, selector, 8080→8080, endpoints |
| S66 | 16:14–16:21 | TP : ouvrir tunnel local, navigateur Ubuntu, 2 claviers | Réponse réelle et instance, garder terminal A |
| S67 | 16:21–16:27 | TP : vérifier départ 1/1, scale 3, observer Pods et NODE | Catalogue 1/1, Commandes 3/3 |
| S68 | 16:27–16:35 | TP : 30 POST espacés, vérifier endpoints et compter réponses | 30 HTTP200, noms et comptes y compris zéro ; distribution à constater |
[Script FR](SCRIPT_FR.md) · [Guide FA](GUIDE_FA.md) · [TP](TP_FR.md) · [Correction](CORRECTION_FR.md) · [PREP](PREP_LAB.md).
Visuels [générateur natif](../../assets/j1-pm-05/build.py), schémas et UI stylisée, pas captures. S68 historique deuxième essai ENV01 (9/12/9, anonymisation A/B/C) à commenter après mesure réelle ; premier essai 30/0/0 explicitement conservé au script. Ne pas assimiler nœuds logiques et machines indépendantes. [Preuves K3D-03/04](../../../tests/K3D_ENV01.md), [fichiers lab](../../../labs/day-01/exposure/README.md), [Service](https://kubernetes.io/docs/concepts/services-networking/service/), [EndpointSlice](https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/), [port-forward](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/). Modèle officiel SRC-03 non appliqué, parcours exact DaaS non testé.
