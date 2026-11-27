"""J1-PM-04 — native editable slides. python build.py OUTPUT_DIR PATH_TO_BUILD_V03_PY"""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2] if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-01/build-v03.py')
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='99b60871ad1cbdec4794ddd61a727c78905377fb'
src=b.decode('utf-8')
exec(src.split('header(35,',1)[0].replace('J1-PM-01','J1-PM-04'),globals())
def cap(x,y,w,s,size=27,col=INK): T(x,y,w,42,s,size,col,True,'center')
def term(x,y,w,h,cmd,size=31):
 R(x,y,w,h,INK,None,13)
 for i,col in enumerate(['E8878E','E6CA7D','8AD9C9']): C(x+22+i*21,y+23,5,col)
 T(x+25,y+40,w-50,h-46,cmd,size,WHITE,True,'left','Consolas')
def app(x,y,w,h,name,col=BLUE,fill=SKY):
 R(x,y,w,h,fill,col,13,2); cube(x+16,y+(h-40)/2,40,col); T(x+70,y+4,w-78,h-8,name,24,INK,True)
def pod(x,y,w,h,name,col=BLUE):
 R(x,y,w,h,WHITE,col,19,3); cap(x,y+5,w,'Pod',24,col); app(x+16,y+51,w-32,h-66,name,col,SKY if col==BLUE else MINT)
def pkg(x,y,w,h,col=BLUE):
 R(x,y,w,h,SKY if col==BLUE else MINT,col,9,2); cube(x+(w-55)/2,y+(h-55)/2,55,col)
def doc(x,y,w,h):
 R(x,y,w,h,WHITE,LINE,9,2); P([(x+w-30,y),(x+w,y+30),(x+w-30,y+30)],SKY,BLUE,2)
 for i in range(3): L(x+18,y+47+i*24,x+w-18,y+47+i*24,BLUE,3)
def nodecache(x,y,w,h,name):
 R(x,y,w,h,WHITE,LINE,15); rack(x+16,y+20,62,82); T(x+89,y+12,w-100,40,name,26,INK,True); T(x+89,y+54,w-100,40,'containerd',23,MUT); pkg(x+28,y+110,80,74,BLUE); pkg(x+130,y+110,80,74,TEAL)
def svc(x,y,w,h):
 R(x,y,w,h,MINT,TEAL,18,3); C(x+w/2,y+36,16,TEAL)
 for dx in [-35,35]: L(x+w/2,y+36,x+w/2+dx,y+66,TEAL,4); C(x+w/2+dx,y+66,8,TEAL)
 cap(x+4,y+h-50,w-8,'commandes',23,DARK)

header(54,'Les images changent de magasin','Même CloudShop, nouveau lieu d’exécution.')
R(65,235,1470,477,PALE,LINE,22); T(88,247,1430,40,'VM Ubuntu · Docker',27,INK,True)
R(90,307,365,364,WHITE,LINE,18); cap(100,320,345,'Images du moteur hôte',26)
app(113,390,319,87,'Catalogue 1.0',BLUE,SKY); app(113,496,319,87,'Commandes 1.0',TEAL,MINT)
R(610,307,900,364,SKY,'8DB6D9',18,2); cap(625,319,870,'Cluster k3d · trois magasins distincts',28,BLUE)
for i,n in enumerate(['Server','Agent 0','Agent 1']): nodecache(632+i*291,390,270,217,n)
route([(460,485),(529,485),(529,373),(1350,373),(1350,385)],BLUE,4)
for x in [767,1058]: arrow(x,373,x,385,BLUE,4,10)
cap(460,520,148,'Import',24,BLUE)
banner('Importer une image ne crée pas encore un Pod.'); finish(54)

header(55,'De la consigne au conteneur','Un Deployment décrit l’état souhaité ; le ReplicaSet maintient le nombre de Pods.')
for x,w,ttl,sub in [(66,338,'Deployment','replicas: 1'),(490,338,'ReplicaSet','Maintenir 1 Pod'),(912,623,'Pod','Un conteneur ici')]:
 R(x,240,w,445,PALE,LINE,21); cap(x+8,260,w-16,ttl,34); cap(x+8,600,w-16,sub,27,MUT)
doc(184,340,104,144); helm(284,465,35); gear_x=659
for i in range(8):
 a=i*math.pi/4; L(gear_x+math.cos(a)*39,425+math.sin(a)*39,gear_x+math.cos(a)*54,425+math.sin(a)*54,BLUE,10)
C(gear_x,425,42,BLUE); C(gear_x,425,19,WHITE)
pod(997,331,453,205,'Catalogue',BLUE)
arrow(411,455,481,455,BLUE,4,15); arrow(835,455,903,455,BLUE,4,15)
banner('Même principe pour Commandes ; un Service interne permet de le joindre.'); finish(55)

header(56,'À vous : importer les deux images','Deux images × trois nœuds. Vérifier les références avant de continuer.','TP')
term(65,237,1470,108,'bash import-images.sh',39)
R(65,376,435,305,PALE,LINE,18); cap(80,388,405,'Source vérifiée',30)
app(96,449,373,78,'Catalogue :1.0',BLUE,SKY); app(96,546,373,78,'Commandes :1.0',TEAL,MINT)
arrow(509,528,603,528,TEAL,5,16)
R(611,376,924,305,MINT,None,18); cap(628,390,890,'Contrôle attendu : six références',30,DARK)
for i,n in enumerate(['Server','Agent 0','Agent 1']):
 x=640+i*298; nodecache(x,446,269,210,n); check(x+249,454,16)
banner('Attendre CLASS_IMAGES_IMPORTED ; en cas d’erreur, arrêter.'); finish(56)

header(57,'Un espace pour notre application','Un namespace regroupe des objets ; ce n’est ni une VM ni une isolation réseau automatique.','TP')
term(65,237,1470,108,'kubectl create namespace cloudshop',35)
R(65,375,1470,321,PALE,LINE,18); cap(80,387,1440,'Même cluster',27)
R(95,447,680,217,SKY,'8DB6D9',15,2); cap(109,460,652,'kube-system',33,BLUE)
for i,n in enumerate(['DNS','Stockage','Métriques']):
 xx=220+i*215; C(xx,548,34,WHITE)
 if i==0:
  for dx,dy in [(-20,15),(20,15),(0,-19)]:
   L(xx,548,xx+dx,548+dy,BLUE,3); C(xx+dx,548+dy,6,BLUE)
  C(xx,548,8,BLUE)
 elif i==1:
  R(xx-21,533,42,30,SKY,BLUE,5,3); L(xx-14,553,xx+14,553,BLUE,3); C(xx+12,542,3,BLUE)
 else:
  L(xx-22,566,xx-22,530,BLUE,3); L(xx-22,566,xx+23,566,BLUE,3)
  for a,b in [((-17,8),(-4,-5)),((-4,-5),(7,0)),((7,0),(20,-17))]: L(xx+a[0],548+a[1],xx+b[0],548+b[1],BLUE,3)
 cap(137+i*215,591,165,n,21,MUT)
R(806,447,699,217,MINT,TEAL,15,2); cap(820,460,670,'cloudshop',33,DARK)
C(1155,557,46,WHITE,TEAL,3); T(1107,522,96,68,'0',47,TEAL,True,'center'); cap(828,606,652,'Pods avant le déploiement (attendu)',23,MUT)
banner('Vérifier : kubectl get pods -n cloudshop'); finish(57)

header(58,'Déclarer CloudShop','Lire le manifeste fourni, puis demander la création des objets.','TP')
term(65,237,1470,108,'kubectl apply -f ../kubernetes/cloudshop-initial.yaml',31)
R(65,376,450,318,PALE,LINE,18); doc(98,417,100,131); T(218,419,273,48,'YAML',33,INK,True); T(218,471,273,46,'3 documents',25,MUT,True); cap(82,582,416,'replicas: 1  ·  Never',26,BLUE); cap(82,627,416,'readinessProbe /health',24,MUT)
arrow(524,536,609,536,BLUE,5,16)
R(618,376,917,318,MINT,None,18); cap(634,388,885,'Namespace cloudshop',30,DARK)
for i,(n,col,fill) in enumerate([('Deployment catalogue',BLUE,SKY),('Deployment commandes',TEAL,MINT)]):
 app(646,446+i*89,857,73,n,col,fill)
R(646,628,857,44,WHITE,TEAL,9,2); cap(651,629,847,'Service commandes · ClusterIP',23,DARK)
banner('Created ≠ Ready. Observer les Deployment et les Pods.'); finish(58)

header(59,'Où tournent les Pods ?','Lire la colonne NODE : le placement est observé, pas imposé.','TP')
term(65,237,1470,108,'kubectl get pods -n cloudshop -o wide',35)
R(65,375,1470,321,PALE,LINE,18)
for i,n in enumerate(['server-0','agent-0','agent-1']):
 x=92+i*483; R(x,408,446,233,WHITE,LINE,14); rack(x+19,431,75,105); T(x+112,428,316,48,n,30,INK,True)
 if i==1: app(x+112,490,308,80,'Catalogue',BLUE,SKY)
 elif i==2: app(x+112,490,308,80,'Commandes',TEAL,MINT)
 else: cap(x+106,500,315,'Aucun Pod CloudShop',23,MUT)
cap(80,650,1440,'Placement illustratif · agents distincts observés lors du test ENV-01',23,MUT)
banner('Relever vos propres NODE, READY et STATUS ; le placement peut différer.'); finish(59)

header(60,'Tester la commande de bout en bout','Depuis Catalogue, utiliser le Service interne commandes.','TP')
term(65,237,1470,104,'bash check-order.sh',39)
R(65,375,1470,324,PALE,LINE,19); pod(89,407,422,210,'Catalogue',BLUE); svc(665,434,270,159); pod(1089,407,422,210,'Commandes',TEAL)
arrow(520,510,654,510,BLUE,5,17); arrow(943,510,1078,510,TEAL,5,17)
cap(90,625,420,'127.0.0.1:8080',24,BLUE); cap(643,625,313,'DNS · port 8080',23,DARK); cap(1089,625,422,'Calcul de la commande',24,TEAL)
banner('Prédire le total, puis vérifier HTTP 200 et le résultat réel.'); finish(60)

header(61,'Lire les traces, entrer dans un Pod','Deux outils complémentaires : logs et exec.','TP')
for y,title,cmd,desc in [(235,'Lire les logs','kubectl logs -n cloudshop deploy/catalogue --tail=20','Rechercher le POST métier'),(475,'Exécuter une commande','kubectl exec -n cloudshop deploy/catalogue -- hostname','Identifier le Pod')]:
 R(65,y,1470,216,PALE,LINE,18); T(90,y+11,1020,48,title,32,INK,True); term(90,y+70,1080,110,cmd,27)
 if y==235:
  doc(1331,y+22,85,96); L(1348,y+74,1399,y+74,TEAL,5)
 else:
  pod(1232,y+22,272,122,'Catalogue',BLUE)
 cap(1182,y+151,335,desc,21,MUT)
banner('Garder le cluster et les objets pour la suite : exposition et scaling.'); finish(61)

backend=src.split('# Common backend:',1)[1].split('out=Path(sys.argv',1)[0]
exec('# Common backend:'+backend.replace('J1-PM-01','J1-PM-04'),globals())
out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True)
svgs=[render(n,items,out) for n,items in scenes]
prs.core_properties.title='J1-PM-04 — Déployer CloudShop'; prs.core_properties.subject='Maquettes éditables S54–S61 ; SRC-03 non appliqué'; prs.save(out/'J1-PM-04_S54-S61.pptx')
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J1-PM-04</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/'J1-PM-04_S54-S61.html').write_text(html,encoding='utf-8')
