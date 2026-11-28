"""J3-PM-03 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-PM-03').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'; OCHRE='BC632D'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def tp(cmd): term(65,235,1470,103,cmd,32); R(65,375,1470,337,PALE,LINE,20)
def tile(x,y,w,title,sub,c=PURPLE):
 R(x,y,w,106,WHITE,c,12,3); cube(x+21,y+25,55,c); T(x+94,y+6,w-104,48,title,30,c,True); T(x+94,y+56,w-104,40,sub,23,MUT)
def spans(x,y,w):
 R(x,y,w,64,SKY,BLUE,10,3); cap(x,y+10,w,'Parent · transaction',27,BLUE)
 R(x+w*.24,y+105,w*.61,64,MINT,TEAL,10,3); cap(x+w*.24,y+115,w*.61,'Enfant · appel HTTP',27,TEAL)
 L(x+w*.24,y+64,x+w*.24,y+95,PURPLE,3); arrow(x+w*.24,y+88,x+w*.24,y+105,PURPLE,3)
header(225,'L’Operator pilote le Collector','Une ressource personnalisée exprime la consigne ; le contrôleur la réalise.')
panel(); tile(110,309,400,'CR OTel','OpenTelemetryCollector'); arrow(523,361,634,361,PURPLE,4); tile(646,309,415,'Operator','réconciliation'); arrow(1073,361,1150,361,PURPLE,4); pod(1162,275,326,180,'Collector',c=PURPLE)
R(646,510,415,105,WHITE,BLUE,12,2); cap(646,520,415,'cert-manager',30,BLUE); cap(646,566,415,'certificat du webhook',23,MUT); arrow(854,502,854,424,BLUE,3)
cap(110,653,1378,'CRD + webhook + contrôleur prêts avant la création du Collector',26,MUT); finish(225,'L’Operator gère les objets ; il ne fabrique pas des traces.')
header(226,'Un Trace ID relie plusieurs spans','La relation parent-enfant utilise le Span ID du parent.')
panel(); R(105,280,1390,368,WHITE,LINE,14); spans(360,341,1050); T(133,345,210,58,'Span racine',28,BLUE,True); T(133,450,210,58,'Span enfant',28,TEAL,True); cap(360,529,1050,'Trace ID commun · deux Span IDs distincts',28,PURPLE); cap(105,594,1390,'ParentSpanId (enfant) = SpanId (parent)   ·   dessin conceptuel',26,MUT); finish(226,'Même trace_id ne suffit pas : vérifier aussi la filiation.')
header(227,'Du signal OTLP au debug exporter','Le Collector reçoit, traite et exporte ; aucun backend durable ici.')
panel(); tile(105,385,385,'Client de test','OTLP/HTTP JSON',BLUE); arrow(503,438,571,438,PURPLE,4)
R(583,282,580,346,WHITE,PURPLE,15,3); cap(583,293,580,'Collector :4318/v1/traces',30,PURPLE)
for i,t in enumerate(['Receiver OTLP','memory_limiter → batch','Exporter debug']):
 y=350+i*82; R(613,y,520,60,LAV,PURPLE,8,2); cap(613,y+8,520,t,26,PURPLE)
 if i<2: arrow(873,y+62,873,y+81,PURPLE,3)
arrow(1175,438,1235,438,PURPLE,4); R(1247,369,240,139,WHITE,TEAL,12,2); cap(1247,380,240,'stdout',30,TEAL); cap(1247,440,240,'kubectl logs',24,MUT); cap(105,650,1382,'Pas de stockage de traces, pas de Grafana ni de collecte automatique ici.',25,MUT); finish(227,'Un HTTP 200 OTLP ne prouve pas à lui seul l’export des spans.')
header(228,'Un vrai transport, un signal de test','Deux spans client construits autour d’un vrai GET /health.')
panel(); pod(106,282,365,180,'Catalogue',c=BLUE); pod(1112,282,365,180,'Commandes'); arrow(485,345,1098,345,BLUE,4); cap(485,282,613,'GET /health',27,BLUE); arrow(1098,401,485,401,TEAL,4); cap(485,411,613,'HTTP 200 attendu',25,MUT)
R(106,500,700,140,WHITE,PURPLE,12,2); cap(106,513,700,'Client Python : crée 2 spans',30,PURPLE); cap(106,570,700,'Aucune instrumentation serveur',25,MUT); arrow(819,570,979,570,PURPLE,4); tile(991,515,486,'Collector OTLP','export debug'); finish(228,'Objectif : prouver transport et corrélation, pas un tracing interservices.')
header(229,'À vous : contrôler les préconditions','Conserver six sessions ; créer TSESSION privée pour le lab OTel.','TP')
tp('bash otel.sh prepare')
for i,(a,b,c) in enumerate([('État conservé','J2 · DB · logs · métriques',TEAL),('Cache vérifié','SHA256 · images amd64',PURPLE),('Marge VM','RAM / disque',BLUE)]):
 x=105+i*476; R(x,431,438,185,WHITE,c,12,2); cap(x,445,438,a,31,c); cap(x,516,438,b,24,MUT)
cap(105,650,1390,'OTEL_PREPARED · pas de création à ce stade',26,MUT); finish(229,'STOP si garde, collision, cache ou marge insuffisante.')
header(230,'À vous : installer l’Operator','Cert-manager d’abord, puis Operator et certificat du webhook.','TP')
tp('bash otel.sh install'); tile(110,454,405,'cert-manager','3 Deployments prêts',BLUE); arrow(528,508,593,508,BLUE,4); tile(605,454,412,'Operator','1 Deployment prêt'); arrow(1030,508,1095,508,PURPLE,4); R(1107,454,380,106,WHITE,TEAL,12,2); cap(1107,460,380,'CRD / certificat',28,TEAL); cap(1107,510,380,'OPERATOR_READY',23,MUT); cap(110,650,1377,'Manifests cache épinglés · Never · dry-run Issuer',25,MUT); finish(230,'Confirmer INSTALLER OTEL ; pas de réapplication aveugle.')
header(231,'À vous : créer le Collector','La CR est validée côté serveur, puis réconciliée par l’Operator.','TP')
tp('bash otel.sh collector'); tile(108,459,420,'CR cloudshop-traces','v1beta1 · 1 replica'); arrow(540,512,619,512,PURPLE,4); pod(632,423,360,182,'Collector',c=PURPLE); arrow(1005,512,1084,512,PURPLE,4); R(1097,459,389,106,WHITE,TEAL,12,2); cap(1097,463,389,'Service :4318',30,TEAL); cap(1097,514,389,'Endpoint UID / IP',24,MUT); cap(108,650,1378,'COLLECTOR_READY · ownerReference vers la CR',25,MUT); finish(231,'Confirmer CREER COLLECTOR ; Ready n’est pas preuve de trace.')
header(232,'À vous : envoyer et retrouver les spans','Un seul test, deux IDs de spans distincts, un Trace ID partagé.','TP')
tp('bash otel.sh trace'); spans(110,419,865); R(1018,420,469,202,WHITE,PURPLE,12,2); cap(1018,436,469,'OTLP_RESPONSE',28,PURPLE); cap(1018,490,469,'DEBUG_EVIDENCE',28,PURPLE); cap(1018,551,469,'2 spans ou preuve partielle',24,MUT); cap(110,652,1377,'Vérifier trace / ID / parent / nom dans chaque bloc debug réel.',25,MUT); finish(232,'Confirmer ENVOYER TRACE ; pas de rejeu automatique.')
header(233,'À vous : conserver les preuves','Recontrôler le cluster, Prometheus et l’infrastructure OTel.','TP')
tp('bash otel.sh final')
for i,(a,b,c) in enumerate([('5 PVC/PV','stockage / PostgreSQL',TEAL),('Fluentd + Prometheus','signaux et preuves',OCHRE),('Operator + Collector','trace de test / partiel',PURPLE)]):
 x=105+i*476; R(x,431,438,185,WHITE,c,12,2); cap(x,445,438,a,27,c); cap(x,516,438,b,24,MUT)
cap(105,650,1390,'Sept sessions conservées · aucun backend de traces',25,MUT); finish(233,'J3_PM03_RETAINED · suite : visualiser les métriques dans Grafana.')
stem='J3-PM-03_S225-S233'; prs.core_properties.title='J3-PM-03 — OpenTelemetry Operator'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-PM-03</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
