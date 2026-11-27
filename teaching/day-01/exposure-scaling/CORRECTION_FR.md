# Corrigé privé — J1-PM-05
[DRAFT] Historique K3D-03 : accès navigateur Windows par tunnel SSH après échec initial ; 50€ et instances observés. Cause exacte du premier refus inconnue. K3D-04a : 1→3, rollout 3.162s, trois Commandes sur trois nodes logiques ; 30/30 HTTP200 mais 30/0/0. K3D-04b : trois endpoints prêts, affinity None, internalTrafficPolicy Cluster, 9/12/9, 30/30 HTTP200, total5000/v1.0. Les résultats actuels peuvent différer ; aucun nouveau PASS.
## A
Service catalogue ClusterIP, selector app=catalogue, 8080/8080. Deux Services, chacun une destination initiale si prêt. Pas de nouveaux Pods. Si endpoints absents : vérifier labels/Ready, describe svc catalogue -n cloudshop. Ne pas supprimer le Service sans décision.
## B
Terminal A foreground, 127.0.0.1:18083→8080. Navigateur dans VM, P01 x2 = 50€, commande simulée, version1.0, instance courante. Si refus : dans B, ss -lntH 'sport = :18083' puis curl --max-time 5 http://127.0.0.1:18083/health. Si curl absent, vérifier avec navigateur ou Python stdlib ; ne pas installer en urgence. Si HTTP200 mais navigateur externe ne répond pas, vérifier navigateur dans Ubuntu, pas Windows. Si tunnel absent, examiner A ; relancer uniquement après identification. Pas de changement firewall/VPN. Si navigateur DaaS impossible, plan B test interne et preuve historique Windows clairement étiquetée ; UI CLASS non validée.
## C
Vérifier 1/1 avant scale. Variante garde atomique optionnelle du formateur, même effet :
```bash
kubectl scale deploy/commandes -n cloudshop --current-replicas=1 --replicas=3
```
Si commande a déjà été exécutée, ne pas la répéter. Attente bornée :
```bash
kubectl rollout status deploy/commandes -n cloudshop --timeout=120s
kubectl get pods -n cloudshop -o wide
```
3/3 Commandes, 1/1 Catalogue, noms et NODE réels, Service commandes inchangé. Pas de placement garanti. Si NotReady : describe pod NOM -n cloudshop, events et logs ciblés, ne pas forcer.
## D
READY_ENDPOINT trois noms ; HTTP_200_VALIDATED 30 ; somme des comptes 30 et trois comptes positifs pour CLASS_TRAFFIC_DISTRIBUTION_OBSERVED. Ne pas exiger égalité des comptes. PARTIAL code2 : succès des transactions mais distribution non démontrée vers tous ; relever zéro. Une erreur HTTP/contrat arrête le lot et imprime les compteurs partiels. Examiner endpoints :
```bash
kubectl describe svc commandes -n cloudshop
kubectl get endpointslices -n cloudshop -o wide
kubectl get pods -n cloudshop -o wide
```
Vérifier état, labels, affinity None et internalTrafficPolicy Cluster ; attendre propagation puis, si justifié, relancer seulement observe-traffic.sh une fois. Si encore partiel, conserver preuves et diagnostic ouvert. Ne pas changer kube-proxy ni policy à l'aveugle. Historique 30/0/0 puis 9/12/9 : cause non démontrée. Le test ne mesure ni débit ni continuité pendant panne.
## Évaluation/rollback
Chaque stagiaire : Service, preuve UI réelle, scale Ready, placement constaté, compteurs et explication port-forward vs répartition. Si une preuve manque, noter état exact. Garder état en sortie pour PM06. Si rollback autorisé après inspection : Ctrl+C dans A ferme tunnel ; scale à 1 seulement Commandes, vérifier readiness ; suppression ciblée du Service catalogue seulement si nécessaire et accord. Ne jamais supprimer namespace/cluster ni conteneurs AM à cette étape. En répétition, relever temps et ressources (free -h, df -h /, top pods si disponible), sans assimiler instantané à pic.
