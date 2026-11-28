# J1-AM-06 — registres et consolidation
[DRAFT 24/11/2026] 11:45–12:30, 4 min théorie / 41 min TP et correction active, J1-08/04/05/06/07. Sources : [TIMETABLE](../../TIMETABLE.json), [journal CS-07/09](../../../tests/CLOUDSHOP_ENV01.md), [protocole](../../../labs/cloudshop/README.md). 
| ID | Créneau | Visuel / action |
|---|---|---|
| J1-AM-06-S29 | 11:45–11:49 | Dépôt public, registre privé verrouillé, deux machines ; distinguer distribution et exécution |
| S30 | 11:49–11:56 | Barrière TLS/auth, refus 401 / accès 200 ; TP A |
| S31 | 11:56–12:08 | Image locale → tag qualifié → registre → pull ; TP B |
| S32 | 12:08–12:17 | Tag et digest, couches partagées, cache ; TP C |
| S33 | 12:17–12:27 | Défi autonome : Catalogue et Commandes, retrouver état/versions et commande ; TP D |
| S34 | 12:27–12:30 | Correction active : de la gestion manuelle à l'orchestration, question de transfert |
[Script FR](SCRIPT_FR.md), [guide FA](GUIDE_FA.md), [TP](TP_FR.md), [corrigé](CORRECTION_FR.md), [PREP](PREP_LAB.md). SVG et aperçu à joindre. Les mesures historiques ne sont pas des résultats stagiaires ; aucune promesse de pull froid ni distribution k3d. Pas de création TLS/registry pendant le cours.
[DRAFT] Six SVG originaux et [aperçu HTML autonome](../../assets/j1-am-06/preview.html). Premier rendu PDF inspecté en planche, six SVG et HTML identiques par SHA Git. Rendu final et modèle officiel à contrôler. S34 illustre un besoin, pas une architecture Kubernetes exacte.

[C02] S30 registre préparé par VM après individualisation ; S31 monolithe golden 1.0 (label lab01/1.0 correct) ; S32 Commandes 1.1 est version applicative, tag class-1.1 dans TP, garde distant/local ; S34 retained avant PM. Les maquettes ne présentent pas de référence CLI contradictoire. Revue visuelle C04 ouverte.
