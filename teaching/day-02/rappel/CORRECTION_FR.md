# Correction privée — J2-AM-01
[DRAFT] Corriger collectivement, sans projeter de résultats inventés. Le parcours du matin DaaS est PREPARED, non exécuté.
## Réponses aux questions
- S75 : le Deployment définit le nombre de réplicas ; le ReplicaSet maintient les Pods correspondants et demande le remplacement via l'API ; le Service fournit une adresse stable pendant sa vie. Le schéma représente le flux interne seulement.
- S76 : image = artefact, conteneur = instance exécutée, Pod = unité déployable (un ou plusieurs conteneurs étroitement liés, un même nœud, réseau partagé, localhost), VM = machine virtuelle. Deux services indépendamment scalables dans notre scénario ont des Deployments distincts. Le conteneur auxiliaire dessiné est conceptuel.
- S77 : un changement de configuration n'exige pas nécessairement une reconstruction d'image ; les mécanismes seront démontrés en J2-AM-03. Les Secrets ne sont pas automatiquement synonymes de chiffrement au repos.
- S78 : attendu deux Deployments (catalogue 1/1, commandes 3/3), UP-TO-DATE et AVAILABLE cohérents, 4 Pods applicatifs actifs Ready 1/1 chacun, aucun en cours de terminaison, deux Services catalogue/commandes ClusterIP non headless. Les vrais noms, IP, nœuds et restarts sont à relever ; aucun placement imposé ni UID identique garanti depuis la veille. Trois nœuds k3d ≠ trois machines indépendantes. Cette lecture ne prouve pas une réponse HTTP ou l'accès navigateur.
## En cas d'écart : lecture seule
| Symptôme | Conduite |
|---|---|
| Kubeconfig manquant / guard KO | vérifier session Ubuntu DaaS, fichier dédié sans en afficher le contenu, groupe docker effectif, contexte/API ; ne pas changer de cluster |
| API inaccessible | relever erreur ; contrôler k3d cluster list et docker ps sur VM dédiée seulement ; ne pas créer un cluster |
| Réplicas non prêts / Pod Pending | kubectl describe pod NOM_REEL -n cloudshop ; kubectl get events -n cloudshop --sort-by=.lastTimestamp ; examiner scheduling/image/readiness |
| Service absent ou type inattendu | kubectl get svc -n cloudshop ; comparer au relevé J1 et aux manifestes ; aucune correction automatique |
| Temps dépassé | expliquer à partir de K3D-05 historique, noter état incomplet, suspendre toute mutation du parcours suivant jusqu'à résolution encadrée |
Ne pas relancer recovery/delete/scale/apply pour faire disparaître un symptôme. Pas de changement RBAC, réseau ou kubeconfig persistant.
## Preuve et évaluation
Relevé date/VM/commit, noms et nombres, READY/STATUS/restarts, Services, nœuds, temps, écarts, questions orales. Distinguer succès de lecture, état conforme et preuve métier non réalisée. L'historique [K3D-05](../../../tests/K3D_ENV01.md) soutient la réconciliation J1, pas l'état réel au début J2. Critères : 1) garde correcte ; 2) état cible observé ; 3) interprétation Pod/Container/Node/Service ; 4) résultat réel enregistré. Aucun PASS nouveau sans exécution ; pas de pratique fictive en plan B.

[C04c] Aucun nouvel export de credentials, seulement sélection du fichier existant et contrôle non symlink. Vérifier preuve PREP C03 hors de ce TP. Le rappel ne valide ni HPA ni cache futur ni métier.
