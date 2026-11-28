# J1-PM-02 — Créer son cluster Kubernetes
[DRAFT 27/11/2026] 13:50–14:35, 15 min théorie / 30 min TP participant. J1-09 (local/k3d exécuté en répétition à venir ; datacenter/cloud conceptuels S38), J1-10 introduit. Aucune exécution actuelle.
| ID | Horaire | Message / action | Visuel / critère |
|---|---|---|---|
| J1-PM-02-S40 | 13:50–13:55 | Kubernetes = système ; K3s = distribution ; k3d = outil d'environnement local | Trois objets illustrés, flux k3d→K3s ; différencier kubectl. |
| J1-PM-02-S41 | 13:55–14:00 | Une VM, trois nodes K3s conteneurisés | Frontières VM/Docker/cluster, 1 server + 2 agents + serverlb (hors nodes), conteneurs du matin à côté. |
| J1-PM-02-S42 | 14:00–14:05 | Lire la configuration avant de créer | Extrait exact metadata/servers/agents, image et API locale en annotations ; fichier intégral dans TP. |
| J1-PM-02-S43 | 14:05–14:15 | Préflight puis créer avec --config | Terminal commande courte + étapes représentées, observer Docker avant/après, noter temps réel. |
| J1-PM-02-S44 | 14:15–14:23 | Connecter le client au bon cluster | Client, kubeconfig (adresse + confiance + identité), serverlb, API ; secrets jamais affichés. |
| J1-PM-02-S45 | 14:23–14:30 | Trois nodes Ready, roles et limites | Tableau d'extrait historique K3D-01a, correspondance server/agents, commande simple. |
| J1-PM-02-S46 | 14:30–14:35 | Vérifier kube-system avant déploiement | Icônes DNS, stockage, métriques, Traefik ; Completed normal pour Jobs. |
[Script FR](SCRIPT_FR.md) · [Guide FA](GUIDE_FA.md) · [TP](TP_FR.md) · [Corrigé](CORRECTION_FR.md) · [PREP](PREP_LAB.md).
Fichiers lab : [cluster.yaml](../../../labs/day-01/cluster/cluster.yaml), [preflight](../../../labs/day-01/cluster/preflight.sh). Preuves historiques [K3D-01](../../../tests/K3D_ENV01.md) et [ENV03-04](../../../infrastructure/DAAS_MASTER_PREFLIGHT.md). Fichier YAML conforme aux champs documentés k3d v5.9.0 ; chemin CLASS exact encore non exécuté. Extraits et dessins explicitement historiques/schématiques. Le modèle officiel, le rendu Windows, la répétition et la validation finale restent ouverts.

[DRAFT visuel] [Générateur natif PPTX/SVG/HTML](../../assets/j1-pm-02/build.py), réutilise la base v0.3 épinglée. Exports de travail livrés dans le chat, sept pages 16:9 rendues et inspectées. Pas de modèle officiel appliqué.

[C04b] S43 contrôle retained + preflight avant création ; S44 fichier privé ordinaire et guard avant cluster-info ; S45 compter objets Node et non tous conteneurs Docker ; S46 disponibilité DNS/provisioner et distinction métriques/API. Source visuelle inchangée, contrôle de rendu historique seulement.
