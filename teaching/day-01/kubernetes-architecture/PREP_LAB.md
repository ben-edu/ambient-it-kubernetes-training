# PREP / CLASS — J1-PM-03
[DRAFT] Aucun nouveau manifeste ni script requis : réutiliser cluster.yaml, préflight et kubeconfig privé créés à J1-PM-02. Aucun changement de VM actuel. Snapshot fournisseur confirmé avant répétition intégrale.
## PREP
Lire preuves K3D-01a/b et ENV03-04. Vérifier la documentation de l'architecture Kubernetes, de l'admission et du datastore K3s. Avec le fichier cluster.yaml (1 server, aucun autre datastore déclaré), SQLite via Kine est attendu par défaut ; confirmer en répétition configuration et backend effectif, sans lire DB ni exposer secrets. Ne pas installer etcd pour le cours. Vérifier que les deux commandes S52 répondent avec l'identité apprenant et que -o wide donne les colonnes attendues. Pas de preuve de ce nouveau parcours à ce jour.
## CLASS
Entrée : 3 nodes Ready, contexte et endpoint vérifiés, composants système nécessaires disponibles. Réutiliser le terminal dédié. Activité en lecture/contrôle de droit, aucun workload ajouté, aucun accès prod, pas de réinitialisation. Si la session change, reprendre S44 avant commandes. Pas d'affichage credentials. Sortie : même état, observations enregistrées et compréhension des rôles. Le bloc suivant importe les images et déploie CloudShop ; pas de déploiement ici.
## Références
https://kubernetes.io/docs/concepts/architecture/
https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/
https://docs.k3s.io/architecture
https://docs.k3s.io/datastore
https://docs.k3s.io/
[TP précédent](../cluster/TP_FR.md), [preuves](../../../tests/K3D_ENV01.md).

[C04b] Ne pas exécuter cluster-info avant garde du fichier dédié et contrôle local de l'endpoint ; vérifier refus en cas de mauvais contexte lors de répétition. Fiche commandes [COMMANDS_PM_FR](../COMMANDS_PM_FR.md). Pas de nouvelle validation.
