# J1-PM — dossier de conception (27/11/2026)
[DRAFT] [TIMETABLE](../TIMETABLE.json), [STRATEGY](../../docs/pedagogy/STRATEGY.md), [preuves ENV-01](../../tests/K3D_ENV01.md), [DaaS](../../infrastructure/DAAS_MASTER_PREFLIGHT.md).
| Bloc | Temps prévu | État conception |
|---|---|---|
| J1-PM-01 | 13:30–13:50 | [S35–S39](orchestration/STORYBOARD.md), brouillon |
| J1-PM-02 | 13:50–14:35 | À concevoir |
| J1-PM-03 | 14:35–15:05 | À concevoir |
| J1-PM-04 | 15:05–15:55 | À concevoir |
| J1-PM-05 | 15:55–16:35 | À concevoir |
| J1-PM-06 | 16:35–17:00 | À concevoir |

J1-PM-01 — [DRAFT 27/11/2026] S35–S39 (20 min, 15 théorie + 5 manipulation Docker lecture seule prévue) : storyboard, script FR intégral par slide, guide FA, TP apprenant, correction privée, PREP_LAB ; cinq SVG originaux éditables et aperçu HTML autonome. PDF local 5 pages 16:9 rendu à partir de SVG dont les blobs Git correspondent exactement : S35 410ba93aa249c7fa8f221e15ce44eb6b8f5e75a0, S36 fc73b05b41b50e4c34982a1cc2cec7960dbfd6e7, S37 1a8e71c7df7bfd66865b461e310427cc500d0ebb, S38 82a140aaac945ba3ea9974264086339321d1088f, S39 ee289283a622fc78067f1beebbca694b74afc7d0. Planche de cinq slides inspectée après correction espacement/flèches ; maquettes conceptuelles, pas captures réelles. Visuel final SRC-03, approbation formateur, maîtrise FR, temps réels et replay non validés. Aucune commande exécutée sur VM. J1-PM-01 se termine sur lecture état Docker, pas création cluster. Les IDs J1-09/10 sont introduits, pas entièrement couverts. 230/1260 min de contenu planifié conçu en brouillon (J1-AM 210 + J1-PM 20), pas de durée réelle ni ratio mesuré.

[OPEN consolidation J1-AM→PM] Les fiches historiques du matin attendent ~/cloudshop, build de tags neufs et registre local TLS/auth préconfiguré ; master DaaS actuel contient ~/cloudshop-lab/labs/cloudshop, quatre images préconstruites, zéro conteneur/volume. Adapter les fiches et procédure PREP/CLASS (ne pas écraser tags de référence, préserver but build/pull/registre et auth sans fuite) avant répétition intégrale, sans mutation du master avant confirmation snapshot. Les nodes k3d sont sur une seule VM ; rubrique plusieurs machines J1-12 : limite explicitée, vraie démo multi-VM éventuelle non prouvée, couverture à contrôler. Pas de modification TIMETABLE, aucun nouveau PASS.

[NEXT] J1-PM-02, 13:50–14:35 (45 min), à partir de S40 : création cluster k3d avec 1 server/2 agents, kubeconfig dédié, validation nodes et composants système, préserver conteneurs/images du matin ; produire six ressources sur preuves ENV-01/03. En parallèle attendre confirmation snapshot Pascal ; aucun changement VM ni clone étudiant maintenant.
