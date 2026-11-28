# Correction privée — J2-AM-02
[DRAFT] Ne pas projeter comme résultats de classe des noms ou sorties historiques. Le parcours DaaS exact est PREPARED.
## Attendus pédagogiques et techniques
- S79 : phase Pending/Running/Succeeded/Failed/Unknown ; STATUS affiché par kubectl n'est pas toujours la phase. Running 0/1 est possible ; READY compte ici les conteneurs prêts. La readiness HTTP /health:8080 du manifeste initial n'est ni une livenessProbe ni une preuve métier. Condition Ready du Pod à distinguer du compteur, notamment avec readiness gates (absentes ici).
- S80/S81 : app=commandes sélectionne 3 Pods, app=catalogue 1, dans cloudshop conforme. --show-labels affiche ; -l filtre ; un label n'est pas unique et peut être utilisé par un contrôleur ou Service. Les noms réels et labels additionnels sont à relever ; aucun label n'est changé. Les flèches sont des relations de sélection.
- S82 : le même Pod de Commandes est ciblé par la variable POD ; get préalable confirme nom/label/Ready. Controlled By = ReplicaSet commandes correspondant, image attendue docker.io/library/cloudshop-commandes:1.0, State Running, Ready True, restart count à constater, Events éventuellement absents. Nœud, IP et nom non prédéterminés. Un redémarrage peut être légitime mais doit être noté.
- S83 : la sortie correspond aux logs du conteneur choisi, au plus 5 lignes. Le [code](../../../labs/cloudshop/app/http_common.py) imprime JSON pour les réponses et startup, mais toutes les lignes n'ont pas nécessairement les mêmes champs. Si GET /health 200 est observé, cela prouve cette réponse historique seulement. POST /internal/orders est la route Commandes si elle apparaît ; ne pas l'imposer aux dernières lignes. duration_ms = temps applicatif, pas temps client complet.
- S84 : exec lance cat dans le conteneur, -- sépare arguments, 1.0 attendu d'après [Dockerfile](../../../labs/cloudshop/Dockerfile.commandes) et manifeste. Vérifier la vraie sortie. Aucun fichier modifié ; aucune preuve de disponibilité métier. Pas de shell interactif.
- S85 : selector app=commandes, trois IP attendues dans les EndpointSlices de commandes, comparer targetRef/name, addresses, ready true, terminating absent/false ; port 8080 du manifeste. Le Service ne sélectionne pas par nom de Pod. Un label correspondant seul n'établit pas Ready ni succès HTTP. Deployment 1/1 et 3/3, deux Services ClusterIP restent conformes ; noter toute divergence. 
## Diagnostic ciblé
| Symptôme | Conduite sans mutation |
|---|---|
| Guard KO / namespace inattendu | contrôler session et kubeconfig privé existant, current-context, cluster-info ; aucun autre cluster |
| Sélection différente de 3/1 | get deployments/pods --show-labels (commandes séparées), describe du Pod concerné, constater labels/contrôleurs ; pas de label/scale/delete |
| POD vide ou nom obsolète | echo "$POD" puis relire liste réelle ; demander aide avant de choisir de nouveau, aucune cible implicite |
| Pod Pending/non prêt | describe, get events -n cloudshop --sort-by=.lastTimestamp ; examiner image, scheduling, readiness |
| logs vide/erreur | contrôler identité et état ; vérifier événement, redémarrage, sortie disponible ; --previous uniquement avec formateur si ancien conteneur existe ; pas de log inventé |
| exec échoue | vérifier nom et conteneur, image et état, cat et fichier attendu ; pas d'installation ni modification |
| endpoint non prêt / incomplet | comparer selector, labels et conditions YAML ; attendre/diagnostiquer avec formateur, aucune édition de selector |
| Temps dépassé | présenter schéma ou preuve historique identifiée et noter TP incomplet ; ne pas compter comme résultat du stagiaire |
## Critères et preuve
Relever date/VM/commit, noms/nœuds, prédiction/résultat des selectors, describe, logs expurgés, version lue, IP/conditions, état final, durée et incidents. Une absence de log réel n'est pas une preuve de lecture interprétée ; noter PARTIAL selon critère. K3D-02/05 [historiques](../../../tests/K3D_ENV01.md) soutiennent l'état et la récupération de J1, pas ce déroulé précis. Les logs/exec ne prouvent pas la disponibilité métier. Critères indépendants : sélection exacte, diagnostic et interprétation, lecture version, correspondance endpoints, état préservé, compréhension orale ; aucun PASS nouveau avant répétition.

[C04c] UID de S82 attendu identique avant S83/S84 ; si objet remplacé, comparaison non contrôlée, noter PARTIAL et ne pas lire un Pod différent sans nouvel exercice explicite. Aucun label géré modifié.
