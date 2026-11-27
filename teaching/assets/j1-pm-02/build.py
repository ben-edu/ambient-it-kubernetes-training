"""J1-PM-02 editable slides. Reuse the pinned J1-PM-01 v0.3 drawing primitives.
Usage: python build.py OUTPUT_DIR PATH_TO_BUILD_V03_PY
Dependency: python-pptx==1.0.2. No VM access or external assets.
"""
from pathlib import Path
import hashlib, sys
base = Path(sys.argv[2] if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-01/build-v03.py')
b = base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest() == '99b60871ad1cbdec4794ddd61a727c78905377fb', 'Pinned visual base mismatch'
src=b.decode('utf-8')
exec(src.split('header(35,',1)[0].replace('J1-PM-01','J1-PM-02'),globals())

def term(x,y,w,h,cmd,size=37):
 R(x,y,w,h,INK,None,14)
 for i,col in enumerate(['E8878E','E6CA7D','8AD9C9']): C(x+22+i*21,y+23,5,col)
 T(x+25,y+42,w-50,h-53,cmd,size,WHITE,True,'left','Consolas')
def node(x,y,w,h,label,role=''):
 R(x,y,w,h,WHITE,LINE,14); rack(x+(w-86)/2,y+13,86,99)
 T(x+5,y+115,w-10,32,label,25,INK,True,'center')
 if role: T(x+5,y+148,w-10,29,role,19,MUT,False,'center')
def doc(x,y,w,h,kind='YAML'):
 R(x,y,w,h,WHITE,'8DB6D9',13,3); P([(x+w-34,y),(x+w,y+34),(x+w-34,y+34)],SKY,BLUE,2)
 for i in range(3): L(x+20,y+48+i*19,x+w-20,y+48+i*19,BLUE,3)
 T(x+8,y+h-38,w-16,30,kind,24,BLUE,True,'center')
def lock(x,y):
 C(x,y-12,20,None,DARK,5); R(x-26,y-10,52,43,DARK,None,7); C(x,y+5,5,WHITE); L(x,y+9,x,y+18,WHITE,3)
def label(x,y,w,s,size=26,color=MUT): T(x,y,w,42,s,size,color,True,'center')
def system_icon(x,y,kind):
 C(x,y,43,MINT)
 if kind=='dns':
  for dx,dy in [(-24,17),(24,17),(0,-23)]:
   L(x,y,x+dx,y+dy,TEAL,4); C(x+dx,y+dy,8,WHITE,TEAL,3)
  C(x,y,9,TEAL)
 elif kind=='disk':
  R(x-26,y-19,52,40,WHITE,TEAL,7,3); L(x-18,y+10,x+18,y+10,TEAL,3); C(x+15,y+2,4,TEAL)
 elif kind=='metric':
  L(x-27,y+23,x-27,y-22,TEAL,3); L(x-27,y+23,x+28,y+23,TEAL,3)
  for a,b in [((-20,10),(-5,-6)),((-5,-6),(9,2)),((9,2),(27,-19))]: L(x+a[0],y+a[1],x+b[0],y+b[1],TEAL,4)
 else:
  R(x-12,y-23,24,46,WHITE,TEAL,4,3); arrow(x-34,y,x-13,y,TEAL,4,9); arrow(x+13,y,x+34,y,TEAL,4,9)


header(40,'Trois noms, trois rôles','k3d crée le laboratoire ; Kubernetes orchestre les charges.')
for x,num,heading,desc in [(66,'01','k3d','Outil de création'),(568,'02','K3s','Distribution Kubernetes'),(1070,'03','Kubernetes','Orchestrateur')]:
 R(x,246,464,448,PALE,LINE,24); C(x+46,291,25,TEAL); T(x+20,269,52,44,num,20,WHITE,True,'center'); T(x+10,535,444,62,heading,46,INK,True,'center'); label(x+12,605,440,desc,27)
# k3d: laptop with nested node containers
R(139,329,318,164,WHITE,MUT,13,3); R(154,343,288,133,SKY,None,7)
for i in range(3): rack(179+i*91,362,59,86)
P([(123,503),(473,503),(446,524),(150,524)],INK)
# K3s: lightweight distribution on a node
rack(729,337,142,171); helm(864,440,43)
helm(1302,426,102)
arrow(532,458,563,458,TEAL,5,13); arrow(1034,458,1066,458,TEAL,5,13)
banner('kubectl est le client qui interroge le cluster.'); finish(40)

header(41,'Un cluster dans une seule VM','Les conteneurs Docker du matin restent en dehors de Kubernetes.')
R(66,228,1470,498,PALE,'A7BAC4',22,3); T(90,238,1400,41,'VM Ubuntu 24.04   •   Docker',29,INK,True)
R(90,293,360,394,WHITE,LINE,18); label(98,304,344,'TP Docker du matin',25)
for i,(name,col) in enumerate([('Catalogue',BLUE),('Commandes',TEAL),('Monolithe',MUT)]):
 yy=365+i*93; R(111,yy,77,64,col,None,10); cube(131,yy+13,39,WHITE); T(200,yy+8,236,48,name,25,INK,True)
T(108,638,320,31,'+ registre local (si prêt)',21,MUT,False,'center')
R(475,293,1036,394,SKY,'8DB6D9',18,2); T(495,304,990,38,'Réseau k3d · cloudshop-k8s',28,BLUE,True)
# Proxy on left, three nodes in one network.
R(494,369,225,199,WHITE,LINE,15); icon(607,413,'place',66,BLUE); T(504,455,205,40,'serverlb',30,INK,True,'center'); T(503,500,207,37,'Proxy API',23,MUT,False,'center')
arrow(722,468,750,468,BLUE,4,12)
for i,(name,role) in enumerate([('Server','Control plane'),('Agent 0','Workloads'),('Agent 1','Workloads')]): node(756+i*245,369,224,201,name,role)
T(495,600,991,50,'API locale : 127.0.0.1:16443   |   3 nœuds, 4 conteneurs k3d',27,INK,True,'center')
banner('Les trois nœuds partagent les ressources de la même VM.'); finish(41)

header(42,'Décrire avant de créer','cluster.yaml contient les paramètres du laboratoire.')
R(66,239,800,467,INK,None,20); T(95,252,720,44,'cluster.yaml — extrait',27,'BBD0D8',True)
for i,s in enumerate(['metadata:','  name: cloudshop-k8s','servers: 1','agents: 2']):
 T(108,328+i*64,719,58,s,37,'B5ECD8' if i>=2 else WHITE,False,'left','Consolas')
T(95,626,740,52,'Fichier intégral dans la fiche TP.',25,'BBD0D8')
R(904,239,631,467,MINT,None,20); T(925,260,589,50,'Topologie demandée',34,DARK,True,'center')
for i,(name,role) in enumerate([('Server','1'),('Agent','2'),('Agent','3')]): node(929+i*193,339,180,185,name)
T(925,553,589,43,'Version K3s fixée',30,INK,True,'center'); T(925,603,589,43,'API locale · kubeconfig séparé',27,MUT,True,'center')
banner('Ce YAML est lu par k3d, pas par kubectl apply.'); finish(42)

header(43,'À vous : créer le cluster','Exécuter une seule fois après le contrôle du point de départ.','TP')
R(66,243,445,447,PALE,LINE,20); C(112,290,25,TEAL); T(85,270,54,40,'1',22,WHITE,True,'center'); T(150,264,340,50,'Vérifier',36,INK,True); term(90,338,398,117,'bash preflight.sh',27); check(126,513,22); T(161,486,300,58,'Préflight OK ?',30,INK,True); T(91,565,393,64,'Sinon : arrêter.',29,RED,True,'center')
arrow(517,465,559,465,TEAL,5,15)
R(566,243,969,447,MINT,None,20); C(613,290,25,TEAL); T(587,270,52,40,'2',22,WHITE,True,'center'); T(650,264,856,50,'Créer',36,DARK,True); term(590,338,921,117,'k3d cluster create --config cluster.yaml',34)
for i,name in enumerate(['server','agent 0','agent 1']): rack(694+i*280,486,82,110); label(633+i*280,606,202,name,24)
banner('Puis observer : k3d cluster list   •   docker ps'); finish(43)

header(44,'Connecter kubectl au bon cluster','Le kubeconfig indique la destination et l’identité du client.','TP')
R(66,243,1470,447,PALE,LINE,22)
# Client → protected connection document → API endpoint.
person(115,337,1.35); label(81,590,275,'kubectl',33,INK); arrow(362,458,510,458); label(359,397,155,'lit',23,TEAL)
doc(548,330,204,238,'kubeconfig'); lock(755,355); T(508,582,285,45,'Fichier privé',28,TEAL,True,'center')
arrow(801,458,965,458); label(798,397,170,'connexion',23,TEAL); R(991,321,508,253,SKY,'8DB6D9',16); helm(1067,423,47); T(1130,350,345,50,'API du cluster',34,INK,True); T(1130,407,345,46,'127.0.0.1:16443',29,BLUE,True); T(1130,461,345,48,'TLS + identité',26,MUT)
T(988,595,514,44,'kubectl cluster-info',29,DARK,True,'center','Consolas')
banner('Vérifier le contexte et l’adresse ; ne jamais partager le kubeconfig.'); finish(44)

header(45,'Trois nœuds Ready','Lire les noms, le statut et le rôle de chaque nœud.','TP')
term(66,234,1470,110,'kubectl get nodes',40)
R(66,373,1470,291,WHITE,LINE,18); R(66,373,1470,55,DARK,None,10); R(66,402,1470,26,DARK)
for x,w,s in [(100,760,'NAME'),(866,235,'STATUS'),(1120,390,'ROLES')]: T(x,380,w,43,s,27,WHITE,True)
for i,(name,role) in enumerate([('k3d-cloudshop-k8s-agent-0','<none>'),('k3d-cloudshop-k8s-agent-1','<none>'),('k3d-cloudshop-k8s-server-0','control-plane')]):
 yy=429+i*76; R(68,yy,1466,75,PALE if i%2==0 else WHITE); T(100,yy+9,755,54,name,29,INK,True,'left','Consolas'); check(895,yy+37,19); T(926,yy+9,181,54,'Ready',28,TEAL,True); T(1120,yy+9,390,54,role,28,INK)
T(70,678,1455,39,'Extrait historique ENV-01 · colonnes sélectionnées · pas votre résultat',23,MUT,False,'center')
banner('Ready décrit le nœud, pas la disponibilité de toutes les applications.'); finish(45)

header(46,'Le cluster démarre ses services','Avant CloudShop, observer les composants du namespace kube-system.','TP')
term(66,234,1470,109,'kubectl get pods -n kube-system',36)
for i,(name,desc,kind) in enumerate([('CoreDNS','Découverte réseau','dns'),('local-path','Stockage local','disk'),('metrics-server','Mesures de ressources','metric'),('Traefik','Entrée réseau','gateway')]):
 x=66+i*372; R(x,374,353,247,PALE,LINE,20); system_icon(x+176,440,kind); T(x+8,493,337,48,name,30,INK,True,'center'); T(x+7,548,339,45,desc,24,MUT,False,'center')
R(66,643,1470,70,MINT,None,13); check(108,678,19); T(141,650,1370,56,'Un Job Completed peut être normal. Running ≠ Ready.',28,DARK,True)
banner('Ne pas déployer CloudShop avant les contrôles système nécessaires.'); finish(46)

backend=src.split('# Common backend:',1)[1].split('out=Path(sys.argv',1)[0]
exec('# Common backend:'+backend.replace('J1-PM-01','J1-PM-02'),globals())
out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True)
svgs=[render(n,items,out) for n,items in scenes]
prs.core_properties.title='J1-PM-02 — Créer son cluster'; prs.core_properties.subject='Maquettes éditables S40–S46 ; SRC-03 non appliqué'; prs.save(out/'J1-PM-02_S40-S46.pptx')
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J1-PM-02</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/'J1-PM-02_S40-S46.html').write_text(html,encoding='utf-8')
