"""J3-AM-01 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-AM-01').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def disk(x,y,w,h,c=TEAL):
 R(x,y+15,w,h-30,WHITE,c,8,3); C(x+w/2,y+15,15,WHITE,c,2)
 for i in range(3): L(x+15,y+35+i*17,x+w-15,y+35+i*17,c,3)
 C(x+w-16,y+h-25,5,c)
def file(x,y,c=TEAL):
 R(x,y,48,63,WHITE,c,4,2); P([(x+32,y),(x+48,y+16),(x+32,y+16)],PALE,c,2)
 for i in range(3): L(x+9,y+29+i*9,x+38,y+29+i*9,c,2)
header(163,'Jour 3 : du Pod aux données','Rappel du jour 2, puis stockage, base répliquée et observabilité.','ACCUEIL')
panel(); R(92,277,1416,169,WHITE,LINE,14); cap(92,283,1416,'Hier : maintenir et réconcilier l’application',31,BLUE)
for i,t in enumerate(['Catalogue','Commandes','Commandes','Commandes']):
 x=144+i*208; R(x,340,185,79,SKY if i==0 else MINT,BLUE if i==0 else TEAL,10,2); cube(x+13,356,42,BLUE if i==0 else TEAL); T(x+63,350,120,54,t,20,BLUE if i==0 else TEAL,True)
R(1000,340,480,79,LAV,PURPLE,10,2); cap(1000,347,480,'GitOps + logs',29,PURPLE)
for i,(t,s,c) in enumerate([('Stockage','PV / PVC',TEAL),('Base de données','StatefulSet / réplication',BLUE),('Observabilité','Logs / métriques / traces',PURPLE)]):
 x=95+i*478; R(x,475,448,180,WHITE,c,14,2)
 if i==0: disk(x+24,508,92,102,c)
 elif i==1:
  disk(x+17,505,66,100,c); disk(x+97,505,66,100,c); arrow(x+84,555,x+96,555,c,3)
 else:
  L(x+22,602,x+22,515,c,3); L(x+22,602,x+133,602,c,3); L(x+29,582,x+61,555,c,4); L(x+61,555,x+93,571,c,4); L(x+93,571,x+126,523,c,4)
 T(x+174,509,264,48,t,28,c,True); T(x+174,565,264,55,s,21,MUT)
finish(163,'Un Pod Ready ne garantit pas la conservation de ses données.')
header(164,'Que reste-t-il après remplacement ?','Même consigne, nouveau Pod : deux durées de vie différentes.')
panel(); cap(95,252,650,'Pod initial',32,BLUE); cap(855,252,650,'Pod de remplacement',32,BLUE)
for x in [99,861]:
 R(x,312,642,218,WHITE,BLUE,14,3); R(x+18,350,132,147,SKY,BLUE,10,2); cube(x+53,368,62,BLUE); cap(x+18,450,132,'Conteneur',19,BLUE); cap(x+180,325,430,'Volume du Pod',28,BLUE); arrow(x+150,445,x+177,445,RED,3); R(x+180,390,434,111,ROSE,RED,12,2); T(x+200,398,394,40,'emptyDir',29,RED,True); T(x+200,445,394,39,'fichier temporaire' if x==99 else 'nouveau volume vide',25,MUT)
 if x==99: file(x+552,417,RED)
 else: cross(x+574,451,16)
arrow(751,424,851,424,MUT,4)
for x in [420,1182]:
 L(x,530,x,567,TEAL,4); L(x,567,800,567,TEAL,4)
arrow(800,567,800,591,TEAL,3); R(493,597,614,79,MINT,TEAL,12,2); disk(514,602,64,69,TEAL); file(598,605,TEAL); T(663,606,420,58,'Même volume persistant via PVC',26,TEAL,True)
finish(164,'Persistance si le même volume reste accessible ; pas une sauvegarde.')
header(165,'À vous : inventorier le stockage','Terminal B · SESSION GitOps existante · lecture seule.','TP')
term(65,235,1470,103,'bash check.sh "$SESSION"',35); R(65,375,1470,337,PALE,LINE,20)
R(98,406,646,246,WHITE,BLUE,14,2); cap(98,419,646,'Cluster k3d — 1 VM',31,BLUE)
for i,n in enumerate(['server','agent 0','agent 1']):
 x=125+i*199; R(x,481,179,93,SKY,BLUE,9,2); cube(x+18,505,43,BLUE); T(x+72,493,100,64,n,23,BLUE,True)
R(125,590,577,43,PALE,LINE,8); cap(125,589,577,'Même VM : pas de stockage distribué',21,MUT)
R(766,406,736,246,WHITE,TEAL,14,2); cap(766,418,736,'Inventaire à relever',31,TEAL)
for i,t in enumerate(['StorageClass : local-path','PVC et PV : aucun attendu','Disque VM : espace libre réel']):
 check(807,488+i*52,15); T(838,467+i*52,634,43,t,29,INK,True)
cap(98,665,1404,'Si un objet ou un état diffère des attentes : STOP, conserver les sorties.',25,MUT)
finish(165,'Prochain TP : créer, écrire, remplacer un Pod et comparer les fichiers.')
stem='J3-AM-01_S163-S165'; prs.core_properties.title='J3-AM-01 — Introduction au stockage'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-AM-01</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
