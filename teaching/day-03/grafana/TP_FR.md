# TP apprenant — Grafana (S236–S240)
[DRAFT] 15:55–16:20 (25 min prévues). VM exclusive, terminal B, données fictives. Ne jamais afficher mot de passe, Secret, contenu de GSESSION/password ou Authorization dans écran partagé, notes, captures ou Git. Préserver toutes les ressources et preuves précédentes. STOP sur garde ou temps insuffisant ; pas de relance de création.
## 1 — Préparer (S236, 5 min)
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-03/grafana
GSESSION=$(mktemp -d "$HOME/grafana.XXXXXX") && printf '%s\n' "$GSESSION"
```
STOP si échec ; vérifier les sept sessions originales et kubeconfig régulier non symlink. Puis :
```bash
export SESSION VSESSION SSESSION DSESSION LSESSION MSESSION TSESSION GSESSION
bash graf.sh prepare
```
Ne pas recréer les sept dossiers précédents. Relever verdict trace/logs, échantillons et gate, cache, marge, port13000 libre, GRAFANA_PREPARED seulement si affiché.
## 2 — Créer (S237, 5 min)
```bash
cat grafana.yaml
bash graf.sh create
kubectl get deploy,pods,svc -n cloudshop-metrics
```
Identifier trois objets, datasource Prometheus unique, URL, dashboard et emptyDir, image Never. Trois panneaux ne signifient pas trois signaux. Aucun backend Loki/Tempo/Jaeger n'est installé. Après accord, confirmer CREER GRAFANA. Secret aléatoire généré et conservé en privé ; aucun namespace neuf ou modification Prometheus. Noter UID affichés, ne pas lire Secret. 
## 3 — Vérifier (S238, 5 min)
```bash
bash graf.sh ready
bash graf.sh api
```
Ready vérifie Pod/owner/endpoint, UID et config. API ouvre puis ferme tunnel 127.0.0.1:13000 vers Service3000, s'authentifie automatiquement hors écran, interroge dashboard et datasource par UID puis expressions via proxy. Relever GRAFANA_READY et GRAFANA_API_EVIDENCE si vus, et les valeurs. Si RATE_NOT_OBSERVED, noter absence, pas zéro. API ≠ rendu navigateur. Aucune preuve logs/traces par Grafana.
## 4 — Observer (S239, 5 min)
```bash
bash graf.sh view
```
Ouvrir http://127.0.0.1:13000/d/cloudshop-overview dans navigateur VM (ou tunnel SSH privé déjà validé). Si le navigateur est inaccessible, déclarer NON OBSERVE, pas d'ouverture publique. Avant le login arrêter le partage écran ET tout enregistrement ; vérifier que le terminal et navigateur sont strictement privés. Si impossible, NON OBSERVE, ne pas afficher le secret. Dans terminal strictement privé de la même VM et utilisateur, consulter le fichier par `cat "$GSESSION/password"` (ne jamais exécuter pendant partage, ne pas copier dans notes ou chat) ; login admin, mot de passe aléatoire lu, refuser enregistrement navigateur. Partager uniquement dashboard après login. Lire les trois panneaux, fenêtre et heure réelles, unités, labels, valeurs ou No data. Capture éventuelle seulement après login, expurger et vérifier avant partage. Se déconnecter, fermer fenêtre, fermer éventuel tunnel SSH dédié, puis saisir VU / PARTIEL / NON OBSERVE dans terminal du mode view ; tunnel kubectl fermé automatiquement. Déclaration enregistrée, pas validation automatique de capture. 
## 5 — Conserver (S240, 5 min)
```bash
bash graf.sh final
free -h
df -h /
```
Contrôle final cumule les gates précédents et accepte uniquement objets Grafana identifiés, relit API Grafana, ferme tunnel, mesure marge. Noter GSESSION exacte sans transmettre password. Garder huit sessions et cinq PVC/PV, toutes ressources ; ne transmettre aucun fichier d'authentification.
| Observation | Valeur constatée / statut |
|---|---|
| Préconditions, cache, marge, verdicts précédents | |
| UID des trois objets, Secret UID (sans valeur), temps création | |
| Pod et nœud, Service/Endpoint, temps Ready | |
| Datasource UID/URL et dashboard UID, trois expressions | |
| up : valeurs/labels/heure | |
| Compteur et débit API/s (ou absence) | |
| Argo : labels/heure | |
| Navigateur : période, heure, trois panneaux, valeur/absence, capture expurgée ou non observé | |
| Contrôle final, tunnel fermé, marge et temps | |
Questions : Grafana collecte-t-il lui-même toutes les métriques ? up=1 garantit-il le succès d'une commande ? Que signifie No data ? Où sont les logs et traces dans ce lab ?

[C04d] La fiche actuelle valide uniquement les métriques et la lecture éventuelle du dashboard. En fin de TP, comparer les preuves logs Fluentd et spans debug OTel des séances précédentes dans leurs outils respectifs ; ce n'est pas une visualisation unifiée. Le complément Loki/Tempo est une proposition hors pack, sans exécution ni nouvelle installation. [Architecture et gates](../../consolidation/C04D_GRAFANA_EXTENSION.md).
