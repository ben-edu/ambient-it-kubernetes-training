"""J3-AM-05 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-AM-05').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'; OCHRE='B47D28'; SAND='FBEEE2'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def doc(x,y,c=TEAL):
 R(x,y,120,152,WHITE,c,8,3); P([(x+83,y),(x+120,y+37),(x+83,y+37)],PALE,c,2)
 for i in range(4): L(x+19,y+54+i*21,x+101,y+54+i*21,c,3)
def graph(x,y,w,h,c=BLUE):
 L(x,y+h,x+w,y+h,MUT,3); L(x,y,x,y+h,MUT,3)
 pts=[(x,y+h*.8),(x+w*.15,y+h*.75),(x+w*.3,y+h*.83),(x+w*.5,y+h*.38),(x+w*.65,y+h*.18),(x+w*.8,y+h*.45),(x+w,y+h*.58)]
 for a,b in zip(pts,pts[1:]): L(*a,*b,c,5)
def service(x,y,w,t,c=TEAL):
 R(x,y,w,106,WHITE,c,12,3); cube(x+21,y+24,57,c); T(x+95,y+10,w-105,85,t,31,c,True)
def tp(cmd): term(65,235,1470,103,cmd,27 if len(cmd)>67 else 32); R(65,375,1470,337,PALE,LINE,20)
header(197,'Ready, mais le client voit une erreur','Monitoring : détecter un symptôme. Observabilité : chercher à comprendre.')
panel(); R(105,300,455,310,WHITE,BLUE,14,3); R(120,315,425,42,INK,None,7); cap(120,315,425,'CloudShop · navigateur',24,WHITE); T(149,393,380,58,'Commande',40,INK,True); cross(173,499,29); T(225,474,313,55,'HTTP 503',40,RED,True); cap(105,630,455,'Exemple hypothétique',25,MUT)
arrow(575,368,695,368,MUT,4); service(710,315,350,'Catalogue',BLUE); service(1135,315,350,'Commandes'); arrow(1068,365,1128,365,TEAL,4); check(1000,450,20); check(1425,450,20); cap(710,480,775,'Les Pods peuvent être Ready.',30,MUT); cap(710,554,775,'Où est la cause ? Quels signaux ?',30,PURPLE); finish(197,'Le statut d’un objet ne démontre pas la fonction métier.')
header(198,'Logs : que s’est-il passé ?','Un événement daté, une instance, une action, un résultat.')
panel(); pod(111,323,355,210,'Catalogue',c=BLUE); arrow(480,428,584,428,BLUE,4); doc(606,342,BLUE); R(778,282,710,336,WHITE,LINE,14); T(805,300,650,55,'Un log HTTP — champs du code',31,BLUE,True)
for i,t in enumerate(['component · version · instance','method · path','status · duration_ms','horodatage ajouté par runtime / kubectl']): T(805,369+i*53,657,43,t,26,MUT)
cap(111,650,1377,'Schéma des champs réels du code ; aucune valeur inventée.',25,MUT); finish(198,'Un événement ne donne pas à lui seul une tendance ou une trace distribuée.')
header(199,'Métriques : combien, à quel rythme ?','Des mesures dans le temps : CPU, mémoire, débit, erreurs, latence.')
panel(); R(110,280,840,367,WHITE,BLUE,14,2); graph(170,354,710,209); cap(170,287,710,'Courbe illustrative — aucune mesure réelle',25,MUT); cap(170,584,710,'Temps →',25,BLUE)
R(980,280,510,367,WHITE,LINE,14); cap(980,309,510,'Exemples de questions',30,BLUE); cap(980,392,510,'CPU / RAM maintenant ?',27,MUT); cap(980,459,510,'Erreurs par seconde ?',27,MUT); cap(980,526,510,'Latence sur 5 minutes ?',27,MUT); finish(199,'kubectl top donne CPU/RAM récents ; Prometheus fournira des séries temporelles.')
header(200,'Trace : où passe une requête ?','Une trace relie des spans par un contexte partagé, avec leurs durées.')
panel(); cap(102,257,1396,'Exemple conceptuel : POST /api/orders → /internal/orders',28,PURPLE)
for i,(t,x,w,c) in enumerate([('Catalogue · span parent',410,970,BLUE),('Commandes · span enfant',670,510,TEAL)]):
 y=350+i*132; T(107,y,292,76,t.split(' · ')[0],31,c,True); R(x,y,w,76,SKY if i==0 else MINT,c,12,3); cap(x,y+17,w,t,29,c)
L(670,426,670,482,PURPLE,3); arrow(670,457,670,482,PURPLE,3); L(410,605,1380,605,MUT,3); arrow(1380,605,1440,605,MUT,3); cap(410,620,970,'Temps →   ·   même trace_id (concept)',25,MUT); finish(200,'CloudShop n’est pas encore instrumenté : ce dessin n’est pas une trace collectée.')
header(201,'OpenTelemetry : du signal au backend','Instrumentation, SDK, Collector et Operator ont des rôles différents.')
panel(); R(100,385,385,176,WHITE,BLUE,15,3); cube(126,431,75,BLUE); T(225,401,250,51,'Application',33,BLUE,True); T(225,463,250,54,'API / SDK',26,MUT)
arrow(497,474,571,474,PURPLE,4); cap(488,401,90,'OTLP',22,PURPLE); R(583,385,518,176,WHITE,PURPLE,15,3); cap(583,396,518,'Collector',33,PURPLE); cap(583,463,518,'recevoir · traiter · exporter',27,MUT); arrow(1113,474,1170,474,PURPLE,4); R(1182,385,311,176,WHITE,TEAL,15,3); cap(1182,402,311,'Backend',33,TEAL); cap(1182,468,311,'stocker / requêter',25,MUT)
R(630,263,424,80,LAV,PURPLE,12,2); cap(630,282,424,'Operator Kubernetes',29,PURPLE); arrow(842,345,842,374,PURPLE,3); cap(110,640,1380,'Pipeline illustratif ; le Collector n’est pas un stockage de traces.',25,MUT); finish(201,'L’Operator gère des ressources ; il ne crée pas des traces sans source.')
header(202,'Une stratégie cloud-native','Choisir les signaux utiles, les relier et maîtriser leur coût.')
panel(); R(100,282,445,355,WHITE,BLUE,14,3); cap(100,302,445,'Sources',32,BLUE); pod(122,369,190,154,'Catalogue',c=BLUE); pod(332,369,190,154,'Commandes'); cap(100,557,445,'service · version · instance',24,MUT); arrow(558,458,645,458,PURPLE,4)
R(657,282,388,355,WHITE,PURPLE,14,3); cap(657,302,388,'Collecter',32,PURPLE); doc(790,370,PURPLE); cap(657,557,388,'filtrer · enrichir · limiter',24,MUT); arrow(1058,458,1123,458,PURPLE,4)
R(1135,282,359,355,WHITE,TEAL,14,3); cap(1135,302,359,'Exploiter',32,TEAL); graph(1192,392,243,120,TEAL); cap(1135,557,359,'requêtes · alertes · rétention',23,MUT); cap(100,655,1394,'Identifiants cohérents · cardinalité maîtrisée · aucun secret',26,MUT); finish(202,'Après-midi : Fluentd, Prometheus, OpenTelemetry Operator, Grafana.')
header(203,'À vous : contrôler l’état conservé','Relire les preuves PostgreSQL et l’état J2, sans nouveau déploiement.','TP')
tp('bash ../postgresql/db.sh final "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"');
for i,(t,s,c) in enumerate([('J2','CloudShop / Argo / Fluentd',BLUE),('Stockage','3 couples PVC / PV',TEAL),('PostgreSQL','2 couples / streaming',TEAL)]):
 x=105+i*476; R(x,427,438,180,WHITE,c,12,2); cap(x,441,438,t,33,c); cap(x,501,438,s,25,MUT); cap(x,557,438,'preuve réelle à relire',23,MUT)
cap(105,649,1390,'5 PVC/PV · 7 Gi demandés · aucun nouveau trafic métier',25,MUT); finish(203,'STOP si état différent ; ne pas reconstruire une baseline.')
header(204,'À vous : retrouver le même événement','Comparer horodatage, UID source et champs JSON entre source et receiver.','TP')
tp('bash observe.sh logs "$SESSION"'); pod(112,427,342,186,'Catalogue',c=BLUE); arrow(467,520,578,520,BLUE,4); doc(594,443,BLUE); arrow(731,520,831,520,PURPLE,4); R(843,426,643,187,WHITE,PURPLE,14,3); cap(843,440,643,'Receiver Fluentd',32,PURPLE); cap(843,497,643,'MATCHED_LOG si même événement',27,MUT); cap(843,550,643,'Sinon NO_MATCH_IN_WINDOW',25,OCHRE); cap(112,649,1374,'Lecture des dernières lignes seulement ; aucune requête HTTP nouvelle.',24,MUT); finish(204,'Un log retrouvé prouve une observation, pas une collecte sans perte.')
header(205,'À vous : lire les métriques disponibles','CPU et mémoire récents via Metrics API, si disponible.','TP')
tp('bash observe.sh metrics "$SESSION"'); R(110,420,672,239,WHITE,BLUE,14,2); cap(110,435,672,'kubectl top nodes',32,BLUE); R(205,505,190,88,SKY,BLUE,10,2); cap(205,507,190,'CPU',27,BLUE); cap(205,549,190,'mCPU',23,MUT); R(493,505,190,88,MINT,TEAL,10,2); cap(493,507,190,'RAM',27,TEAL); cap(493,549,190,'MiB',23,MUT); cap(110,618,672,'Nodes logiques : ne pas sommer la RAM',23,MUT); R(812,420,676,239,WHITE,TEAL,14,2); cap(812,435,676,'kubectl top pods',32,TEAL); cap(812,505,676,'cloudshop / cloudshop-db',28,MUT); cap(812,569,676,'mCPU · MiB · heure relevée',25,MUT); finish(205,'Si Metrics API indisponible : noter NON OBSERVÉ, jamais zéro.')
header(206,'Bilan : relier les preuves, pas les supposer','Classer observé, partiel ou non observé ; préparer la suite.','TP')
panel();
for i,(t,s,c) in enumerate([('Log','événement retrouvé ?',BLUE),('Métrique','CPU / RAM disponibles ?',TEAL),('Trace','pas d’instrumentation',PURPLE)]):
 x=103+i*477; R(x,305,438,280,WHITE,c,14,2)
 if i==0: doc(x+159,331,c)
 elif i==1: graph(x+91,362,256,99,c)
 else: R(x+74,353,290,37,LAV,c,6,2); R(x+141,415,174,37,LAV,c,6,2); cross(x+349,469,19)
 cap(x,487,438,t,32,c); cap(x,538,438,s,25,MUT)
cap(103,638,1392,'Aucune trace réelle ce matin · garder état, données et sessions',27,MUT); finish(206,'13:30 — reprendre Fluentd existant, sans réinstaller à l’aveugle.')
stem='J3-AM-05_S197-S206'; prs.core_properties.title='J3-AM-05 — Observabilité'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-AM-05</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
