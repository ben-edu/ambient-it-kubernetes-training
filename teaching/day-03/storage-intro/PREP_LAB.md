# PREP / CLASS — J3-AM-01
[DRAFT 28/11/2026] PREPARED ; aucune VM modifiée.
## PREP
Distribuer labs/day-03/storage-intro/{check.sh,check.py,README.md} sous ~/cloudshop-lab. Dépendances du check J2 (day-02/day-end, configuration, gitops, releases, logging, day-01/exposure/recovery, Python3+PyYAML). SESSION GitOps privée réelle baseline.json/ids.json et notes conservées. Pas de pull, import ou installation nouveaux dans cette séquence. Ne pas recréer une baseline après redémarrage. Snapshot/restauration fournisseur en attente selon HANDOFF.
## CLASS
S163 émargement, rappel et objectifs ; S164 prédictions ; S165 gate J2 puis lecture SC/PV/PVC/provisioner et ressources VM ; aucun PVC/StatefulSet créé. Attendu local-path default, rancher.io/local-path, WaitForFirstConsumer, Delete, absence PV/PVC et namespaces stockage/DB ; contrôle structurel seulement. STOP sur écarts, temps ou ressources insuffisantes ; garder preuves.
## Gates
Bash -n, compile Python, six cas synthétiques validate, trois slides natives, trois SVG XML, rendu PDF vérifié. Aucun API/VM/état réel, durée5 min ni preuve de stockage. Rejouer contrôle de reprise J2→J3, latence des lectures, oral, SRC-03/Windows/file:// et packs. [Journal](../../../tests/J3_AM01_LOCAL_2026-11-28.md).

[C04c] Le gate J2 day-end impose Argo/R2, baseline originale SESSION, Fluentd conforme (DS3/receiver1/CM/Service) et absence temporaires. Si un TP J2 a été omis ou structure non conforme, STOP avant stockage. Une collecte transport PARTIAL avec structure conforme ne vaut pas PASS J2-12 ; l'état structurel et les preuves fonctionnelles sont distincts. Aucune nouvelle baseline ni assouplissement de script. Conserver preuves de reprise nocturne.

[C04d] Contrôler en PREP image helper réelle du provisioner (pas de tag supposé) et son availability dans les stores nécessaires, sans afficher autres Secrets ni modifier ConfigMap local-path. DockerRootDir doit être accessible au compte autorisé pour mesure ; sinon STOP, pas de chmod. Distinguer ressources VM unique et nodes logiques. Session et comparaison UID strictes, durée cumulée à mesurer.
