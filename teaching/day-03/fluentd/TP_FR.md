# TP apprenant — Fluentd (S210–S215)
[DRAFT] 13:45–14:15, 30 min prévues. VM exclusive, fictif uniquement, terminal B, tunnel fermé. Garder les quatre sessions existantes. Aucune installation/reconfiguration/suppression, pas de secret ni de trafic externe. STOP si écart, garde KO, durée insuffisante ou émission partielle.
## 1 — Plan (5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/fluentd
LSESSION=$(mktemp -d "$HOME/fluentd.XXXXXX") && printf '%s\n' "$LSESSION"
```
STOP si échec ; vérifier les quatre sessions originales et le kubeconfig dédié non symlink. Puis :
```bash
export SESSION VSESSION SSESSION DSESSION LSESSION
date -u +%FT%TZ
bash collect.sh plan
```
mktemp crée dossier privé, export transmet les variables aux scripts ; ne pas recréer les quatre chemins précédents. Le script relit preuves J2 et DB/stockage, chemins CRI, objets et identités. PLAN : relever cibles, nœuds, Pod, prefix et marker. Prédire si deux nœuds seront couverts. 
## 2 — Configuration (5 min)
```bash
cat ../../day-02/logging/fluentd.yaml
kubectl get ds,deploy,svc,cm -n cloudshop-logging
kubectl get pods -n cloudshop-logging -o wide
```
cat lit un fichier ; ds/deploy/svc/cm raccourcis ; -n namespace ; -o wide colonnes supplémentaires. Identifier les deux chemins, tail, pos_file, source_path, forward, buffer, receiver. Le montage hostPath entier readOnly est lisible par le processus root ; les globs ne sont pas un contrôle d'accès. Aucun autre log réel ou workload tiers. Comparer les objets à la sortie réelle. Ne pas créer/appliquer le manifeste.
## 3 — Émission (5 min)
```bash
bash collect.sh emit
```
Après accord formateur, confirmer EMETTRE LOGS. Le script journalise la tentative et exécute via kubectl exec un GET local par cible, vers un chemin unique inexistant. HTTP_SOURCE : noter réponse et identité. Aucune commande métier, aucune seconde émission.
## 4 — Collecte (5 min)
```bash
bash collect.sh collect
```
Le script lit kubectl logs source avec --timestamps --since=10m --tail=1000 et receiver --since=10m --tail=4000. --timestamps affiche l'heure, --since limite la période et --tail le nombre de lignes. Comparer LOG_EVIDENCE : timestamp, sept champs JSON, UID dans source_path, copies. Attente par lectures uniquement.
## 5 — Qualifier (5 min)
| Cible | Node réel | HTTP_SOURCE | Log source (heure/champs) | central_paths / copies |
|---|---|---|---|---|
| 1 | | | | |
| 2 si prévue | | | | |
Verdict réellement affiché : … ; limites : … . Expliquer pourquoi Ready ne prouve pas réception et ce que signifie un résultat incomplet. Deux sources sur nodes distincts avec correspondances exactes = preuve transport distribuée ; un seul = PARTIAL ; zéro = absence de preuve dans fenêtre, pas preuve de perte.
## 6 — Conserver (5 min)
```bash
bash collect.sh final
date -u +%FT%TZ
kubectl top pods -n cloudshop-logging
```
Top facultatif, si indisponible noter absence. Relever J3_PM01_RETAINED avec verdict réel, durée et écarts. Garder tous les workloads, les cinq PVC/PV et cinq sessions. Noter le chemin LSESSION. Une preuve partielle peut être conservée si structure conforme et accord formateur, sans transformer en PASS. Ne pas relancer l'émission ni supprimer un objet. 
