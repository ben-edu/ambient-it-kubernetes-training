# TP apprenant — Inventaire avant stockage (S165)
[DRAFT] 09:10–09:15, 5 min prévues. VM dédiée, terminal B. Lecture seule, aucune création/suppression, exec ou test HTTP.
## 1 — Retrouver la session et contrôler (3 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd "$HOME/cloudshop-lab/labs/day-03/storage-intro" && \
  test "${KUBECONFIG:-}" = "$HOME/.cloudshop-kubeconfig" && \
    test -f "$KUBECONFIG" && test ! -L "$KUBECONFIG" && \
    bash "$HOME/cloudshop-lab/labs/day-01/exposure/guard.sh"
```
STOP si garde échoue. Vérifier la SESSION GitOps existante (pas RELEASE_SESSION), sans recréer de dossier :
```bash
printf 'SESSION=%s\n' "$SESSION"
bash check.sh "$SESSION"
```
SESSION est le dossier privé existant de GitOps. Si vide/inconnue, arrêter et retrouver la valeur exacte notée avec le formateur. Ne pas créer une nouvelle session. Un Pod remplacé ou un redémarrage nocturne peut légitimement faire échouer le snapshot strict ; relever l'écart, ne pas réécrire baseline.json/ids.json. Le script réutilise le contrôle J2 (objets et identités, tunnel, Argo/GitOps, Fluentd) ; si conforme, il exécute les lectures suivantes :
```bash
kubectl get storageclass
kubectl get pvc -A
kubectl get pv
kubectl get deployment/local-path-provisioner -n kube-system
free -h
df -h /
```
Ces commandes sont affichées pour comprendre l'inventaire ; inutile de les répéter si le script les a déjà exécutées. -A = tous les namespaces ; PV et StorageClass sont des objets de portée cluster. -n sélectionne le namespace. free -h affiche la mémoire, df -h / l'occupation du système de fichiers racine de la VM, en unités lisibles. Vérifier aussi le disque qui héberge DockerRootDir en PREP (pas nécessairement /) et l'image helper local-path réelle ; ne pas assimiler 3 nodes logiques à 3 disques indépendants.
## 2 — Observer et prédire (2 min)
Identifier le nom de la classe, le provisioner, le mode de liaison et la reclaim policy. Relever les nombres de PVC et PV réels, la disponibilité du provisioner et l'espace libre. Prédire le sort d'un fichier dans emptyDir et dans un volume persistant lors du remplacement du Pod. Distinguer d'un redémarrage de conteneur.
| Observation | Valeur constatée |
|---|---|
| Session existante, résultat J2 / écarts | |
| Classe(s), défaut, provisioner | |
| BindingMode, reclaimPolicy | |
| PV / PVC et namespace(s) éventuels | |
| Provisioner Ready | |
| RAM disponible / disque libre | |
| Marqueur final, durée / écart | |
Relever J3_STORAGE_INVENTORY_MATCH uniquement s'il apparaît ; résultat structurel, pas preuve de persistance. Si état différent, STOP, garder sorties, ne rien supprimer ni recréer. Attendre accord formateur avant J3-AM-02.
