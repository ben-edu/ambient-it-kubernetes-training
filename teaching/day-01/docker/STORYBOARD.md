# J1-AM-04 — Docker et containerd / LAB-01
[DRAFT 24/11/2026] 10:00–10:45 ; J1-04/05/06 ; 9 min théorie, 36 min TP guidé/autonome (TIMETABLE inchangé). Sources : [spécification](../../../docs/architecture/CLOUDSHOP_J1_AM_SPEC.md), [journal](../../../tests/CLOUDSHOP_ENV01.md), [protocole](../../../labs/cloudshop/README.md), [Docker overview](https://docs.docker.com/get-started/docker-overview/), [runtimes](https://docs.docker.com/engine/daemon/alternative-runtimes/). Images originales éditables ; aucune fausse capture. 
| Slide | Horaire | Objectif / visuel | Activité |
|---|---|---|---|
| J1-AM-04-S16 | 10:00–10:04 | Terminal → API dockerd → containerd → shim/runtime OCI (runc par défaut) → processus Linux ; noyau partagé | Explication et question |
| S17 | 10:04–10:09 | Registre → image (couches immuables) → deux instances avec couche écrivable distincte | Distinguer pull/run/start ; prédire |
| S18 | 10:09–10:16 | Pull public, image préparée CloudShop, run, mapping loopback | TP A, B |
| S19 | 10:16–10:23 | Navigateur / curl, clavier ×2, 50 €, statut HTTP ; tunnel optionnel | TP C |
| S20 | 10:23–10:35 | Diagnostic : ps, logs, exec, inspect ; objets observés | TP D |
| S21 | 10:35–10:45 | Cycle running → exited → running, même ID ; requête indisponible puis reprise | TP E, correction et transition |
[Script](SCRIPT_FR.md), [guide FA](GUIDE_FA.md), [TP apprenant](TP_FR.md), [corrigé distinct](CORRECTION_FR.md), [préparation lab](PREP_LAB.md), [aperçu](../../assets/j1-am-04/preview.html). Temps non mesurés. Le public pull Python est réellement observé sur ENV-01 ; la distribution CloudShop vers VM neuve reste ouverte, la voie de secours est une image préchargée/chargée et ne constitue pas un pull. CS-02 preuves complémentaires ouvertes : ne pas afficher la panne monolithe comme observée. Ne pas arrêter ENV-01 actif pour la rédaction. 

[DRAFT] Six SVG originaux et aperçu autonome générés ; PDF de revue rendu et planche inspectée, espacement S19 corrigé. Aucun PPTX final, modèle officiel et revue formateur ouverts.

[C02] S18 : am.sh start avant pull/run ; image monolithe locale contrôlée par lock DaaS et non ID ENV-01. Pull public tag mutable, base épinglée distincte. Maquettes restent conceptuelles ; C04 revue visuelle globale.
