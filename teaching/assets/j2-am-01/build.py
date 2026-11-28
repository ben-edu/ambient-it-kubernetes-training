"""J2-AM-01 — native PPTX + SVG/HTML. Run: python build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-AM-01').replace('JOUR 1','JOUR 2'),globals())

def service(x,y,w,h,label):
 R(x,y,w,h,WHITE,TEAL,14,3); C(x+w/2,y+28,12,TEAL)
 for dx in [-34,34]: L(x+w/2,y+35,x+w/2+dx,y+63,TEAL,4); C(x+w/2+dx,y+63,7,TEAL)
 cap(x,y+h-45,w,label,25,TEAL)
def container(x,y,w,h,label,c=TEAL):
 R(x,y,w,h,SKY if c==BLUE else MINT,c,12,3); cube(x+w/2-27,y+17,54,c); cap(x,y+h-45,w,label,23,c)
def doc(x,y,c=BLUE):
 R(x,y,74,96,WHITE,c,8,3); P([(x+49,y),(x+74,y+25),(x+49,y+25)],SKY,c,2)
 for i in range(3): L(x+15,y+40+i*15,x+59,y+40+i*15,c,3)

header(75,'Jour 2 : retrouvons CloudShop','Hier : une application déployée, exposée et réconciliée.','RAPPEL')
R(65,235,1470,477,PALE,LINE,22)
R(91,267,1418,409,WHITE,LINE,18); cap(106,276,1388,'Cluster k3d · 3 nœuds logiques dans une VM',27,MUT)
pod(122,400,270,173,'Catalogue',c=BLUE); arrow(397,486,483,486,BLUE,5); service(492,411,288,149,'commandes')
for i,n in enumerate(['A','B','C']):
 y=330+i*111; R(1090,y,370,91,MINT,TEAL,12,2); cube(1110,y+20,50,TEAL); T(1176,y+14,265,54,'Pod Commandes '+n,26,INK,True); check(1440,y+15,12)
 L(784,485,946,485,TEAL,4); L(946,485,946,y+45,TEAL,4); arrow(946,y+45,1081,y+45,TEAL,4)
cap(112,598,658,'Flux interne attendu (schéma)',25,BLUE)
finish(75,'Qui maintient trois Pods ? Quel objet offre une adresse stable ?')

header(76,'Le Pod : l’unité de déploiement','Un ou plusieurs conteneurs, placés ensemble sur un même nœud.')
R(65,235,1470,477,PALE,LINE,22)
R(92,267,672,414,WHITE,LINE,18); cap(104,279,648,'CloudShop aujourd’hui',30,BLUE)
R(190,347,477,249,SKY,BLUE,20,3); cap(190,356,477,'Pod Catalogue',30,BLUE); container(299,420,260,134,'Catalogue',BLUE)
cap(104,625,648,'Un seul conteneur dans ce Pod',26,MUT)
R(795,267,710,414,WHITE,LINE,18); cap(808,279,684,'Autre possibilité (schéma)',30,TEAL)
R(827,342,646,258,MINT,TEAL,20,3); cap(827,350,646,'Un Pod',30,TEAL); container(854,410,238,137,'Application'); container(1208,410,238,137,'Auxiliaire'); L(1096,479,1204,479,TEAL,4); cap(1091,438,118,'localhost',18,TEAL)
cap(827,551,646,'Même réseau du Pod',24,TEAL); cap(808,625,684,'Deux conteneurs, un même nœud',26,MUT)
finish(76,'Le Pod n’est ni une image Docker ni une machine virtuelle.')

header(77,'Aujourd’hui : maîtriser les objets','Nous gardons la même boutique ; nous faisons évoluer son déploiement.')
R(65,235,1470,477,PALE,LINE,22)
cap(80,248,1440,'MATIN  ·  09:00–12:30',28,TEAL)
for i,(label,sub) in enumerate([('Pods + Labels','identifier'),('Config + Secrets','configurer'),('Services','connecter'),('Jobs + contrôleurs','orchestrer')]):
 x=94+i*363; C(x+159,415,88,WHITE,LINE,3)
 if i==0: R(x+108,375,101,80,SKY,BLUE,10,3); cube(x+130,385,57,BLUE); P([(x+188,360),(x+218,360),(x+235,377),(x+215,395),(x+188,379)],WHITE,TEAL,3); C(x+198,369,3,TEAL)
 elif i==1: doc(x+104,363); R(x+175,405,54,42,MINT,TEAL,6,3); C(x+202,404,17,None,TEAL,4); C(x+202,423,5,TEAL)
 elif i==2:
  C(x+159,385,15,TEAL)
  for dx in [-45,45]: L(x+159,400,x+159+dx,440,TEAL,5); C(x+159+dx,440,10,TEAL)
 else:
  for j in range(3): R(x+100+j*42,392,35,52,MINT,TEAL,5,2)
  check(x+213,379,17)
 cap(x,516,318,label,28); cap(x,562,318,sub,25,MUT)
 if i<3: arrow(x+262,415,x+353,415,MUT,3)
R(91,630,1418,52,WHITE,LINE,10); cap(101,635,1398,'Après-midi : logs distribués · mises à jour · GitOps avec Argo CD',26,INK)
finish(77,'Une notion à la fois : comprendre, manipuler, vérifier.')

header(78,'À vous : retrouver l’état du cluster','Terminal B · lecture seule · ne rien recréer.','TP')
term(65,235,1470,99,'kubectl get deployments -n cloudshop',34)
term(65,352,1470,99,'kubectl get pods -n cloudshop -o wide',34)
R(65,475,1470,237,PALE,LINE,18)
pod(96,516,284,156,'Catalogue',c=BLUE)
for i,n in enumerate(['A','B','C']): pod(587+i*291,516,265,156,'Commandes '+n)
cap(88,480,302,'1/1 attendu',25,BLUE); cap(577,480,865,'3/3 attendu',25,TEAL)
finish(78,'Relever les noms réels et les nœuds ; si écart, STOP.')

stem='J2-AM-01_S75-S78'; prs.core_properties.title='J2-AM-01 — Rappel et objectifs du jour 2'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-AM-01</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
