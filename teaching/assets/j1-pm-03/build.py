"""J1-PM-03 — editable slides. python build.py OUTPUT_DIR PATH_TO_BUILD_V03_PY."""
from pathlib import Path
import hashlib, sys
base=Path(sys.argv[2] if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-01/build-v03.py')
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='99b60871ad1cbdec4794ddd61a727c78905377fb'
src=b.decode('utf-8')
exec(src.split('header(35,',1)[0].replace('J1-PM-01','J1-PM-03'),globals())
def cap(x,y,w,s,size=27,col=INK): T(x,y,w,42,s,size,col,True,'center')
def term(x,y,w,h,cmd,size=34):
 R(x,y,w,h,INK,None,13)
 for i,col in enumerate(['E8878E','E6CA7D','8AD9C9']): C(x+22+i*21,y+23,5,col)
 T(x+25,y+40,w-50,h-46,cmd,size,WHITE,True,'left','Consolas')
def db(x,y,w=100,h=100,col=BLUE):
 R(x,y+15,w,h-30,SKY,col,5,3); R(x,y+h-30,w,30,SKY,col,13,3); R(x,y,w,32,WHITE,col,15,3)
 for yy in (y+46,y+68): L(x+5,yy,x+w-5,yy,col,2)
def gear(x,y,r=40,col=TEAL):
 for i in range(8):
  a=i*math.pi/4; L(x+math.cos(a)*r*.72,y+math.sin(a)*r*.72,x+math.cos(a)*r,y+math.sin(a)*r,col,9)
 C(x,y,r*.72,col); C(x,y,r*.32,WHITE)
def api(x,y,w,h,label='API Server'):
 R(x,y,w,h,SKY,'8DB6D9',14,2); helm(x+47,y+h/2,32); T(x+92,y+4,w-102,h-8,label,28,INK,True)
def bidir(x,y,xx,yy,col=BLUE):
 if y==yy: arrow(x,y-7,xx,yy-7,col,3,11); arrow(xx,yy+7,x,y+7,col,3,11)
 else: arrow(x-7,y,xx-7,yy,col,3,11); arrow(xx+7,yy,x+7,y,col,3,11)

header(47,'Qui fait quoi dans Kubernetes ?','Le plan de contrôle décide ; les nœuds exécutent et rapportent.')
R(65,236,804,462,SKY,'8DB6D9',23,2); cap(85,250,764,'Control plane',36,BLUE)
api(297,314,340,86)
for x,name,desc,kind in [(89,'Controller Manager','Rapprocher les états','gear'),(486,'Scheduler','Choisir un nœud','place')]:
 R(x,474,358,185,WHITE,LINE,14)
 if kind=='gear': gear(x+179,519,31)
 else: icon(x+179,519,'place',62,BLUE)
 cap(x+4,557,350,name,25); cap(x+4,603,350,desc,23,MUT)
 route([(268,467),(268,433),(414,433),(414,404)],BLUE,3); route([(665,467),(665,433),(526,433),(526,404)],BLUE,3)
R(945,236,590,462,MINT,LINE,23); cap(965,250,550,'Nœuds (exemples)',36,DARK)
for i in range(2):
 xx=978+i*272; R(xx,331,250,297,WHITE,LINE,15); rack(xx+76,351,98,133); cap(xx+8,488,234,'Node '+str(i+1),28); cap(xx+8,541,234,'kubelet + runtime',20,MUT)
bidir(875,357,938,357)
banner('Les composants communiquent via l’API ; le serveur peut aussi héberger des Pods.'); finish(47)

header(48,'L’API et la mémoire du cluster','Les objets Kubernetes ont un état enregistré, distinct des données métier.')
for x,title,store,detail in [(65,'Kubernetes classique','etcd','Magasin clé-valeur'),(810,'Notre K3s mono-server','SQLite via Kine','Datastore par défaut')]:
 R(x,237,725,467,PALE,LINE,22); cap(x+15,252,695,title,35)
 api(x+170,322,385,82); bidir(x+362,415,x+362,474)
 db(x+313,488,98,102); cap(x+15,600,695,store,33,BLUE); cap(x+15,644,695,detail,23,MUT)
banner('SQLite : choix attendu par défaut ; backend réel à confirmer en répétition.'); finish(48)

header(49,'À l’intérieur d’un nœud','Le kubelet traduit les consignes de Pods en actions locales.')
R(65,237,1470,467,PALE,LINE,22); cap(85,250,1430,'Un Node K3s (schéma)',33)
for x,title,desc in [(100,'kubelet','Veiller aux Pods'),(510,'containerd','Exécuter les conteneurs')]:
 R(x,333,350,222,WHITE,LINE,18); gear(x+175,399,39,BLUE if x==100 else TEAL); cap(x+5,456,340,title,34); cap(x+5,505,340,desc,24,MUT)
arrow(455,443,503,443,BLUE,4,13); cap(442,380,75,'CRI',23,BLUE)
arrow(867,443,931,443,TEAL,4,13)
R(938,315,565,258,MINT,TEAL,20,3); cap(950,327,541,'Pod',32,DARK); tile(1090,386,260,116); cap(955,513,531,'Conteneur applicatif',25)
R(100,597,1403,75,SKY,None,12); icon(144,635,'place',54,BLUE); T(185,607,1295,55,'Réseau : kube-proxy / CNI assurent des fonctions distinctes de l’exécution.',25,INK,True)
banner('Le kubelet surveille et rapporte l’état ; le runtime lance les conteneurs.'); finish(49)

header(50,'Lire : kubectl get nodes','Un aller-retour API, sans créer de Pod ni choisir de nœud.')
term(65,235,1470,102,'kubectl get nodes',38)
for x,w,txt,sub in [(66,277,'kubectl','Client'),(406,310,'API Server','TLS · identité'),(779,310,'Autorisation','Droit de lire'),(1152,383,'Objets Node','État enregistré')]:
 R(x,386,w,199,SKY if x==406 else PALE,LINE,18)
 if x==1152: db(x+(w-64)/2,400,64,69)
 elif x==406: helm(x+w/2,433,34)
 elif x==779: check(x+w/2,433,31)
 else: icon(x+w/2,433,'observe',67,BLUE)
 cap(x+6,485,w-12,txt,29); cap(x+6,530,w-12,sub,23,MUT)
for a,z in [(346,402),(719,775),(1092,1148)]: arrow(a,473,z,473,BLUE,4,12)
cap(406,340,683,'Contrôles au sein de l’API Server',24,BLUE)
route([(1343,591),(1343,662),(205,662),(205,591)],TEAL,4); cap(481,668,650,'Réponse de l’API → tableau affiché',27,TEAL)
banner('Lecture : authentification + autorisation ; pas de contrôle d’admission d’écriture.'); finish(50)

header(51,'Écrire : de la demande au Pod','Le retour de kubectl ne signifie pas que l’application est prête.')
term(65,236,445,105,'kubectl apply -f app.yaml',26); T(77,347,421,40,'Exemple conceptuel · TP suivant',23,MUT,True,'center')
R(602,236,470,104,SKY,'8DB6D9',14,2); helm(650,288,32); T(694,246,365,45,'API Server',32,INK,True); T(694,294,365,34,'Identité · droits · admission',21,MUT,True); arrow(516,285,596,285,BLUE,4,13); db(1343,248,99,87); bidir(1080,287,1334,287); cap(1260,348,265,'Datastore',26,BLUE)
for x,title,sub,kind in [(65,'Controllers','Créer les objets Pod','gear'),(568,'Scheduler','Attribuer un nœud','place'),(1071,'kubelet','Lancer via le runtime','gear')]:
 R(x,452,464,232,PALE,LINE,19)
 if kind=='gear': gear(x+232,509,34)
 else: icon(x+232,509,'place',68,BLUE)
 cap(x+7,555,450,title,34); cap(x+7,608,450,sub,26,MUT)
# All three communicate via API, not a direct scheduler-to-kubelet chain.
L(837,342,837,408,BLUE,3); L(297,408,1303,408,BLUE,3)
for x in (297,800,1303): bidir(x,416,x,447,BLUE)
banner('Écriture acceptée → réconciliation asynchrone → vérifier Ready.'); finish(51)

header(52,'À vous : interroger l’API','Vérifier la réponse du serveur et un droit de lecture.','TP')
for x,title,cmd,desc,kind in [(65,'01  Version','kubectl get --raw /version','Version du serveur','doc'),(810,'02  Autorisation','kubectl auth can-i list nodes','Réponse à observer : yes/no','observe')]:
 R(x,237,725,468,PALE,LINE,22); cap(x+12,252,701,title,34); term(x+25,320,675,110,cmd,29)
 icon(x+362,499,kind,86,BLUE); cap(x+10,574,705,desc,28); cap(x+10,627,705,'Noter la réponse réelle',25,MUT)
banner('Aucun changement des workloads ; ne pas afficher le kubeconfig.'); finish(52)

header(53,'À vous : relier Pods et nœuds','Deux vues complémentaires du même cluster.','TP')
term(65,238,1470,98,'kubectl get nodes -o wide',35); term(65,349,1470,98,'kubectl get pods -n kube-system -o wide',35)
R(65,480,1470,228,PALE,LINE,20)
for i in range(3):
 xx=111+i*224; rack(xx+51,513,85,110); cap(xx,637,190,['server-0','agent-0','agent-1'][i],23)
arrow(797,575,931,575,BLUE,4,14); R(950,504,554,171,MINT,None,16); T(976,518,502,50,'NODE',35,DARK,True); T(976,573,502,82,'Sur quel nœud tourne\nle Pod CoreDNS ?',28,INK,True)
banner('Relever aussi CONTAINER-RUNTIME. Aucun déploiement CloudShop ici.'); finish(53)

backend=src.split('# Common backend:',1)[1].split('out=Path(sys.argv',1)[0]
exec('# Common backend:'+backend.replace('J1-PM-01','J1-PM-03'),globals())
out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True)
svgs=[render(n,items,out) for n,items in scenes]
prs.core_properties.title='J1-PM-03 — Architecture Kubernetes'; prs.core_properties.subject='Maquettes éditables S47–S53 ; SRC-03 non appliqué'; prs.save(out/'J1-PM-03_S47-S53.pptx')
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J1-PM-03</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/'J1-PM-03_S47-S53.html').write_text(html,encoding='utf-8')
