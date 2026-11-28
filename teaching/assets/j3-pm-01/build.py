"""J3-PM-01 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-PM-01').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'; OCHRE='B47D28'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def doc(x,y,c=BLUE):
 R(x,y,85,110,WHITE,c,7,3); P([(x+57,y),(x+85,y+28),(x+57,y+28)],PALE,c,2)
 for i in range(3): L(x+12,y+43+i*18,x+73,y+43+i*18,c,3)
def collector(x,y,w,t):
 R(x,y,w,85,LAV,PURPLE,10,2); cap(x,y+5,w,t,27,PURPLE); cap(x,y+43,w,'tail → forward',22,MUT)
def tp(cmd): term(65,235,1470,103,cmd,25 if len(cmd)>67 else 32); R(65,375,1470,337,PALE,LINE,20)
header(207,'Des logs locaux à une collecte centrale','Reprise après émargement : Fluentd est déjà déployé depuis J2.')
panel(); cap(90,250,1420,'Trois nœuds logiques · un DaemonSet collector',30,MUT)
for i in range(3):
 x=104+i*475; R(x,309,442,207,WHITE,LINE,14); cap(x,313,442,['server-0','agent-0','agent-1'][i],24,MUT); doc(x+23,367,BLUE); arrow(x+117,422,x+169,422,PURPLE,3); collector(x+180,380,239,'Collector')
 L(x+221,516,x+221,554,PURPLE,3); L(x+221,554,800,554,PURPLE,3)
arrow(800,554,800,590,PURPLE,3); R(535,592,530,93,WHITE,PURPLE,12,3); cap(535,595,530,'Service TCP 24224 → Receiver',28,PURPLE); cap(535,640,530,'Deployment · 1 replica',24,MUT); finish(207,'Schéma du déploiement J2 ; le placement des sources sera relevé.')
header(208,'Suivre le chemin d’un événement','stdout → fichier CRI → in_tail → out_forward → receiver → stdout.')
panel(); pod(101,328,252,174,'Catalogue',c=BLUE); arrow(363,415,424,415,BLUE,4); doc(438,360); cap(389,502,190,'Fichier CRI',24,BLUE); arrow(537,415,601,415,PURPLE,4); collector(612,372,335,'Collector'); arrow(960,415,1027,415,PURPLE,4); R(1039,343,440,144,WHITE,PURPLE,14,3); cap(1039,351,440,'Receiver',32,PURPLE); cap(1039,403,440,'@type stdout',26,MUT); R(612,523,335,90,WHITE,LINE,12); cap(612,526,335,'pos_file · emptyDir',23,MUT); cap(612,566,335,'source_path conservé',23,MUT); L(780,457,780,523,PURPLE,2); cap(100,650,1380,'Scope : Catalogue et Commandes du namespace cloudshop uniquement',25,MUT); finish(208,'Le chemin source contient le nom et l’UID du Pod.')
header(209,'Un buffer n’est pas une sauvegarde','Mémoire limitée, files temporaires, sortie stdout : les limites sont réelles.')
panel(); doc(118,370); arrow(220,425,343,425,BLUE,4); R(357,315,565,222,WHITE,PURPLE,14,3); cap(357,326,565,'Buffer mémoire · 8 MiB',32,PURPLE)
for i in range(4): R(386+i*125,410,110,70,LAV,PURPLE,7,2); cap(386+i*125,422,110,'chunk',22,PURPLE)
arrow(933,425,1048,425,PURPLE,4); R(1060,352,425,144,WHITE,LINE,14); cap(1060,365,425,'Receiver stdout',31,PURPLE); cap(1060,425,425,'rotation possible',25,MUT); arrow(440,485,440,585,RED,4); cross(440,615,20); cap(490,588,900,'Saturation : drop_oldest_chunk · retry_timeout 60s',25,RED); finish(209,'Pas de stockage durable ni TLS/auth du forward dans ce lab isolé.')
header(210,'À vous : contrôler après la pause','Garder les quatre sessions et les cinq PVC/PV ; créer LSESSION privée.','TP')
tp('bash collect.sh plan');
for i,(t,s,c) in enumerate([('J2','CloudShop / Argo / Fluentd',BLUE),('J3','5 PVC/PV · PostgreSQL',TEAL),('PLAN','1 ou 2 nodes sources',PURPLE)]):
 x=103+i*477; R(x,432,438,180,WHITE,c,12,2); cap(x,445,438,t,33,c); cap(x,512,438,s,25,MUT)
cap(103,651,1392,'Contrôle de la base et des preuves existantes, aucun nouveau déploiement.',25,MUT); finish(210,'STOP si état différent ; ne pas refaire une baseline.')
header(211,'À vous : lire la configuration','Identifier les quatre objets et les chemins CRI du manifeste J2.','TP')
tp('cat ../../day-02/logging/fluentd.yaml');
for i,(t,s) in enumerate([('ConfigMap','tail / forward / stdout'),('DaemonSet','3 collectors'),('Service','ClusterIP : 24224'),('Deployment','receiver : 1')]):
 x=105+i*347; R(x,437,325,174,WHITE,PURPLE,12,2); cap(x,450,325,t,28,PURPLE); cap(x,520,325,s,23,MUT)
cap(105,652,1380,'Comparer au cluster : kubectl get ds,deploy,svc,cm -n cloudshop-logging',24,MUT); finish(211,'Le déploiement a été fait en J2 ; ne pas réappliquer le manifeste.')
header(212,'À vous : émettre des marqueurs','Un GET local et fictif par cible ; 404 volontaire, aucun achat.','TP')
tp('bash collect.sh emit'); pod(112,427,380,190,'Catalogue',c=BLUE); pod(1108,427,380,190,'Autre nœud si possible'); R(563,444,474,157,WHITE,RED,12,3); cap(563,459,474,'GET /j3-logging-…',29,RED); cap(563,523,474,'HTTP 404 attendu',27,MUT); arrow(550,517,505,517,RED,3); arrow(1050,517,1095,517,RED,3); cap(110,651,1380,'Confirmer EMETTRE LOGS ; conserver HTTP_SOURCE et les marqueurs.',25,MUT); finish(212,'Un seul GET par cible ; aucune répétition aveugle.')
header(213,'À vous : retrouver les événements','Comparer log source et receiver : horodatage, UID, JSON et marqueur.','TP')
tp('bash collect.sh collect'); doc(160,441,BLUE); doc(1350,441,PURPLE); arrow(254,495,462,495,BLUE,4); arrow(1340,495,1132,495,PURPLE,4); R(477,427,646,189,WHITE,TEAL,12,3); cap(477,438,646,'Même événement ?',33,TEAL); cap(477,500,646,'timestamp UTC · 7 champs JSON',26,MUT); cap(477,552,646,'source_path · UID · stdout F',26,MUT); cap(105,650,1390,'LOG_EVIDENCE : source et copies retrouvées dans la fenêtre lue',25,MUT); finish(213,'Attendre par lecture seulement, pas de nouveau GET.')
header(214,'À vous : qualifier la preuve','Une réception prouvée ne signifie pas une livraison sans perte.','TP')
panel()
for i,(t,s,c) in enumerate([('Deux nœuds','DISTRIBUTED_LOGS_MATCH',TEAL),('Un nœud','LOCAL_LOG_ONLY_PARTIAL',OCHRE),('Aucun match','NO_MATCH_IN_WINDOW',RED)]):
 x=103+i*477; R(x,330,438,267,WHITE,c,14,3); C(x+219,397,32,LAV if i else MINT,c,2); cap(x,376,438,str(2-i),34,c); cap(x,452,438,t,32,c); cap(x,519,438,s,23,c)
cap(103,650,1392,'Absence dans une fenêtre ≠ perte démontrée ; conserver les preuves.',25,MUT); finish(214,'Distinguer preuve de transport et disponibilité des objets.')
header(215,'À vous : conserver l’environnement','Recontrôler les identités et les données, puis passer aux métriques.','TP')
tp('bash collect.sh final'); R(108,429,1384,211,WHITE,LINE,14); cap(108,441,1384,'J3_PM01_RETAINED',34,TEAL); cap(108,505,1384,'CloudShop · Argo · Fluentd · PostgreSQL · 5 PVC/PV',29,MUT); cap(108,565,1384,'Garder les sessions et le verdict réellement obtenu',26,MUT); finish(215,'14:15 — Prometheus : cibles, collecte et requêtes.')
stem='J3-PM-01_S207-S215'; prs.core_properties.title='J3-PM-01 — Fluentd'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-PM-01</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
