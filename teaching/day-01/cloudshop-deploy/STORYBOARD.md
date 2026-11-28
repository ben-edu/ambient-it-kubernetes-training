# J1-PM-04 — Déployer et explorer CloudShop
[DRAFT 27/11/2026] 15:05–15:55, 10 min théorie et 40 min TP prévues ; J1-12/13. Continuité J1-PM-03 ; cluster identifié et sain, conteneurs Docker AM conservés. Deux Deployments v1.0, Service commandes interne, aucun Service catalogue avant J1-PM-05. Les schémas sont conceptuels ; placement différent possible.
| ID | Horaire | Objectif / visuel / action | Contrôle |
|---|---|---|---|
| S54 | 15:05–15:10 | Même application : images du moteur Docker vers magasins des trois nodes ; frontière VM/cluster | Image hôte ≠ image node |
| S55 | 15:10–15:15 | Deployment → ReplicaSet → Pod → conteneur ; une instance initiale ; deux objets métier | Qui maintient le nombre ? |
| S56 | 15:15–15:22 | TP : bash import-images.sh ; deux images v1.0, trois destinations, contrôle lock et six refs | CLASS_IMAGES_IMPORTED, aucun Pod créé |
| S57 | 15:22–15:28 | TP : namespace cloudshop, compartiment logique ; vérifier contexte puis créer | namespace présent et vide |
| S58 | 15:28–15:37 | TP : lire manifeste puis apply ; deux Deployments, Service commandes, readiness locale | Objets créés, attendre Ready |
| S59 | 15:37–15:44 | TP : get deployments,rs,pods ; comparer nœuds, describe | deux Pods Ready ; placement réel, noter si même node |
| S60 | 15:44–15:50 | TP : bash check-order.sh ; Catalogue loopback → Service commandes → Pod, commande simulée | DNS + produits + HTTP 200 + total 5000/version1.0 |
| S61 | 15:50–15:55 | TP : logs et exec hostname ; retrouver POST côté services | log métier réel, distinguer exec/logs, garder état |
[Script FR](SCRIPT_FR.md) · [Guide FA](GUIDE_FA.md) · [TP apprenant](TP_FR.md) · [Corrigé](CORRECTION_FR.md) · [PREP](PREP_LAB.md).
Fichiers lab : [import et test](../../../labs/day-01/deploy/README.md), [manifestes initiaux](../../../labs/day-01/kubernetes/cloudshop-initial.yaml). Preuves [K3D-02a/b/c](../../../tests/K3D_ENV01.md), [ENV03-04](../../../infrastructure/DAAS_MASTER_PREFLIGHT.md). Les commandes historiques ont été adaptées en chemin CLASS progressif ; le nouveau chemin n'est pas testé. Pas d'affinité imposée ; si deux Pods cohabitent, ne pas annoncer un placement distinct, poursuivre l'observation au scale J1-PM-05 après analyse. Aucun résultat de classe inventé. Modèle officiel SRC-03 non appliqué.

[C04b] S54 préciser tags class-* vs golden, S56 guard avant requête réseau, S59 compter nœuds distincts Ready, S61 dire journaux (logs), non traces distribuées. La preuve multi-nœud reste indépendante et ouverte si cohabitation. Source visuelle S61 ajustée ; nouveau rendu à contrôler.
