"""J2-PM-04 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-PM-04').replace('JOUR 1','JOUR 2'),globals())
GIT='BC632D'; SAND='FBEEE2'; ARGO='6555A4'; LAV='F0EDF9'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,33 if len(s)<65 else 25)
def tp(): R(65,375,1470,337,PALE,LINE,20)
def git(x,y,w,h,rev,sub):
 R(x,y,w,h,WHITE,GIT,15,3); L(x+45,y+45,x+45,y+111,GIT,5); L(x+45,y+78,x+79,y+54,GIT,5); C(x+45,y+45,10,GIT); C(x+45,y+111,10,GIT); C(x+79,y+54,10,GIT); T(x+100,y+12,w-110,48,rev,31,GIT,True); T(x+100,y+65,w-110,44,sub,25,MUT)
def argo(x,y,w,h,sub='Comparer / synchroniser'):
 R(x,y,w,h,WHITE,ARGO,15,3); C(x+57,y+54,29,LAV,ARGO,3); C(x+48,y+48,5,ARGO); C(x+66,y+48,5,ARGO); L(x+44,y+66,x+70,y+66,ARGO,3); T(x+106,y+9,w-116,48,'Argo CD',33,ARGO,True); T(x+106,y+62,w-116,44,sub,25,MUT)
def api(x,y,w,h):
 R(x,y,w,h,WHITE,BLUE,14,3); helm(x+52,y+55,29); T(x+98,y+12,w-108,42,'API K8s',28,BLUE,True); T(x+98,y+61,w-108,42,'Objets réels',24,MUT)
def pods(x,y,n,w=135,h=130):
 for i in range(n):
  px=x+i*(w+15); R(px,y,w,h,WHITE,TEAL,12,2); R(px+8,y+8,w-16,h-16,MINT,None,8); cap(px,y+3,w,'Pod',20,TEAL); cube(px+w/2-22,y+42,44,TEAL); cap(px,y+h-43,w,'1.0',22,TEAL)
def pill(x,y,w,label,c): R(x,y,w,54,WHITE,c,12,2); cap(x,y+6,w,label,27,c)
header(148,'GitOps : Git décrit la consigne','Kubernetes maintient les objets ; Argo CD compare aussi leur définition avec Git.')
panel(); git(105,330,430,132,'Dépôt Git','YAML versionné'); arrow(545,395,655,395,GIT,4); argo(666,330,420,132); arrow(1095,395,1191,395,ARGO,4); R(1203,282,296,278,WHITE,LINE,15); cap(1203,299,296,'Cluster',32,BLUE); pods(1218,385,2,127,132); L(1351,561,1351,616,ARGO,4); L(1351,616,876,616,ARGO,4); arrow(876,616,876,472,ARGO,4); cap(895,631,450,'Lecture de l’état réel',24,MUT); cap(105,503,430,'Historique · diff · SHA',26,GIT); finish(148,'Le dépôt est la source de l’état souhaité ; Argo CD n’est pas un moteur de build.')
header(149,'Qui compare et qui applique ?','Le repo-server prépare les manifests ; le contrôleur réconcilie via l’API.')
panel(); git(92,337,348,133,'Git','repoURL / path / SHA'); arrow(450,403,522,403,GIT,4); R(533,267,548,388,WHITE,ARGO,14,3); cap(533,279,548,'Argo CD',33,ARGO); R(554,340,505,95,LAV,ARGO,10); cap(554,346,505,'repo-server',30,ARGO); cap(554,387,505,'lit Git et prépare les manifests',24,MUT); arrow(807,436,807,466,ARGO,3); R(554,473,505,100,LAV,ARGO,10); cap(554,479,505,'application-controller',29,ARGO); cap(554,520,505,'compare et synchronise',25,MUT); arrow(1092,523,1187,523,ARGO,4); api(1197,466,307,115); cap(1189,598,320,'Deployment → Pods',24,BLUE); cap(92,584,348,'Application : la règle',25,MUT); finish(149,'Le contrôleur de Deployment garde son propre rôle après la synchronisation.')
header(150,'Synced n’est pas Healthy','Deux questions indépendantes : conformité à Git et santé des ressources.')
panel(); R(92,282,696,356,WHITE,LINE,14); cap(92,300,696,'Sync : la définition correspond-elle ?',32,ARGO); git(120,375,350,123,'Git','replicas: 2'); arrow(478,436,550,436,ARGO,4); R(561,374,198,124,LAV,ARGO,10); cap(561,386,198,'Réel : 1',28,RED); cap(561,432,198,'OutOfSync',25,RED); cap(92,547,696,'selfHeal : corriger une dérive du cluster',26,ARGO); R(812,282,696,356,WHITE,LINE,14); cap(812,300,696,'Health : les ressources vont-elles bien ?',30,BLUE); pods(1078,377,1,150,138); pill(1017,538,285,'Healthy (1/1)',TEAL); cap(92,657,1416,'Auto-sync ≠ selfHeal ≠ prune. Ici : auto-sync + selfHeal, prune désactivé.',26,MUT); finish(150,'Un état conforme ne prouve ni le bon résultat métier, ni une disponibilité continue.')
header(151,'Deux commits, une cible distincte','TP en lecture seule : deux SHA déjà publiés dans le dépôt de démonstration.')
panel(); git(100,300,568,125,'R1 · 70d6dfd','replicas: 1'); git(100,468,568,125,'R2 · fa39c7a','replicas: 2'); arrow(678,363,785,445,GIT,4); arrow(678,530,785,445,GIT,4); argo(797,388,348,128,'targetRevision'); arrow(1155,452,1217,452,ARGO,4); R(1228,327,268,249,WHITE,TEAL,12,3); cap(1228,339,268,'GitOps',31,TEAL); pods(1242,402,2,111,125); cap(1228,537,268,'Cible R2 (exemple)',23,MUT); cap(100,651,1395,'Pas de push stagiaire ; la base CloudShop reste sur 1 Catalogue + 3 Commandes.',26,MUT); finish(151,'Suivre une branche détecte de nouveaux commits ; ici on sélectionne un SHA connu.')
header(152,'À vous : contrôler et préparer','Terminal B : dossier privé SESSION, garde et cache Argo déjà importé.','TP')
cmd('bash gitops.sh start "$SESSION"'); tp(); git(99,438,435,130,'Git diff','R1 → R2 : replicas 1 → 2'); arrow(545,503,650,503,GIT,4); R(663,410,831,252,WHITE,LINE,14); cap(663,424,831,'Contrôles avant installation',31,BLUE)
for i,t in enumerate(['CloudShop v1.0 et objets TP retirés','Manifeste Argo v3.6.3 vérifié, images locales','Git en lecture seule : deux blobs vérifiés']): check(704,493+i*52,15); T(736,470+i*52,737,43,t,26,INK,True)
finish(152,'STOP sur collision, cache absent, clone impossible ou état initial différent.')
header(153,'À vous : installer Argo CD','Créer le namespace ; appliquer le manifeste local vérifié, sans pull prévu.','TP')
cmd('kubectl apply --server-side -n argocd -f "$MANIFEST"'); tp(); R(97,407,1399,248,WHITE,ARGO,14,3); cap(97,420,1399,'Namespace argocd — 7 Pods attendus',31,ARGO)
for i,t in enumerate(['Controller','Repo-server','Server','Redis','Dex','AppSet','Notifications']):
 x=114+i*196; R(x,489,180,118,LAV,ARGO,9,2); cube(x+65,499,50,ARGO); cap(x,557,180,t,20,ARGO)
cap(97,665,1399,'rollout status / wait Available · gitops.sh ready · Services ClusterIP',25,MUT); finish(153,'Aucune publication de port ni lecture du mot de passe admin.')
header(154,'À vous : déclarer l’Application','AppProject : dépôt autorisé, destination unique, Deployment et Service.','TP')
cmd('kubectl create -f application.yaml'); tp(); git(99,442,384,126,'R1 · 70d6dfd','workloads/'); arrow(493,505,594,505,GIT,4); argo(605,442,435,126,'Application / AppProject'); arrow(1050,505,1142,505,ARGO,4); R(1154,413,340,247,WHITE,TEAL,14,3); cap(1154,428,340,'cloudshop-gitops',28,TEAL); pods(1255,490,1,135,130); cap(99,651,940,'Créer le namespace cible avant la déclaration.',25,MUT); finish(154,'Argo CD crée les objets métier depuis Git, pas un kubectl apply du workload.')
header(155,'À vous : vérifier la révision R1','Attendre la convergence réelle, puis vérifier endpoints et commande fictive.','TP')
cmd('bash gitops.sh initial "$SESSION"'); tp(); git(99,435,410,130,'R1 · 70d6dfd','replicas: 1'); arrow(520,500,630,500,ARGO,4); pods(645,438,1,151,140); arrow(807,508,904,508,TEAL,4); R(916,416,578,245,WHITE,TEAL,14,3); cap(916,432,578,'Synced · Healthy',32,TEAL); cap(916,493,578,'1/1 Ready · 1 endpoint',28,INK); cap(916,549,578,'HTTP 200 · 50,00 € · v1.0',28,TEAL); cap(916,597,578,'UID et ClusterIP relevés',24,MUT); finish(155,'Vérifier le SHA complet, les propriétaires et la réponse réelle.')
header(156,'À vous : sélectionner R2','Changer targetRevision seulement ; Argo CD synchronise depuis Git.','TP')
cmd('bash gitops.sh advance "$SESSION"'); tp(); git(99,439,454,130,'R2 · fa39c7a','replicas: 2'); arrow(565,503,661,503,GIT,4); argo(671,439,386,130,'Auto-sync'); arrow(1068,503,1161,503,ARGO,4); pods(1175,439,2,145,140); cap(99,648,1394,'R1 → R2 : même image 1.0, même Service, deux Pods prêts.',27,MUT); finish(156,'Pas de kubectl scale ni apply du workload pour obtenir la nouvelle consigne.')
header(157,'À vous : observer le self-heal','Dérive volontaire : replicas du Deployment GitOps 2 → 1, Git reste à 2.','TP')
cmd('bash gitops.sh drift "$SESSION"'); tp(); git(98,437,399,130,'R2 inchangé','replicas: 2'); arrow(508,501,589,501,ARGO,4); R(601,407,353,249,WHITE,RED,13,3); cap(601,421,353,'Consigne réelle : 1',28,RED); pods(701,493,1,150,130); arrow(966,532,1062,532,ARGO,4); R(1075,407,421,249,WHITE,TEAL,13,3); cap(1075,421,421,'Retour : 2',31,TEAL); pods(1127,493,2,150,130); cap(98,661,1398,'DRIFT_ACCEPTED puis retour observé sur le même SHA, sans réparation manuelle.',25,MUT); finish(157,'La dérive peut être corrigée vite : relever les sorties, ne pas inventer OutOfSync.')
header(158,'À vous : vérifier et conserver','Deux namespaces applicatifs, Argo CD et Fluentd : préparer le bilan du jour 2.','TP')
cmd('bash gitops.sh final "$SESSION"'); tp(); R(99,411,693,243,WHITE,BLUE,13,3); cap(99,426,693,'cloudshop — base inchangée',31,BLUE); R(123,487,185,142,WHITE,BLUE,12,2); R(131,495,169,126,SKY,None,8); cap(123,490,185,'Catalogue',24,BLUE); cube(194,532,44,BLUE); cap(123,586,185,'1.0',22,BLUE); pods(338,487,3,135,142); R(817,411,677,243,WHITE,ARGO,13,3); cap(817,426,677,'cloudshop-gitops — R2',31,ARGO); pods(981,487,2,145,142); cap(99,662,1396,'Comparer snapshot, SHA, Ready, endpoints et HTTP ; conserver SESSION et preuves.',26,MUT); finish(158,'Fluentd reste inchangé : étendre sa portée au jour 3 seulement si nécessaire.')
stem='J2-PM-04_S148-S158'; prs.core_properties.title='J2-PM-04 — GitOps avec Argo CD'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-PM-04</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
