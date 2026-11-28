"""J2-PM-03 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-PM-03').replace('JOUR 1','JOUR 2'),globals())
GREEN='248348'; LIME='E7F5E9'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,31 if len(s)<65 else 25)
def tp(): R(65,375,1470,337,PALE,LINE,20)
def fleet(x,y,w,h,track,n,active=True):
 c=BLUE if track=='blue' else GREEN; f=SKY if track=='blue' else LIME
 R(x,y,w,h,WHITE,c if active else LINE,14,3); cap(x,y+5,w,track.upper()+' · '+('1.0' if track=='blue' else '1.1')+(' — sélectionné' if active else ' — hors sélection'),27,c)
 for i in range(n):
  px=x+((i+1)*w/(n+1))-43; R(px,y+60,86,86,f,c,8,2); cube(px+21,y+72,44,c); cap(px,y+108,86,'Pod',19,c)
def svc(x,y,w,h,title='Service du TP'):
 R(x,y,w,h,WHITE,TEAL,14,3); C(x+w/2,y+26,10,TEAL); L(x+w/2,y+36,x+w/2-29,y+63,TEAL,3); L(x+w/2,y+36,x+w/2+29,y+63,TEAL,3); C(x+w/2-29,y+63,5,TEAL); C(x+w/2+29,y+63,5,TEAL); cap(x,y+75,w,title,26,TEAL); cap(x,y+h-44,w,'ClusterIP',22,MUT)
def route(mode,y=280):
 svc(100,y+82,325,150); L(425,y+157,560,y+157,TEAL,4)
 if mode in ('blue','canary'): L(560,y+157,560,y+94,BLUE,4); arrow(560,y+94,690,y+94,BLUE,4)
 if mode in ('green','canary'): L(560,y+157,560,y+246,GREEN,4); arrow(560,y+246,690,y+246,GREEN,4)
 fleet(702,y,770,165,'blue',2,mode in ('blue','canary')); fleet(702,y+182,770,165,'green',1,mode in ('green','canary'))
 cap(95,y+248,430,'selector : '+('commun' if mode=='canary' else mode),27,INK)
header(140,'Trois façons de publier une version','Rolling : remplacement ; blue/green : bascule ; canary : exposition limitée.')
panel()
for i,(title,sub) in enumerate([('Rolling update','Remplacer progressivement'),('Blue/green','Basculer vers un autre ensemble'),('Canary','Observer un sous-ensemble')]):
 x=90+i*488; R(x,278,444,369,WHITE,LINE,14); cap(x,290,444,title,31,BLUE)
 if i==0:
  for j in range(3): cube(x+66+j*115,373,63,TEAL)
  arrow(x+221,451,x+221,488,MUT,3)
  for j in range(3): cube(x+66+j*115,503,63,GREEN)
 else:
  svc(x+20,362,157,150,'Service'); R(x+255,348,157,84,SKY,BLUE,10,2); cap(x+255,367,157,'1.0',26,BLUE); R(x+255,463,157,84,LIME,GREEN,10,2); cap(x+255,482,157,'1.1',26,GREEN)
  if i==1: arrow(x+177,437,x+253,505,GREEN,4)
  else: arrow(x+177,420,x+253,390,BLUE,4); arrow(x+177,449,x+253,505,GREEN,4)
 cap(x+5,590,434,sub,23,MUT)
finish(140,'Même objectif : réduire le risque ; mécanismes et preuves différents.')
header(141,'Blue/green : basculer le Service','Deux Deployments indépendants ; le selector choisit le groupe destinataire.')
panel(); route('green',280); cap(95,645,1415,'Blue reste prêt pour un retour ; Green reçoit les nouvelles connexions après convergence.',25,MUT)
finish(141,'Un changement de selector ne modifie pas les images des Deployments.')
header(142,'Canary : deux versions, un accès','Un label commun sélectionne les deux groupes ; aucun poids explicite.')
panel(); route('canary',280); cap(95,645,1415,'2 Pods blue + 1 green : 1/3 des endpoints, pas 33 % de trafic garanti.',28,MUT)
finish(142,'Mesurer les réponses réelles par version et instance, jamais inventer un ratio.')
header(143,'Un couloir de publication séparé','Le parcours métier de CloudShop reste sur le Service commandes.')
panel(); R(95,278,1404,162,WHITE,LINE,13); pod(112,291,250,134,'Catalogue',c=BLUE); arrow(373,359,493,359,BLUE); R(506,302,320,112,SKY,BLUE,12,2); cap(506,312,320,'commandes',29,BLUE); cap(506,360,320,'Service existant',24,MUT); arrow(836,359,965,359,BLUE)
for i in range(3): cube(1000+i*150,324,62,TEAL)
cap(850,396,640,'3 Commandes 1.0',25,TEAL); R(95,462,1404,194,WHITE,TEAL,13,2); term(111,484,370,104,'Client Python (exec)',24); arrow(492,542,575,542); R(587,482,360,112,MINT,TEAL,12,2); cap(587,492,360,'release-commandes',29,TEAL); cap(587,539,360,'Service temporaire',23,MUT); arrow(957,542,1064,542)
for i in range(3): cube(1090+i*126,506,60,BLUE if i<2 else GREEN)
cap(1010,584,473,'2 blue + 1 green',25,MUT); cap(112,609,1365,'Le client de test tourne dans Catalogue, mais appelle directement /internal/orders du TP.',25,MUT)
finish(143,'Pas de bascule du site réel, pas de nouveau port ni modification de Fluentd.')
header(144,'À vous : créer les deux versions','Contrôler la base, créer la session privée, puis les trois objets du TP.','TP')
cmd('kubectl create -f release.yaml'); tp(); fleet(98,414,632,228,'blue',2); fleet(758,414,733,228,'green',1,False); cap(98,658,1393,'rollout status · UID_CREATION · ENDPOINTS blue · 8 requêtes',27,MUT)
finish(144,'Respecter le garde start et l’ordre de la fiche ; STOP sur création partielle.')
header(145,'À vous : basculer vers Green','Même Service du TP, selector green ; contrôler les nouvelles destinations.','TP')
cmd('bash release.sh green "$SESSION"'); tp(); svc(96,448,380,155); arrow(487,526,677,526,GREEN,4); fleet(690,420,800,230,'green',1); cap(96,653,1394,'UID / resourceVersion / selector testés avant le patch · 8 requêtes',26,MUT)
finish(145,'Comparer ClusterIP, endpoints et versions réellement reçues.')
header(146,'À vous : mesurer le Canary','Le selector commun accepte 2 blue et 1 green après convergence.','TP')
cmd('bash release.sh canary "$SESSION"'); tp(); svc(98,448,350,150); L(448,523,549,523,TEAL,4); arrow(549,523,674,463,BLUE,4); arrow(549,523,674,592,GREEN,4); fleet(686,383,798,165,'blue',2); fleet(686,550,798,155,'green',1)
finish(146,'30 requêtes séquentielles ; relever chaque version et erreur, sans ratio promis.')
header(147,'À vous : revenir et nettoyer','Rétablir blue, confirmer le nettoyage ciblé puis contrôler CloudShop.','TP')
cmd('bash release.sh blue "$SESSION"'); tp(); fleet(99,414,610,228,'blue',2); arrow(724,529,839,529,TEAL,4); R(854,423,634,212,WHITE,LINE,13); cap(864,436,614,'bash release.sh cleanup "$SESSION"',25,INK); check(899,508,17); T(929,486,540,45,'UID du TP contrôlés',27,TEAL,True); check(899,568,17); T(929,546,540,45,'Snapshot et commande initiale',27,INK,True); cap(100,657,1390,'Conserver les preuves, le cluster, les 4 Pods applicatifs et Fluentd.',26,MUT)
finish(147,'Aucune suppression de namespace ni de Deployment CloudShop.')
stem='J2-PM-03_S140-S147'; prs.core_properties.title='J2-PM-03 — Blue/green et canary'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-PM-03</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
