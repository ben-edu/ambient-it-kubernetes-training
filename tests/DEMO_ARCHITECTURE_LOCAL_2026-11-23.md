# J1-AM-02 — test technique local du code de démonstration

**Date de préparation : 2026-11-23**
**Statut : [OBSERVED LOCAL ASSISTANT TEST], pas EXECUTED_PASS sur ENV-01.**
Source du code livré : [`demo.py`](../teaching/day-01/demo-architecture/demo.py), script de cours [`J1-AM-02`](../teaching/day-01/01_MONOLITHE_MICROSERVICES.md).

## Périmètre réel du test
Le modèle a créé un script Python de démonstration utilisant exclusivement la bibliothèque standard, puis **exécuté dans un environnement local isolé distinct de la VM ENV-01** :
- compilation syntaxique par `python3 -m py_compile` : pas d'erreur ;
- `start-monolith` puis `observe-monolith` ;
- `start-microservices` puis `observe-microservices` ;
- `stop-catalogue` puis nouvelle observation ;
- `stop-monolith` puis nouvelle observation ;
- `cleanup`.
La version déposée dans GitHub reflète ce protocole et ce comportement ; exécution **encore à reprendre** sur ENV-01 avec les fichiers du dépôt.

## Sorties observées localement (résumé)
```text
monolith: DÉMARRÉ
GET /catalogue (18080) -> 200 {"items": ["formation", "coaching"]}
GET /reservations (18080) -> 200 {"reference": "R-001", "item": "formation"}
catalogue: DÉMARRÉ
reservations: DÉMARRÉ
GET /catalogue (18081) -> 200 {"items": ["formation", "coaching"]}
GET /health (18082) -> 200 {"process": "reservations", "alive": true}
GET /reservations (18082) -> 200 {"reference": "R-001", "item": "formation"}
catalogue: ARRÊT demandé
GET /catalogue (18081) -> unreachable (connection refused)
GET /health (18082) -> 200 {"process": "reservations", "alive": true}
GET /reservations (18082) -> 503 {"error": "service catalogue indisponible"}
monolith: ARRÊT demandé
GET /catalogue (18080) -> unreachable (connection refused)
GET /reservations (18080) -> unreachable (connection refused)
cleanup: les processus restants ont reçu une demande d'arrêt
```

## Ce qui est et n'est pas prouvé
- [OBSERVED LOCAL] Les deux architectures ont pu être simulées ; une panne du catalogue laisse le processus Réservations actif mais perturbe l'opération qui dépend du Catalogue.
- [OPEN] Debian 12 de l'instructeur : présence Python3, liberté des ports 18080–18082, fichier téléchargé dans la VM, comportement réseau et durée réelle **non vérifiés**.
- [OPEN] Aucune répétition avec 4 stagiaires ; aucun chronométrage, aucun QCM, aucun cluster créé, aucun Docker utilisé dans cette séquence.
- [IMPORTANT] Ce démonstrateur est volontairement limité et n'illustre **pas** la séparation des hôtes physiques, l'authentification, la haute disponibilité ou la persistance.

## Vérification nécessaire sur ENV-01
Après mise à disposition du fichier de cours (le dépôt GitHub étant privé), depuis son dossier :
```bash
python3 --version
python3 -m py_compile demo.py
python3 demo.py start-monolith
python3 demo.py observe-monolith
python3 demo.py start-microservices
python3 demo.py observe-microservices
python3 demo.py stop-catalogue
python3 demo.py observe-microservices
python3 demo.py cleanup
```
Aucun statut EXECUTED_PASS avant réception et analyse de ces sorties de la VM du formateur.
