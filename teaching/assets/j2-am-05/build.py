"""J2-AM-05 native slides and SVG/HTML; run build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-AM-05').replace('JOUR 1','JOUR 2'),globals())
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,31 if len(s)<65 else 27)
def controller(x,y,w,h,title,sub,c=BLUE):
 R(x,y,w,h,WHITE,c,14,3); helm(x+54,y+55,32); T(x+100,y+12,w-110,48,title,32,c,True); T(x+100,y+65,w-110,42,sub,25,MUT)
def node(x,y,w,h,title,has=True):
 R(x,y,w,h,WHITE,LINE,14,3); R(x+12,y+12,w-24,46,INK,None,7); cap(x+12,y+14,w-24,title,24,WHITE)
 if has: pod(x+26,y+75,w-52,h-92,'Agent lab')
 else: cap(x+10,y+98,w-20,'Aucun Pod du DS',24,MUT)
def file(x,y,w,h):
 R(x,y,w,h,WHITE,BLUE,14,3); P([(x+w-48,y),(x+w,y+48),(x+w-48,y+48)],SKY,BLUE,2)
 for i,(label,col) in enumerate([('apiVersion',MUT),('kind',BLUE),('metadata',MUT),('spec',TEAL)]): T(x+22,y+35+i*55,w-50,43,label,30,col,True,'left','Consolas')
def mini(x,y,w,label,c=TEAL):
 R(x,y,w,100,WHITE,c,12,2); cube(x+18,y+23,48,c); T(x+80,y+10,w-94,42,label,27,INK,True); T(x+80,y+52,w-94,35,'Pod',23,MUT)

header(106,'Choisir le bon contrôleur','Le besoin détermine le type de charge, pas le nombre de fichiers YAML.')
panel()
for i,(t,s,c) in enumerate([('Deployment','Service durable',BLUE),('Job','Travail à terminer',AMBER),('DaemonSet','Agent par nœud éligible',TEAL)]):
 x=94+i*493; controller(x,278,430,121,t,s,c)
 if i==0:
  for j in range(3):
   R(x+36+j*124,425,110,113,SKY,BLUE,8,2); cube(x+67+j*124,442,48,BLUE); cap(x+36+j*124,495,110,'Pod '+str(j+1),19,BLUE)
  cap(x,550,430,'Réplicas maintenus',26,BLUE); cap(x,600,430,'Mises à jour déclaratives',24,MUT)
 elif i==1:
  R(x+45,420,340,122,WHITE,AMBER,12,2); cap(x+45,435,340,'Calcul borné',27,AMBER); check(x+215,509,18); cap(x,575,430,'Fin avec succès',26,MUT)
 else:
  for j in range(3): R(x+36+j*124,425,110,113,MINT,TEAL,8,2); cube(x+67+j*124,442,48,TEAL); cap(x+36+j*124,495,110,'Nœud '+str(j+1),19,TEAL)
  cap(x,575,430,'Placement par nœud',26,MUT)
finish(106,'Exemple : boutique, calcul ponctuel, collecte de journaux.')

header(107,'Job : atteindre un résultat','Le contrôleur vise une fin réussie ; il ne maintient pas un service permanent.')
panel(); controller(95,390,410,130,'Job','1 succès attendu',AMBER); arrow(515,454,635,454,AMBER); R(648,343,407,226,WHITE,AMBER,14,3); cap(658,354,387,'Pod de calcul',31,AMBER); cap(658,416,387,'1² + 2² + … + 100000²',27,INK); cap(658,481,387,'Limites CPU et durée',24,MUT); arrow(1065,454,1175,454,AMBER); R(1187,365,304,180,MINT,TEAL,14,3); check(1339,409,22); cap(1197,451,284,'Complete',32,TEAL); cap(1197,493,284,'Sortie 0',23,MUT)
cap(94,631,1397,'completions : 1  ·  parallelism : 1  ·  backoffLimit : 0',25,MUT); finish(107,'Un calcul court, pas un benchmark ni une garantie exactement une fois.')

header(108,'ReplicaSet : tenir une consigne','Le selector lie le contrôleur à ses Pods ; le Deployment gère ses ReplicaSets.')
panel(); controller(95,296,420,128,'Deployment','CloudShop',BLUE); arrow(525,359,625,359,BLUE); controller(637,296,485,128,'ReplicaSet','replicas : 3'); L(880,424,880,467,TEAL,4); L(341,467,1287,467,TEAL,4)
for i,x in enumerate([170,709,1116]): arrow(x+171,467,x+171,505,TEAL,4); pod(x,515,342,153,'Réplique '+str(i+1))
finish(108,'Dans le TP : un ReplicaSet autonome distinct, sans label app CloudShop.')

header(109,'DaemonSet : un agent par nœud','Le nombre dépend des nœuds éligibles, pas d’un champ replicas.')
panel(); controller(96,260,512,118,'DaemonSet','Agent de démonstration'); L(608,320,800,320,TEAL,4); L(800,320,800,407,TEAL,4); L(320,407,1280,407,TEAL,4)
for i,n in enumerate(['server-0','agent-0','agent-1']):
 x=100+i*480; arrow(x+220,407,x+220,438,TEAL,4); node(x,448,440,233,n)
finish(109,'Trois nœuds logiques éligibles attendus ; pas trois machines physiques.')

header(110,'À vous : lire et lancer le Job','Vérifier la destination, lire job.yaml, puis créer une charge finie.','TP')
cmd('kubectl create -f job.yaml'); R(65,375,1470,337,PALE,LINE,20); file(95,410,335,260); arrow(440,540,545,540,BLUE); controller(558,476,420,125,'Job','batch/v1',AMBER); arrow(988,540,1095,540,AMBER); R(1107,426,385,230,WHITE,AMBER,14,3); cap(1117,438,365,'Vérifier le résultat',29,AMBER); cap(1117,502,365,'bash check.sh job',26,INK); cap(1117,560,365,'Complete + logs',25,MUT); finish(110,'D’abord bash check.sh start ; noter les UID et les vraies sorties.')

header(111,'À vous : créer un ReplicaSet','Un Pod de test, indépendant des Deployments CloudShop.','TP')
cmd('kubectl create -f replicaset.yaml'); R(65,375,1470,337,PALE,LINE,20); controller(95,440,525,135,'ReplicaSet autonome','replicas : 1'); arrow(630,507,820,507); pod(832,430,395,177,'Worker lab'); cap(92,625,1400,'bash check.sh rs1  ·  selector dédié  ·  aucun Service',26,MUT); finish(111,'Observer le propriétaire et le nombre de Pods prêts.')

header(112,'À vous : passer de 1 à 3 réplicas','Changer la consigne du ReplicaSet de test, pas celle de CloudShop.','TP')
cmd('kubectl scale rs/lab-workers -n cloudshop --replicas=3'); R(65,375,1470,337,PALE,LINE,20); pod(94,447,302,163,'Avant : 1'); arrow(410,530,561,530,BLUE)
for i in range(3): pod(576+i*305,447,285,163,'Après : '+str(i+1))
cap(92,643,1416,'bash check.sh rs3  ·  trois Pods prêts attendus',26,MUT); finish(112,'Le nombre de réplicas ne garantit pas la répartition sur trois nœuds.')

header(113,'À vous : observer un Pod par nœud','Créer le DaemonSet temporaire sans accès hôte ni port publié.','TP')
cmd('kubectl create -f daemonset.yaml'); R(65,375,1470,337,PALE,LINE,20)
for i,n in enumerate(['server-0','agent-0','agent-1']): node(95+i*480,405,440,233,n)
cap(90,653,1420,'bash check.sh ds  ·  vérifier les vrais nœuds et propriétaires',26,MUT); finish(113,'Si un nœud n’est pas éligible, ne pas changer les taints pour le TP.')

header(114,'À vous : terminer et vérifier','Retirer seulement les trois contrôleurs créés pendant ce TP.','TP')
cmd('bash check.sh cleanup'); R(65,375,1470,337,PALE,LINE,20)
for i,t in enumerate(['Job lab-calcul','ReplicaSet lab-workers','DaemonSet lab-agents']): cross(130,449+i*72,18); T(165,428+i*72,540,48,t,29,INK,True)
arrow(699,532,809,532); R(821,415,676,253,WHITE,TEAL,14,3); cap(831,427,656,'CloudShop préservé',31,TEAL)
for i,t in enumerate(['1 Catalogue · 3 Commandes','Deux Services ClusterIP','Ordre interne : HTTP 200 attendu']): check(866,497+i*54,15); T(897,475+i*54,578,45,t,26,INK,True)
finish(114,'Comparer les snapshots et garder le cluster pour la validation du matin.')
stem='J2-AM-05_S106-S114'; prs.core_properties.title='J2-AM-05 — Jobs et contrôleurs'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-AM-05</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
