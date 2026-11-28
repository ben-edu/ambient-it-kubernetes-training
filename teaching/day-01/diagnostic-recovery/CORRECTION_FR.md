# Correction privée formateur — J1-PM-06
[DRAFT] 16:35–17:00. Aucun résultat DaaS de ce parcours exact. Utiliser uniquement le journal réel du stagiaire ; ne pas donner les réponses avant observation.

## Réponses / preuves attendues
- S69 : le Deployment garde spec.replicas=3 ; le nombre Ready/Available peut diminuer transitoirement. Supprimer un Pod n'est pas changer la consigne.
- S70 : le contrôleur ReplicaSet demande la création du remplacement via API ; Scheduler attribue le nœud, kubelet/runtime exécutent, readiness conditionne l'éligibilité. Le Deployment gère le ReplicaSet. Aucun placement garanti, aucune correction du code ni preuve HA.
- S71 : 1/1 Catalogue, 3/3 Commandes ; deux Services ClusterIP ; exactement trois destinations Commandes prêtes non terminating. Les noms/UID et nœuds sont réels et propres à chaque VM.
- S72 : garde correcte, un seul delete normal après confirmation, ancien nom/UID absent, deux survivants inchangés, un nouvel UID et nom, Deployment/RS/Services identiques ; Catalogue même UID/nœud/IP et restartCount. CLASS_RECOVERY_OBJECTS_PASS ne valide que les objets. Mesurer la durée suppression + rollout + attente contrôles/endpoints, pas indisponibilité.
- S73 : check-order.sh affiche ORDER_HTTP=200 avec total_cents=5000, order_version=1.0, order_instance appartenant aux trois Pods actuels ; produits=3, DNS/health internes. Vérifier navigateur séparément (Clavier × 2, 50,00 €, instance réelle actuelle). UI non testée si navigateur indisponible ; absence de réponse ne se transforme pas en succès.
- S74 : image = artefact, conteneur = instance d'exécution, Pod = unité Kubernetes, ReplicaSet = nombre de Pods, Service = point d'accès stable pendant sa vie. Débrief : l'essai ne mesure aucune disponibilité continue pendant le delete.

## Historique réel, à utiliser en plan B
ENV-01 le 26/11, K3D-05 : commandes-f6f9f8774-gpr6b supprimé normalement, commandes-f6f9f8774-7cmsq Ready sur agent-1 (IP 10.42.3.6), 2bpmq et 4jff9 conservés, Catalogue s6njg conservé, 3 endpoints Ready, POST 200 P01 x2 total5000 v1.0 via 2bpmq. Durée delete + rollout 32.092 s ; aucune mesure pendant suppression. [Journal](../../../tests/K3D_ENV01.md). Ne jamais copier ces noms dans le TP actuel ni présenter la maquette comme capture.

## Diagnostic (lecture seule)
| Symptôme | Vérification / conduite |
|---|---|
| Guard ou précondition échoue | contrôler current-context, cluster-info, get deployments,pods,svc ; STOP avant suppression |
| Pod n'est pas propriétaire du RS attendu | kubectl describe pod NOM_REEL -n cloudshop ; ne choisir aucune autre cible sans résolution |
| Nouveau Pod Pending / non Ready | get pods -o wide, describe pod NOUVEAU_NOM, get events -n cloudshop --sort-by=.lastTimestamp ; examiner image, scheduling, readiness, ressources |
| Endpoints non prêts / ancien encore présent | get endpointslices -n cloudshop -o yaml ; vérifier readiness et absence terminating ; attendre de façon bornée, pas de mutation supplémentaire |
| API interne échoue | kubectl logs deploy/catalogue -n cloudshop ; logs du Pod Commandes réel ; vérifier Service, endpoint et événements ; ne pas faire de deuxième delete |
| Navigateur échoue seul | terminal A, adresse Ubuntu, éventuellement réouverture du tunnel avec open-shop.sh après vérification ; aucune exposition publique |
| Temps dépassé | présenter K3D-05 historique, noter PARTIAL/FAIL et revalidation ; conserver preuves et environnement |
Les commandes de diagnostic ne modifient pas les objets. Ne pas utiliser force, prune, delete namespace, reset ou scale pour faire disparaître un symptôme. Pas de rollback de données dans ce TP stateless ; le retour cible est la convergence normale. Si échec, suspendre J2 sur l'environnement concerné jusqu'au diagnostic encadré ; plan B démonstration historique, pas de PASS apprenant.

## Grille d'acceptation et relevé
- Technique objet : avant conforme, cible unique, identité nouvelle, survivants/Service inchangés, trois endpoints prêts.
- Technique métier : test interne réellement valide avec instance courante, UI distincte.
- Pédagogique : l'apprenant explique consigne/réconciliation, retrouve la preuve, explicite les limites. Évaluation de la maîtrise FR du formateur et gestion du temps lors de répétition.
- Relevé à compléter : date/VM/version/commit, noms/UID avant-après, heure, durées par étape, erreurs, output expurgé, HTTP et UI, résultat par critère (PASS/PARTIAL/FAIL), action de correction. Ne pas inventer de résultat ou pic de ressources. Pas de PASS global si un critère manque. Garder l'état J2-AM : Catalogue 1, Commandes 3, 2 Services, cluster intact.

[C04b] Clôture S74 : arrêter seulement port-forward A au premier plan par Ctrl+C ; vérifier port 18083 libre avec ss, sinon identifier le listener, ne rien tuer. B, kubeconfig, quatre Pods Ready (1/3), deux Services et conteneurs AM conservés. Comparer les preuves de placement réel et métier indépendamment du marker d'objets. PREP import_future C03 séparée, pas d'HPA dans le namespace cloudshop.
