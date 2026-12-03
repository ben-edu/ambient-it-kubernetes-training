# C05c — livraison de relecture J1-AM — 03/12/2026

[DECISION formateur] Continuer J1-AM sans anciens fichiers téléchargés, même structure que J1-PM : support éditable PPTX et PDF, cahier TP apprenant HTML, conducteur privé HTML. SSH et accès final apprenants différés jusqu'à confirmation fournisseur. Pas d'envoi automatique.

## Sources et modifications
[OBSERVED] Générateur original teaching/assets/j1-am-c04a/build.py lu via GitHub puis reconstitué localement octet pour octet : Git blob 0854007a16fea762aa3070ebfebcbea1cdc16ffe, SHA256 5a156b8e85b12d7eab0613b871d41d04063dc03b630f02ae17251feff5cb52cf. Exécution locale réelle : 34 diapositives et 34 SVG. C03 local SHA256 b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa. Lecture C04a, stratégie/design, TIMETABLE, six scripts FR, trois repères et trois TP, cinq corrections, COMMANDS_AM_FR, README morning et scripts C03. Aucun code lab exécuté.
- S19 : navigateur dans Ubuntu, pas de promesse tunnel SSH.
- S24 : préciser que seul Catalogue publie un port sur *ce réseau*, le monolithe reste actif hors bridge.
- S30 : registre local du laboratoire, sans présumer accès des VM apprenants.
- S34 : expliciter conservation du lab et transition vers orchestration.
Les quatre modifications textuelles sont répercutées dans une variante du générateur teaching/assets/j1-am-c04a/build-c05c.py (blob c2923b10dc3fe475d80d055f1fef2963c9666d2f). Original et TIMETABLE conservés. Le PPTX exporté est issu du générateur original, puis des quatre substitutions textuelles et de métadonnées de relecture. 
- Guides : scripts FR reformulés par slide, gestes, corrections et synthèses FA par bloc, commandes du canon adaptées en étapes distinctes. Les Dockerfiles exacts C03 sont inclus comme référence non exécutable. SSH différé ; garde avant mutation, lecture inspect ciblée sans Config.Env, distinction NON BUILD/NON PULL, login client dédié, logout et contrôle sans afficher valeurs. PREP privée actualisée selon observations C05b (aucun cluster, registre déjà actif, cache 19, 130 fichiers, probe PREP avec cache et cibles CLASS libres). Pas de création/verify catalogue vide sur registre déjà préparé. Aucun PASS CLASS.

## Contrôles effectués
- 34/34 slides PPTX et 34/34 pages PDF (LibreOffice), 1698 formes natives, ratio 16:9, IDs S01–S34 en ordre, CRC valide, aucune notesSlide/commentaire/relation externe par slide. Six planches contact inspectées, pas de débordement manifeste. Contrôle visuel sur planches, pas revue PowerPoint Windows.
- HTML apprenant : 34 sections, 64 blocs (62 commandes et 2 blocs URL non exécutables), 27 images intégrées. HTML privé : 34 sections, 67 blocs (3 contrôles PREP supplémentaires), 34 images. Liens internes, IDs, séparation des audiences et JS syntaxe vérifiés. Bash -n sur 62 blocs CLASS, aucune exécution réelle. Stockage local, copie et navigation prévus mais pas testés sur Windows/file://. Le conducteur est une adaptation de relecture, pas un script validé en répétition.
- 210 min planifiées 79T/131P, pas mesurées. Première partie théorique jusqu'à S17 (premier TP 10:09). J1-PM déjà livré pour relecture ; total J1 74/248, reste J2/J3 174 slides. Pas de modification des statuts syllabus, cache, lab, VM ou QCM.

## Artefacts remis dans chat (pas d'upload binaire dans GitHub)
| Fichier | Octets | SHA256 |
|---|---:|---|
| AmbientIT_J1_Matin_Support.pptx | 133619 | dd60c80f003f3129dd2ef25f432db304eebb91920cd6aa1d9a3bcf1b0fffe385 |
| AmbientIT_J1_Matin_Support.pdf | 574377 | fd45596e6823583fc64b3e656a32be76fea8bf373cef2ee0467ac20de6835544 |
| AmbientIT_J1_Matin_Cahier_TP_Apprenant.html | 2352395 | e5dfbfbd4df8e6d048ad99bb71c9803edc0efce892a9cc6a3fe6593d6b25032d |
| AmbientIT_J1_Matin_Conducteur_Formateur_PRIVE.html | 2996123 | 9bc2956818db6edb536eb57326a83968d84e2cc17412a2e471275c2388c5cbb3 |

NEXT unique : consolider J2-AM S75–S124 (vérifier plages canoniques dans plan/INDEX avant assemblage), puis J2-PM, J3-AM/PM depuis les exports du formateur ou sources exactes. Fusionner par jour pour envoi, vérifier audience et 248 IDs ; obtenir accord formateur avant tout courriel. QCM déjà envoyé. Accès SSH après confirmation fournisseur. C06 répétition, mesures réelles, HPA/Grafana/LB/version et Windows/file:// restent ouverts.