"""J2-PM-01 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-PM-01').replace('JOUR 1','JOUR 2'),globals())
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,31 if len(s)<65 else 27)
def log(x,y,w,h,c=TEAL):
 R(x,y,w,h,WHITE,c,10,3); P([(x+w-30,y),(x+w,y+30),(x+w-30,y+30)],MINT,c,2)
 for i in range(3): L(x+15,y+41+i*18,x+w-15-(i%2)*18,y+41+i*18,c,3)
def node(x,y,w,h,n):
 R(x,y,w,h,WHITE,LINE,12,2); R(x+10,y+10,w-20,44,INK,None,6); cap(x+10,y+11,w-20,n,23,WHITE)
def agent(x,y,w,h):
 R(x,y,w,h,MINT,TEAL,12,2); cube(x+16,y+17,48,TEAL); T(x+78,y+7,w-90,38,'Fluentd',26,TEAL,True); T(x+78,y+45,w-90,30,'Collector',22,MUT)
def receiver(x,y,w,h):
 R(x,y,w,h,SKY,BLUE,13,3); cube(x+22,y+22,58,BLUE); T(x+100,y+12,w-110,45,'Receiver',31,BLUE,True); T(x+100,y+59,w-110,40,'Fluentd',25,MUT)
header(120,'Où sont les journaux de CloudShop ?','Émargement puis reprise : trois Pods illustrés parmi les quatre attendus.')
panel();
for i,n in enumerate(['Catalogue','Commandes A','Commandes B']):
 x=95+i*480; node(x,290,440,355,'Nœud logique (exemple)'); pod(x+24,366,205,172,n,c=BLUE if i==0 else TEAL); arrow(x+238,451,x+272,451,BLUE,3); log(x+282,390,125,124); cap(x+12,570,416,'stdout → fichier CRI',25,MUT)
finish(120,'kubectl logs lit un conteneur ; les événements sont dispersés.')
header(121,'Collecter sur chaque nœud','DaemonSet : un collecteur local par nœud éligible.')
panel()
for i,n in enumerate(['server-0','agent-0','agent-1']):
 x=95+i*480; node(x,285,440,379,n); log(x+36,383,118,114); arrow(x+164,440,x+210,440); agent(x+222,397,190,88); cap(x+10,566,420,'Lecture du fichier local',25,MUT)
finish(121,'Montage /var/log/pods en lecture seule ; accès hôte sensible.')
header(122,'Un point de lecture central','Les collecteurs transmettent les événements au receiver via un Service interne.')
panel()
for i in range(3): agent(95,289+i*132,330,92)
L(435,335,520,335,TEAL,4); L(435,467,520,467,TEAL,4); L(435,599,520,599,TEAL,4); L(520,335,520,599,TEAL,4); arrow(520,467,645,467); R(658,381,329,174,WHITE,TEAL,12,3); cap(668,396,309,'ClusterIP',29,TEAL); cap(668,448,309,'TCP 24224',28,INK); cap(668,497,309,'forward',25,MUT); arrow(997,467,1091,467); receiver(1103,395,389,144); cap(1103,568,389,'stdout central',27,MUT)
finish(122,'Pas de stockage durable ni moteur de recherche dans ce laboratoire.')
header(123,'Une ligne de log est une preuve','Relier le chemin source, le Pod, la version et le résultat HTTP.')
panel(); log(103,354,186,184,BLUE); arrow(300,445,425,445,BLUE); R(439,292,1051,343,WHITE,LINE,16); T(464,315,1000,45,'Exemple schématique — pas une sortie réelle',28,MUT,True)
for i,(a,v) in enumerate([('source_path','/var/log/pods/cloudshop_…/commandes/…'),('message','CRI → JSON applicatif'),('instance / version','commandes-… / 1.0'),('path / status','/logging-probe-… / 404')]): T(467,378+i*56,310,40,a,25,TEAL,True); T(798,378+i*56,675,40,v,25,INK,False,'left','Consolas')
finish(123,'Un 404 volontaire et unique permet de retrouver la même requête.')
header(124,'À vous : contrôler les prérequis','VM dédiée, images importées en PREP, chemins CRI existants.','TP')
cmd('bash guard-start.sh'); R(65,375,1470,337,PALE,LINE,20)
for i,(t,s) in enumerate([('CloudShop','1 Catalogue / 3 Commandes'),('Images','Fluentd en cache dans les nœuds'),('Sources','Chemins CRI vérifiés')]): check(134,435+i*94,18); T(170,409+i*94,390,45,t,30,INK,True); T(567,409+i*94,910,45,s,28,MUT)
finish(124,'STOP si la destination ou l’isolation du lab n’est pas confirmée.')
header(125,'À vous : installer la collecte','Lire le manifeste puis créer les objets dans cloudshop-logging.','TP')
cmd('kubectl create -f fluentd.yaml'); R(65,375,1470,337,PALE,LINE,20); cap(86,388,1428,'D’abord : kubectl create ns cloudshop-logging',29,BLUE); R(99,459,1402,205,WHITE,LINE,14)
for i in range(3): R(125+i*118,501,104,101,MINT,TEAL,8,2); cube(153+i*118,513,48,TEAL); cap(125+i*118,563,104,'Agent',18,TEAL)
arrow(495,552,642,552); R(655,500,305,106,WHITE,TEAL,12,3); cap(655,507,305,'Service',27,TEAL); cap(655,552,305,'24224',24,MUT); arrow(970,552,1082,552); receiver(1094,486,380,137)
finish(125,'ConfigMap + Deployment + Service + DaemonSet ; aucun port public.')
header(126,'À vous : retrouver deux requêtes','Attendre les rollouts ; vérifier les collecteurs et le receiver.','TP')
cmd('bash verify.sh'); R(65,375,1470,337,PALE,LINE,20); log(115,426,132,126); log(115,567,132,126); T(270,441,495,50,'404 volontaire — marqueur A',26,INK,True); T(270,580,495,50,'404 volontaire — marqueur B',26,INK,True); arrow(778,476,964,530); arrow(778,618,964,565); receiver(985,465,509,164); cap(985,643,509,'Comparer chemins et instances',24,MUT)
finish(126,'Deux nœuds distincts exigés pour la preuve distribuée ; sinon PARTIAL.')
header(127,'Garder la collecte pour les versions','Vérifier CloudShop puis conserver les objets de logging.','TP')
cmd('kubectl get pods,svc -n cloudshop-logging'); R(65,375,1470,337,PALE,LINE,20); pod(97,451,306,170,'Catalogue 1.0',c=BLUE); arrow(413,536,515,536,BLUE); R(527,445,444,180,WHITE,TEAL,14,2); cap(527,458,444,'Commandes 1.0',29,TEAL)
for i in range(3): cube(587+i*123,520,62,TEAL)
arrow(981,536,1080,536); receiver(1092,467,398,138); cap(1020,605,500,'Logs via collecteurs',23,MUT); cap(88,663,1416,'Prochaine étape : rolling update / rollback',28,BLUE)
finish(127,'Noter preuves et limites ; ne pas réinstaller Fluentd au jour 3.')
stem='J2-PM-01_S120-S127'; prs.core_properties.title='J2-PM-01 — Journaux distribués'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-PM-01</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
