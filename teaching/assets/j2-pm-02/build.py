"""J2-PM-02 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-PM-02').replace('JOUR 1','JOUR 2'),globals())
V2='B47D28'; CREAM='FBF0DD'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,31 if len(s)<65 else 25)
def tp(): R(65,375,1470,337,PALE,LINE,20)
def verpod(x,y,w,h,v):
 c=TEAL if v=='1.0' else V2; f=MINT if v=='1.0' else CREAM
 R(x,y,w,h,WHITE,c,12,2); R(x+8,y+8,w-16,h-16,f,None,7); cube(x+w/2-24,y+17,48,c); cap(x,y+h-43,w,v,24,c)
def fleet(x,y,vs,w=98,h=105):
 for i,v in enumerate(vs): verpod(x+i*(w+12),y,w,h,v)
def controller(x,y,w,h,title,sub):
 R(x,y,w,h,WHITE,BLUE,14,3); helm(x+52,y+55,29); T(x+97,y+10,w-105,45,title,31,BLUE,True); T(x+97,y+61,w-105,39,sub,25,MUT)
def note(x,y,w,s): cap(x,y,w,s,25,MUT)
def page(x,y,w,h,c=BLUE):
 R(x,y,w,h,WHITE,c,10,3); P([(x+w-34,y),(x+w,y+34),(x+w-34,y+34)],SKY,c,2)
 for i in range(3): L(x+15,y+48+i*23,x+w-15-(i%2)*18,y+48+i*23,c,3)
header(128,'Changer la version, pas le service','CloudShop : le contrat métier reste compatible, le message de confirmation change.')
panel(); pod(95,420,310,175,'Catalogue 1.0',c=BLUE); arrow(415,506,552,506,BLUE); R(565,410,269,192,WHITE,TEAL,14,3); cap(575,430,249,'Service',31,TEAL); cap(575,481,249,'commandes',27,INK); cap(575,537,249,'ClusterIP',24,MUT); arrow(844,506,945,506); R(957,300,540,355,WHITE,LINE,14); cap(967,313,520,'Commandes',32,TEAL); fleet(1002,380,['1.0','1.0','1.0'],138,115); arrow(1227,504,1227,538,V2); cap(967,547,520,'1.1 : « Merci pour votre commande »',26,V2); note(967,595,520,'P01 × 2 = 50,00 € dans les deux versions'); finish(128,'Même API, même Service, seule l’image du template Commandes change.')
header(129,'RollingUpdate : remplacer progressivement','Pour 3 réplicas, les valeurs par défaut 25 % donnent surge 1 et unavailable 0.')
panel()
for i,(title,vs,sub) in enumerate([('Avant',['1.0','1.0','1.0'],'3 anciens'),('Pendant (exemple)',['1.0','1.0','1.0','1.1'],'jusqu’à 4 non terminants'),('Après',['1.1','1.1','1.1'],'3 nouveaux')]):
 x=90+i*488; R(x,286,444,350,WHITE,LINE,13); cap(x+6,300,432,title,31,BLUE); fleet(x+13,392,vs,94,105); cap(x+6,530,432,sub,25,MUT)
 if i<2: arrow(x+447,465,x+482,465,BLUE,3)
finish(129,'Readiness et capacité guident le contrôleur ; aucune garantie zéro coupure.')
header(130,'Rollback : revenir à un template','Le Deployment garde des révisions de ses templates via les ReplicaSets.')
panel(); controller(95,296,440,120,'Deployment','Même UID'); L(315,416,315,461,BLUE,3); L(315,461,1027,461,BLUE,3)
for i,(v,x) in enumerate([('1.0',108),('1.1',775)]):
 arrow(x+250,461,x+250,482,BLUE,3); R(x,492,510,153,WHITE,TEAL if i==0 else V2,12,2); page(x+16,506,100,111); T(x+130,508,365,45,'ReplicaSet : '+v,32,INK,True); T(x+130,566,365,45,'Révision réelle à relever',24,MUT)
arrow(768,568,630,568,RED,4); cap(101,669,1398,'undo --to-revision : choisir le template vérifié, pas un numéro supposé',25,MUT); finish(130,'Rollback du template ≠ restauration de données, de Services ou du cluster.')
header(131,'À vous : contrôler les prérequis','VM dédiée ; deux images présentes sur chacun des trois nœuds.','TP')
cmd('bash check.sh start'); tp()
for i,(a,b) in enumerate([('État CloudShop','1 Catalogue / 3 Commandes 1.0'),('Cache des nœuds','Commandes 1.0 et 1.1'),('Stratégie actuelle','RollingUpdate 25 % / 25 %')]):
 check(135,437+i*93,18); T(173,410+i*93,440,51,a,30,INK,True); T(636,410+i*93,865,51,b,29,MUT)
finish(131,'Relever le snapshot et vérifier la collecte ; STOP si écart non résolu.')
header(132,'À vous : identifier la révision','Lire le Deployment, ses ReplicaSets et la révision actuelle, sans modifier.','TP')
cmd('kubectl rollout history deploy/commandes -n cloudshop'); tp(); controller(95,447,490,132,'Deployment','Révision actuelle'); arrow(595,511,720,511); R(733,419,758,240,WHITE,LINE,13); page(754,447,138,152); T(914,440,554,47,'RS actif : image 1.0',32,TEAL,True); T(914,499,554,46,'Noter REV et UID',29,INK,True); T(914,558,554,43,'Ne pas deviner le numéro',26,MUT); finish(132,'Conserver le numéro réellement affiché pour le retour arrière.')
header(133,'À vous : observer le trafic','Terminal C : échantillonnage séquentiel depuis Catalogue, 90 secondes.','TP')
cmd('bash traffic.sh'); tp(); pod(99,431,305,168,'Catalogue 1.0',c=BLUE); arrow(414,515,558,515,BLUE); R(572,434,914,168,WHITE,LINE,12); L(607,531,1452,531,LINE,4)
for i in range(9): C(629+i*98,531,10,TEAL if i<4 else V2)
T(610,454,839,41,'HTTP · version · instance · durée · erreur',29,INK,True); note(610,549,839,'Points illustratifs, pas résultats réels'); finish(133,'Lancer en fin de slide, juste avant set image ; conserver toutes les erreurs.')
header(134,'À vous : déclencher le rolling update','Terminal B : IMAGE = référence complète de la version 1.1 (fiche TP).','TP')
cmd('kubectl set image deploy/commandes commandes="$IMAGE" -n cloudshop'); tp(); fleet(107,452,['1.0','1.0','1.0'],123,128); arrow(526,515,694,515,BLUE); fleet(710,452,['1.1','1.1','1.1'],123,128); cap(111,617,1354,'get rs / get pods / rollout status : observer la convergence',28,MUT); finish(134,'La transition peut être rapide ; noter ce que vous voyez, sans inventer un mélange.')
header(135,'À vous : vérifier la version 1.1','Trois Pods Ready ne suffisent pas : vérifier leur identité et le résultat métier.','TP')
cmd('bash check.sh state 1.1'); tp(); fleet(108,457,['1.1','1.1','1.1'],125,125); arrow(532,520,678,520); R(692,423,802,231,WHITE,TEAL,14,3); cap(702,438,782,'Commande simulée',31,TEAL); cap(702,496,782,'50,00 € · HTTP 200 · version 1.1',32,INK); cap(702,557,782,'Merci pour votre commande',29,V2); finish(135,'Comparer les UID, Service et Catalogue au relevé initial ; attendre la fin du trafic.')
header(136,'À vous : retrouver la version dans les logs','Une requête 404 volontaire relie le nouveau Pod à son événement central.','TP')
cmd('bash check.sh logs 1.1'); tp(); verpod(108,448,192,145,'1.1'); arrow(310,518,432,518); page(445,445,170,145); arrow(625,518,748,518); T(615,556,145,35,'Collecte',19,MUT,True,'center'); R(761,421,730,236,WHITE,LINE,13); cap(771,437,710,'Receiver Fluentd',31,BLUE); T(788,493,683,44,'source_path / instance / marqueur',27,INK,True); T(788,553,683,42,'version = 1.1 · status = 404',28,V2,True); finish(136,'Preuve du marqueur exact ; si collecte indisponible, noter la limite.')
header(137,'À vous : vérifier la cible du retour','Utiliser REV notée au départ ; aucun undo avant vérification du template.','TP')
cmd('bash check.sh undo "$REV"'); tp(); R(105,430,581,228,WHITE,TEAL,13,3); page(125,451,139,155); T(280,443,390,45,'Ancien ReplicaSet',29,TEAL,True); T(280,499,390,43,'Image 1.0 · UID',27,INK); T(280,553,390,43,'Template vérifié',26,MUT); arrow(696,543,820,543); R(833,430,660,228,WHITE,LINE,13); cap(843,448,640,'Terminal C',31,BLUE); cap(843,511,640,'bash traffic.sh',29,INK); note(843,568,640,'Démarrer en fin de slide'); finish(137,'Si révision absente, ambiguë ou différente : STOP, diagnostic formateur.')
header(138,'À vous : revenir à la version 1.0','Terminal B : rollback ciblé du Deployment, puis attendre la convergence.','TP')
cmd('kubectl rollout undo deploy/commandes -n cloudshop --to-revision="$REV"'); tp(); fleet(107,452,['1.1','1.1','1.1'],123,128); arrow(526,515,694,515,RED); fleet(710,452,['1.0','1.0','1.0'],123,128); cap(111,617,1354,'rollout status · history · get rs · trafic mesuré',28,MUT); finish(138,'Le numéro de révision peut augmenter ; ne pas attendre les anciens UID de Pods.')
header(139,'À vous : vérifier le retour et conclure','Comparer état, commande, logs et mesures ; conserver CloudShop et Fluentd.','TP')
cmd('bash check.sh state 1.0'); tp(); fleet(106,447,['1.0','1.0','1.0'],112,121); arrow(489,507,609,507); R(623,412,870,253,WHITE,TEAL,14,3); cap(633,428,850,'État attendu',31,TEAL)
for i,s in enumerate(['Même Deployment · mêmes Services','Commande 50,00 € · message initial','Logs version 1.0 · erreurs éventuelles notées']): check(663,493+i*53,15); T(691,471+i*53,782,44,s,26,INK,True)
finish(139,'Prochaine étape : blue/green et canary, sans modifier la base avant contrôle.')
stem='J2-PM-02_S128-S139'; prs.core_properties.title='J2-PM-02 — Rolling update et rollback'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-PM-02</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
