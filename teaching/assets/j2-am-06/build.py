"""J2-AM-06 editable PPTX and SVG/HTML; run build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-AM-06').replace('JOUR 1','JOUR 2'),globals())
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,31 if len(s)<65 else 27)
def yaml(x,y,w,h):
 R(x,y,w,h,WHITE,BLUE,14,3); P([(x+w-45,y),(x+w,y+45),(x+w-45,y+45)],SKY,BLUE,2)
 cap(x+10,y+15,w-65,'YAML initial (extrait)',27,BLUE); L(x+20,y+65,x+w-20,y+65,LINE,2)
 for i,s in enumerate(['kind: Deployment','name: commandes','replicas: 1']): T(x+22,y+85+i*50,w-44,40,s,27,INK,i==2,'left','Consolas')
def mini(x,y,w,t,c=TEAL):
 R(x,y,w,88,WHITE,c,12,2); cube(x+17,y+19,49,c); T(x+81,y+4,w-95,42,t,26,INK,True); T(x+81,y+45,w-95,35,'Pod',22,MUT)
def svc(x,y,w,h,t,s):
 R(x,y,w,h,WHITE,TEAL,14,3); C(x+w/2,y+36,11,TEAL); L(x+w/2,y+47,x+w/2-35,y+76,TEAL,3); L(x+w/2,y+47,x+w/2+35,y+76,TEAL,3); C(x+w/2-35,y+76,6,TEAL); C(x+w/2+35,y+76,6,TEAL); cap(x,y+h-86,w,t,27,TEAL); cap(x,y+h-45,w,s,23,MUT)
def note(x,y,w,t): cap(x,y,w,t,24,MUT)

header(115,'Lire avant de modifier','Le fichier initial et l’état actuel peuvent exprimer deux consignes différentes.')
panel(); yaml(100,332,464,268); cap(571,439,150,'Comparer',23,MUT); R(732,282,768,355,WHITE,LINE,16); cap(744,294,744,'Deployment Commandes actuel',32,BLUE); cap(744,348,744,'Quelle consigne de réplicas ?',28,MUT)
for i in range(3):
 x=769+i*240; R(x,416,220,131,MINT,TEAL,12,2); cube(x+86,430,48,TEAL); cap(x,490,220,'Pod '+str(i+1),23,TEAL)
note(744,574,744,'Schéma à vérifier dans votre cluster'); finish(115,'Question : que risquerait une réapplication du YAML initial ?')

header(116,'À vous : contrôler le point de départ','Terminal B · kubeconfig dédié · aucun changement de ressources.','TP')
cmd('bash ../configuration/guard-start.sh'); R(65,375,1470,337,PALE,LINE,20); R(94,419,529,246,WHITE,LINE,16); cap(106,432,505,'CloudShop attendu',32,BLUE); mini(121,495,225,'Catalogue',BLUE); cap(115,605,470,'1 Catalogue · 3 Commandes',26,INK)
for i in range(3): cube(370+i*74,516,48,TEAL)
R(657,419,841,246,WHITE,LINE,16); cap(670,431,815,'Objets temporaires : absents ?',30); T(686,489,785,42,'Job / ReplicaSet / DaemonSet du TP',27,INK,True); T(686,540,785,42,'Deux Services initiaux uniquement',27,INK); T(686,591,785,42,'Vérifier la fiche avant de continuer',25,MUT); finish(116,'Si une divergence apparaît : STOP, conserver la preuve, pas de reset.')

header(117,'À vous : retrouver les destinations','Comparer le YAML initial, la consigne actuelle et les endpoints du Service.','TP')
cmd('kubectl get pods -n cloudshop -l app=commandes -o wide'); R(65,375,1470,337,PALE,LINE,20); svc(97,442,399,193,'commandes','ClusterIP :8080'); L(506,538,696,538,TEAL,4); L(696,430,696,642,TEAL,4)
for i,y in enumerate([430,536,642]): arrow(696,y,908,y,TEAL,4); mini(920,y-45,568,'IP réelle du Pod '+str(i+1))
note(96,653,594,'Selector : app=commandes'); finish(117,'Relever les trois IP et comparer avec les EndpointSlices ; expliquer replicas.')

header(118,'À vous : vérifier une commande','Un test métier complète l’observation des ressources Kubernetes.','TP')
cmd('bash ../../day-01/deploy/check-order.sh'); R(65,375,1470,337,PALE,LINE,20); R(95,421,440,241,WHITE,BLUE,15,3); cap(105,433,420,'Commande simulée',29,BLUE); R(130,494,130,72,SKY,BLUE,8,2)
for i in range(5):
 for j in range(3): R(140+i*22,505+j*15,15,10,WHITE,BLUE,2,1)
T(280,489,230,48,'Clavier × 2',28,INK,True); T(280,547,230,40,'P01',24,MUT); arrow(546,540,697,540,BLUE,4); R(709,421,788,241,WHITE,TEAL,15,3); cap(721,435,764,'Preuves à relever',31,TEAL); cap(721,490,764,'HTTP · total · version · instance',29,INK); cap(721,552,764,'Comparer au Pod Commandes courant',25,MUT); note(721,603,764,'GET /info Catalogue : message effectif'); finish(118,'Une sonde Ready ne suffit pas à démontrer une commande réussie.')

header(119,'Corriger et préparer la suite','Expliquer avec vos observations ; conserver le cluster pour l’après-midi.')
panel(); R(95,285,430,365,WHITE,BLUE,14,3); cap(105,300,410,'Configuration',30,BLUE); R(130,380,360,107,SKY,BLUE,10,2); cap(140,391,340,'A → B dans ConfigMap',25,BLUE); cap(140,440,340,'Et le Pod existant ?',25,INK); note(105,549,410,'Prédire et justifier')
R(585,285,430,365,WHITE,TEAL,14,3); cap(595,300,410,'Contrôleurs',30,TEAL); cube(653,390,60,TEAL); cube(770,390,60,TEAL); cube(887,390,60,TEAL); cap(595,470,410,'3 réplicas = 3 nœuds ?',26,INK); note(595,549,410,'Comparer RS et DS')
R(1075,285,430,365,WHITE,LINE,14,3); cap(1085,300,410,'Cet après-midi',30,BLUE); R(1120,376,340,122,INK,None,10); T(1140,387,300,38,'LOGS',30,WHITE,True,'left','Consolas'); L(1140,443,1435,443,MINT,3); L(1140,465,1378,465,MINT,3); cap(1085,529,410,'Versions · GitOps',27,INK)
finish(119,'13:30 : émargement, journaux distribués ; garder CloudShop v1.0.')

stem='J2-AM-06_S115-S119'; prs.core_properties.title='J2-AM-06 — Validation formative'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-AM-06</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
