# Essais avancés et capacité — ENV-01
[PREPARED 26/11/2026] K3D-05 terminé ; garder cloudshop (Catalogue 1, Commandes 3) et cluster existant. [Stratégie](TEST_STRATEGY.md), [J2](../labs/day-02/PLAN.md), [J3](../labs/day-03/PLAN.md), [sizing](../docs/architecture/RESOURCE_SIZING.md). Préférence infrastructure corrigée le 25/11 : pool Proxmox délégué si disponible, sinon cinq VM ; quota proposé non benchmarké, aucune confirmation fournisseur. [Rectificatif](../docs/architecture/PROXMOX_DELEGATED_POOL_2026-11-25.md).

## ADV-00 — préconditions ciblées avant charges avancées (NEXT)
Lecture seule sur ENV-01, vérifier StorageClass/PVC, namespaces, métriques et Helm éventuel ; actualiser mesure hôte avant essai. Ne pas utiliser ENV-02 non auditée ni prod. Demander confirmation du point de retour actuel (backup antérieur déclaré, restauration non testée ; snapshot avant essais lourds si disponible, ne pas créer sans périmètre confirmé). Les capacités allocatable des nœuds logiques se rapportent au même hôte, pas une somme de ressources indépendantes. 
```bash
(
  export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
  kubectl get storageclass
  kubectl get pvc -A
  kubectl get namespaces
  kubectl get nodes -o custom-columns='NAME:.metadata.name,CPU:.status.allocatable.cpu,MEMORY:.status.allocatable.memory'
  kubectl top nodes
  command -v helm && helm version --short
  free -h
  df -h /
  vmstat 1 3
)
```
Si Helm absent, noter seulement, pas d'installation automatique. Si API/metrics ou ressources problématiques, diagnostic ciblé. Aucune mutation. 
## Ordre proposé des essais nouveaux
1. Stockage dynamique et base répliquée (PVC, StatefulSet, réplication réellement observée), mesurer avant/pendant/après ; ne pas assimiler local-path à stockage distribué. 
2. GitOps Argo CD isolé, flux Git→sync et version applicative ; ne pas présumer la cible d'ENV-02.
3. Journalisation et observabilité : Fluentd, Prometheus, Grafana, OpenTelemetry Operator + trace réelle, versions et dépendances vérifiées avant installation. Éviter deux piles de logs redondantes. 
4. Mesures cumulées et par phase, pics échantillonnés, coût images/stockage, reset. Installer progressivement, contrôler pression hôte, capacité et rollback ; ne pas cumuler charges lourdes sur 2 vCPU/7.8Gi sans contrôle. Protocole de mesure et manifests spécifiques à préparer après ADV-00, pas de PASS anticipé. Pas de sizing final ni preuve 4 stagiaires simultanés.
