"""J1-PM-05: editable slides; python build.py OUTPUT_DIR PATH_TO_BUILD_V03_PY."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2] if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-01/build-v03.py')
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='99b60871ad1cbdec4794ddd61a727c78905377fb'
src=b.decode('utf-8')
exec(src.split('header(35,',1)[0].replace('J1-PM-01','J1-PM-05'),globals())
def cap(x,y,w,s,size=27,col=INK): T(x,y,w,42,s,size,col,True,'center')
def term(x,y,w,h,cmd,size=35):
 R(x,y,w,h,INK,None,13)
 for i,col in enumerate(['E8878E','E6CA7D','8AD9C9']): C(x+22+i*21,y+23,5,col)
 T(x+25,y+40,w-50,h-46,cmd,size,WHITE,True,'left','Consolas')
def app(x,y,w,h,name,col=BLUE):
 R(x,y,w,h,SKY if col==BLUE else MINT,col,13,2); cube(x+17,y+(h-44)/2,44,col); T(x+75,y+4,w-85,h-8,name,25,INK,True)
def pod(x,y,w,h,name,col=TEAL):
 R(x,y,w,h,WHITE,col,16,3); cap(x,y+5,w,'Pod',23,col); app(x+14,y+50,w-28,h-65,name,col)
def svc(x,y,w,h,name,col=TEAL):
 R(x,y,w,h,MINT if col==TEAL else SKY,col,18,3); C(x+w/2,y+32,15,col)
 for dx in [-34,34]: L(x+w/2,y+32,x+w/2+dx,y+63,col,4); C(x+w/2+dx,y+63,8,col)
 cap(x+4,y+h-48,w-8,name,25,col)
def screen(x,y,w,h):
 R(x,y,w,h,WHITE,MUT,12,3); R(x+12,y+12,w-24,38,INK,None,6); C(x+28,y+30,5,'B0DAD1'); C(x+45,y+30,5,'B0DAD1'); R(x+23,y+65,w-46,h-84,SKY,None,7); L(x+w/2,y+h,x+w/2,y+h+24,MUT,5); L(x+w/2-45,y+h+24,x+w/2+45,y+h+24,MUT,5)
def shop(x,y,w,h):
 screen(x,y,w,h); T(x+35,y+66,w-70,42,'CloudShop',32,BLUE,True); R(x+35,y+114,w-70,62,WHITE,None,9); T(x+48,y+124,w-96,42,'Clavier  ·  25 €',27,INK,True); R(x+35,y+187,w-70,58,MINT,None,9); T(x+48,y+194,w-96,44,'2 articles',25,DARK,True)

header(62,'Une adresse, des Pods qui changent','Le Service offre un point d’accès stable pendant la vie du Service.')
R(65,235,1470,477,PALE,LINE,22)
app(95,414,326,108,'Catalogue',BLUE); arrow(426,468,562,468,BLUE,5,16); svc(575,383,315,170,'commandes');
for i,(y,label) in enumerate([(296,'Commandes A'),(533,'Commandes B')]):
 pod(1112,y,390,150,label); route([(895,468),(995,468),(995,y+75),(1103,y+75)],TEAL,4)
cap(575,555,315,'ClusterIP + DNS',26,TEAL); T(925,398,182,40,'Endpoints',23,MUT,True,'center'); cap(100,609,328,'Client interne',25,MUT); cap(1109,457,396,'Destinations illustratives',21,MUT)
banner('Le selector relie le Service aux Pods ; EndpointSlice suit les destinations.'); finish(62)

header(63,'Accéder sans publier sur Internet','ClusterIP reste interne ; port-forward ouvre un accès local temporaire.')
R(65,235,1470,477,PALE,LINE,22); cap(82,246,1436,'Schéma : navigateur dans le bureau DaaS',30)
shop(106,333,355,274); cap(103,639,360,'127.0.0.1:18083',26,BLUE)
arrow(468,475,608,475,BLUE,5,16); R(617,375,365,192,WHITE,LINE,18); helm(800,425,42); cap(626,480,347,'kubectl port-forward',26,INK); cap(626,520,347,'via l’API Kubernetes',23,MUT)
arrow(990,475,1095,475,BLUE,5,16); pod(1104,371,399,192,'Catalogue',BLUE); cap(1104,600,399,'Pod sélectionné · 8080',24,BLUE)
banner('Pas de NodePort, ni d’adresse publique ; Ctrl+C ferme seulement le tunnel.'); finish(63)

header(64,'Passer de 1 à 3 réplicas','Un seul Service Commandes, davantage de destinations possibles.')
for x,title,count in [(65,'AVANT',1),(810,'APRÈS',3)]:
 R(x,240,725,467,PALE,LINE,22); cap(x+10,253,705,title,32,TEAL); app(x+35,327,295,75,'Catalogue',BLUE); arrow(x+340,364,x+389,364,BLUE,4,12); svc(x+398,310,292,130,'commandes')
 for i in range(count):
  px=x+35+i*228; pod(px,510,211,137,'1.0',TEAL); route([(x+544,443),(x+544,474),(px+105,474),(px+105,502)],TEAL,3)
cap(80,650,695,'1 Pod Commandes',25,MUT); cap(825,650,695,'3 Pods Commandes',25,MUT)
banner('Manuel : consigne humaine · HPA : consigne selon métrique.'); finish(64)

header(65,'À vous : créer le Service Catalogue','Lire le manifeste puis vérifier l’adresse et le selector.','TP')
term(65,235,1470,108,'kubectl apply -f cloudshop-catalogue-service.yaml',31)
R(65,375,680,325,PALE,LINE,18); cap(78,388,654,'Repères du manifeste',30)
for i,s in enumerate(['type: ClusterIP','selector:','  app: catalogue','port: 8080  →  targetPort: 8080']): T(94,448+i*52,622,48,s,27,INK,False,'left','Consolas')
R(780,375,755,325,MINT,None,18); svc(806,452,291,163,'catalogue',BLUE); arrow(1104,534,1152,534,BLUE,4,13); pod(1160,450,350,170,'Catalogue',BLUE); cap(797,640,720,'Même label : app=catalogue',26,BLUE)
banner('Observer : kubectl get svc -n cloudshop'); finish(65)

header(66,'À vous : ouvrir CloudShop','Terminal A : garder le tunnel ; terminal B : continuer les TP.','TP')
R(65,236,707,464,PALE,LINE,20); cap(80,249,677,'Terminal A — dans la VM',32); term(90,318,657,110,'bash open-shop.sh',38); cap(80,460,677,'Attendre « Forwarding from… »',27,TEAL); icon(419,569,'observe',72); cap(80,622,677,'Ne pas fermer le terminal A',26,MUT)
R(805,236,730,464,MINT,None,20); cap(820,249,700,'Navigateur Ubuntu (DaaS)',32,DARK); shop(990,323,360,274); cap(822,638,696,'http://127.0.0.1:18083/',29,BLUE)
banner('Commander 2 claviers ; relever le total et l’instance réellement affichée.'); finish(66)

header(67,'À vous : augmenter les réplicas','Catalogue reste à 1 ; précondition et commande exacte dans le TP.','TP')
term(65,235,1470,108,'kubectl scale deploy/commandes -n cloudshop --replicas=3',29)
R(65,374,1470,325,PALE,LINE,20); cap(80,388,1440,'Objectif : 3 Pods Commandes prêts',33)
for i,n in enumerate(['A','B','C']):
 x=278+i*368; pod(x,464,310,160,'Commandes '+n); check(x+292,474,17)
cap(80,650,1440,'Schéma attendu · nœuds et noms à observer',25,MUT)
banner('Forme courte explicative · exécuter la commande gardée du TP.'); finish(67)

header(68,'Mesurer, ne pas supposer','30 commandes simulées espacées, même version et même total.','TP')
term(65,235,1470,108,'bash observe-traffic.sh',38)
R(65,375,675,322,PALE,LINE,20); app(94,451,280,83,'Catalogue',BLUE); arrow(381,492,432,492,BLUE,4,13); svc(442,420,272,153,'commandes'); cap(80,615,645,'Compter les instances qui répondent',25,MUT)
R(775,375,760,322,WHITE,LINE,20); cap(790,386,730,'Historique ENV-01 — deuxième essai',25,INK)
for i,(n,v) in enumerate([('Pod A',9),('Pod B',12),('Pod C',9)]):
 y=450+i*70; T(800,y,120,40,n,25,MUT,True); R(930,y+6,480,30,PALE,None,5); R(930,y+6,480*v/30,30,TEAL,None,5); T(1420,y,90,40,str(v),26,TEAL,True,'center')
cap(790,656,730,'30/30 HTTP 200 · exemple réel, pas votre résultat',22,MUT)
banner('Comparer avec vos résultats ; aucune garantie de répartition égale.'); finish(68)

backend=src.split('# Common backend:',1)[1].split('out=Path(sys.argv',1)[0]
exec('# Common backend:'+backend.replace('J1-PM-01','J1-PM-05'),globals())
out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True)
svgs=[render(n,items,out) for n,items in scenes]
prs.core_properties.title='J1-PM-05 — Service et scaling'; prs.core_properties.subject='Maquettes éditables S62–S68 ; SRC-03 non appliqué'; prs.save(out/'J1-PM-05_S62-S68.pptx')
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J1-PM-05</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/'J1-PM-05_S62-S68.html').write_text(html,encoding='utf-8')
