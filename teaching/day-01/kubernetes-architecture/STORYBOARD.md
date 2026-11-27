# J1-PM-03 — Architecture et cycle d'une requête
[DRAFT 27/11/2026] 14:35–15:05, 20 min théorie / 10 min TP. J1-10, J1-11. Conserver cluster J1-PM-02 et conteneurs Docker AM. Aucun workload CloudShop créé.
| Slide | Horaire | Objectif / conduite | Contrôle |
|---|---|---|---|
| S47 | 14:35–14:39 | Plan de contrôle vs Node, API au centre, Controller Manager et Scheduler | Qui décide du placement ? |
| S48 | 14:39–14:43 | État des objets, etcd classique, SQLite via Kine attendu dans K3s mono-server | Datastore cluster ≠ DB métier ; backend réel à confirmer |
| S49 | 14:43–14:47 | kubelet → CRI → containerd → conteneur dans Pod ; réseau distinct | Qui démarre effectivement le conteneur ? |
| S50 | 14:47–14:51 | kubectl get nodes : TLS, identité, autorisation, lecture, réponse | Aucun scheduling demandé |
| S51 | 14:51–14:55 | Exemple conceptuel apply d'un Deployment ; identité/droits/admission, persistance, réconciliation asynchrone via API | Accepté ≠ Ready |
| S52 | 14:55–15:00 | TP : version API et droit list nodes | Réponses réelles, pas de secrets |
| S53 | 15:00–15:05 | TP : runtime et placement CoreDNS | Relier la colonne NODE à get nodes |
[Script FR](SCRIPT_FR.md) · [Guide FA](GUIDE_FA.md) · [TP](TP_FR.md) · [Correction](CORRECTION_FR.md) · [PREP](PREP_LAB.md).
Visuels originaux éditables : [générateur](../../assets/j1-pm-03/build.py). S47 deux nodes illustratifs, pas une topologie complète du lab ; S41 précise les trois réels. S51 app.yaml est un nom conceptuel, pas un fichier à exécuter. Modèle officiel SRC-03 non appliqué.
Références : https://kubernetes.io/docs/concepts/architecture/ ; https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/ ; https://docs.k3s.io/architecture ; https://docs.k3s.io/datastore ; https://docs.k3s.io/ ; [K3D-01](../../../tests/K3D_ENV01.md). Aucune mesure ou validation nouvelle.
