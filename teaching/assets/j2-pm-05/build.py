"""J2-PM-05 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-PM-05').replace('JOUR 1','JOUR 2'),globals())
ARGO='6555A4'; LAV='F0EDF9'; AMBER2='B47D28'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def paper(x,y,w,h,lines,c=TEAL):
 R(x,y,w,h,WHITE,c,12,2); P([(x+w-30,y),(x+w,y+30),(x+w-30,y+30)],PALE,c,2)
 for i,t in enumerate(lines): T(x+20,y+26+i*48,w-40,41,t,25,c,i==0)
def smallpod(x,y,w,c=TEAL):
 R(x,y,w,95,WHITE,c,9,2); cube(x+w/2-21,y+12,42,c); cap(x,y+53,w,'v1.0',20,c)
header(159,'Trois preuves, trois questions','Bilan : retrouver les observations, pas seulement les commandes.','BILAN')
panel()
for i,(title,question,c) in enumerate([('Logs distribués','Quel événement est arrivé ?',TEAL),('Rollback','Quel état a été restauré ?',BLUE),('GitOps','Qui a rétabli la consigne ?',ARGO)]):
 x=90+i*488; R(x,278,444,364,WHITE,LINE,14); cap(x,292,444,title,32,c)
 if i==0:
  for j in range(2): R(x+26,361+j*72,110,56,MINT,TEAL,8,2); cap(x+26,367+j*72,110,'Source '+str(j+1),21,TEAL); arrow(x+142,389+j*72,x+246,425,TEAL,3)
  paper(x+256,365,164,132,['Receiver','marqueur'],TEAL)
 elif i==1:
  R(x+25,368,155,108,SKY,BLUE,10); cap(x+25,374,155,'Template',23,BLUE); cap(x+25,420,155,'1.0',28,BLUE); R(x+264,368,155,108,'FBEEE2',AMBER2,10); cap(x+264,374,155,'Template',23,AMBER2); cap(x+264,420,155,'1.1',28,AMBER2); arrow(x+258,421,x+188,421,BLUE,4); cap(x+25,497,394,'undo → révision connue',24,MUT)
 else:
  paper(x+28,360,166,135,['Git R2','replicas: 2'],ARGO); arrow(x+203,426,x+256,426,ARGO,4); smallpod(x+267,370,66); smallpod(x+344,370,66); cap(x+24,502,396,'selfHeal : même SHA',24,ARGO)
 cap(x+6,573,432,question,25,INK)
finish(159,'Une preuve doit relier l’action, l’état observé et le résultat.')
header(160,'Un statut ne suffit pas','Associer le bon indice à la bonne conclusion.','BILAN')
panel(); cap(95,252,705,'Indice à examiner',30,BLUE); cap(815,252,690,'Ce qui reste à prouver',30,RED)
for i,(a,b,c) in enumerate([('3 collecteurs Ready','Réception d’un marqueur identifié',TEAL),('Template revenu à 1.0','Version et résultat métier',BLUE),('Application Synced Healthy','Révision exacte et effet de la dérive',ARGO)]):
 y=315+i*113; R(99,y,669,90,WHITE,c,12,2); C(132,y+45,13,c); T(160,y+13,590,62,a,30,c,True); arrow(780,y+45,826,y+45,MUT,3); R(841,y,650,90,WHITE,LINE,12); T(868,y+13,600,62,b,28,INK,True)
cap(100,668,1390,'Question : quel relevé de votre TP démontre chaque résultat ?',25,MUT)
finish(160,'Distinguer preuve observée, résultat attendu et information manquante.')
header(161,'À vous : contrôler la fin du jour 2','Terminal B · SESSION GitOps conservée · aucune mutation Kubernetes.','TP')
term(65,235,1470,103,'bash check.sh "$SESSION"',34); R(65,375,1470,337,PALE,LINE,20)
R(90,404,660,263,WHITE,BLUE,14,3); cap(90,416,660,'cloudshop',31,BLUE); smallpod(117,476,124,BLUE); cap(103,579,150,'Catalogue',23,BLUE)
for i in range(3): smallpod(274+i*144,476,126); cap(269+i*144,579,136,'Commandes',21,TEAL)
R(772,404,733,126,WHITE,ARGO,14,3); cap(786,410,704,'Argo CD + cloudshop-gitops',29,ARGO); cap(787,462,704,'R2 · 2 Commandes · 7 Pods Argo attendus',24,MUT)
R(772,542,733,125,WHITE,TEAL,14,3); cap(786,548,704,'cloudshop-logging',29,TEAL); cap(787,601,704,'3 collecteurs + 1 receiver attendus',25,MUT)
finish(161,'Lire les états et les preuves antérieures ; STOP si écart, ne rien réparer seul.')
header(162,'Demain : que deviennent les données ?','Nous avons maintenu des Pods. Mais les données suivent-elles ?','TRANSITION')
panel(); R(110,281,577,338,WHITE,BLUE,14,3); cap(110,296,577,'Pod remplacé',34,BLUE); pod(149,389,173,165,'ancien','missing'); arrow(337,468,457,468,MUT,4); pod(472,389,173,165,'nouveau'); cap(110,568,577,'Identité et contenu local ?',26,MUT)
arrow(699,450,879,450,TEAL,4); R(892,281,602,338,WHITE,TEAL,14,3); cap(892,296,602,'Jour 3 : stockage',34,TEAL)
for y in [387,439,491]: R(1082,y,220,57,MINT,TEAL,10,2); L(1108,y+28,1276,y+28,TEAL,2)
cap(892,568,602,'Volume · PVC · StatefulSet',26,TEAL); cap(95,662,1410,'Conserver cluster, GitOps, Fluentd, cache et preuves. Tunnel fermé.',26,MUT)
finish(162,'Prochaine question : quelles données survivent à la recréation d’un Pod ?')
stem='J2-PM-05_S159-S162'; prs.core_properties.title='J2-PM-05 — Bilan jour 2'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-PM-05</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
