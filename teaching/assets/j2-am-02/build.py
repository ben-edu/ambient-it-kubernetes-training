"""J2-AM-02 — native editable PPTX + SVG/HTML. Run: python build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-AM-02').replace('JOUR 1','JOUR 2'),globals())

def tag(x,y,w,s,c=TEAL):
 P([(x,y),(x+w-20,y),(x+w,y+23),(x+w-20,y+46),(x,y+46)],WHITE,c,2); C(x+13,y+23,4,c); T(x+25,y+3,w-43,40,s,24,c,True,'center')
def mini(x,y,w,h,label,lab,c=TEAL):
 R(x,y,w,h,WHITE,c,14,3); cube(x+16,y+18,50,c); T(x+76,y+8,w-90,44,label,26,INK,True); tag(x+76,y+58,w-90,lab,c)
def doc(x,y,c=BLUE):
 R(x,y,74,96,WHITE,c,8,3); P([(x+49,y),(x+74,y+25),(x+49,y+25)],SKY,c,2)
 for i in range(3): L(x+15,y+40+i*15,x+59,y+40+i*15,c,3)

header(79,'Running ne veut pas dire Ready','La phase du Pod et l’état de préparation sont deux informations différentes.')
R(65,235,1470,477,PALE,LINE,20)
for i,(label,sub,c) in enumerate([('Pending','En attente',AMBER),('Running','En cours d’exécution',TEAL),('Succeeded / Failed','Phase terminale',MUT)]):
 x=94+i*493; R(x,278,427,172,WHITE,LINE,16); C(x+60,350,34,SKY if i!=1 else MINT); cube(x+36,326,48,c); T(x+108,299,301,43,label,29,INK,True); T(x+108,355,301,41,sub,24,MUT)
 if i<2: arrow(x+433,364,x+482,364,MUT,3)
cap(80,459,1440,'Trajectoire possible, non exhaustive (Unknown existe aussi)',24,MUT)
for i,(label,desc,c) in enumerate([('READY 0/1','Le Pod peut être Running',RED),('READY 1/1','Le conteneur est prêt',TEAL)]):
 x=95+i*741; R(x,523,685,130,WHITE,c,14,3); (cross if i==0 else check)(x+49,588,21); T(x+85,537,580,46,label,36,c,True); T(x+85,591,580,40,desc,25,MUT)
finish(79,'Ready ne suffit pas à prouver le succès de toutes les requêtes métier.')

header(80,'Les labels : organiser sans déplacer','Une étiquette clé=valeur ; un selector retrouve les objets correspondants.')
R(65,235,1470,477,PALE,LINE,20)
R(93,288,420,336,WHITE,LINE,16); cap(105,300,396,'Selector',30,INK); C(303,406,53,SKY); C(290,394,24,None,BLUE,5); L(308,413,333,438,BLUE,7); tag(133,503,340,'app=commandes')
for i,n in enumerate(['A','B','C']):
 y=264+i*135; mini(845,y,620,116,'Pod Commandes '+n,'app=commandes'); L(516,469,715,469,TEAL,3); L(715,469,715,y+58,TEAL,3); arrow(715,y+58,837,y+58,TEAL,3)
R(93,641,420,45,SKY,BLUE,8,2); cap(96,642,414,'app=catalogue : non sélectionné',23,BLUE)
finish(80,'Même label pour plusieurs Pods ; le nom de chaque Pod reste distinct.')

header(81,'À vous : retrouver les Pods par label','Prédire le nombre de résultats avant de filtrer.','TP')
term(65,235,1470,99,'kubectl get pods -n cloudshop --show-labels',32)
term(65,350,1470,99,'kubectl get pods -n cloudshop -l app=commandes',32)
R(65,473,1470,239,PALE,LINE,18)
for i,n in enumerate(['Catalogue','Commandes A','Commandes B','Commandes C']):
 x=90+i*364; c=BLUE if i==0 else TEAL; R(x,503,333,145,WHITE,c,14,2); cube(x+18,518,47,c); T(x+78,512,242,40,n,25,INK,True); tag(x+18,576,297,'app=catalogue' if i==0 else 'app=commandes',c)
 if i==0: C(x+312,513,13,MUT); L(x+305,513,x+319,513,WHITE,3)
 else: check(x+312,513,13)
cap(80,665,1440,'Sélection attendue : 3 Commandes ; noms réels à relever',26,MUT)
finish(81,'-l sélectionne ; --show-labels affiche. Aucun label modifié.')

header(82,'À vous : inspecter un Pod précis','Choisir un nom réel dans la liste précédente ; le garder pour la suite.','TP')
term(65,235,1470,103,'kubectl describe pod "$POD" -n cloudshop',35)
R(65,375,1470,337,PALE,LINE,20)
R(94,408,357,260,WHITE,TEAL,17,3); cap(102,421,341,'Pod Commandes',30,TEAL); cube(222,477,100,TEAL); cap(102,617,341,'Nom réel choisi',26,MUT)
arrow(461,539,555,539,TEAL,5)
for i,(title,sub) in enumerate([('Identité','Name · Node · Labels'),('Conteneur','Image · State · Ready'),('Diagnostic','Conditions · Events')]):
 x=575+i*309; R(x,422,287,226,WHITE,LINE,14); doc(x+105,438); cap(x,545,287,title,28,INK); cap(x,590,287,sub,22,MUT)
finish(82,'describe détaille l’objet et les événements disponibles.')

header(83,'À vous : lire les logs du conteneur','Lire un petit échantillon de la sortie standard et des erreurs.','TP')
term(65,235,1470,103,'kubectl logs "$POD" -n cloudshop --tail=5',34)
R(65,375,1470,337,PALE,LINE,20)
pod(105,459,350,180,'Commandes'); arrow(465,547,610,547,TEAL,5)
R(625,414,876,258,WHITE,LINE,16); cap(640,425,846,'Champs des logs CloudShop (schéma)',29,INK)
for i,(label,value) in enumerate([('component / instance','Quel conteneur / quelle instance ?'),('method / path / status','Quelle requête / quel résultat ?'),('duration_ms','Combien de temps côté application ?')]):
 y=482+i*55; R(646,y,834,47,PALE,None,6); T(657,y+3,319,41,label,23,TEAL,True); T(984,y+3,482,41,value,22,INK)
finish(83,'Une ligne /health n’est pas une preuve de commande métier.')

header(84,'À vous : exécuter une commande','kubectl exec lance un processus dans le conteneur ciblé.','TP')
term(65,235,1470,103,'kubectl exec "$POD" -n cloudshop -- cat /app/VERSION',30)
R(65,375,1470,337,PALE,LINE,20)
R(97,457,354,174,WHITE,LINE,14); cap(104,470,340,'Terminal B',30); term(113,527,322,83,'kubectl exec',27)
arrow(460,544,583,544,TEAL,5)
R(600,415,564,255,WHITE,TEAL,16,3); cap(608,425,548,'Pod Commandes',28,TEAL); R(631,484,501,155,MINT,TEAL,12,2); cube(651,525,59,TEAL); doc(733,505,TEAL); T(827,505,292,46,'/app/VERSION',26,INK,True); T(827,557,292,44,'Fichier de version',23,MUT)
arrow(1174,544,1250,544,TEAL,5); R(1261,478,222,132,WHITE,LINE,14); cap(1261,494,222,'Attendu',25,MUT); cap(1261,541,222,'1.0',41,TEAL)
finish(84,'-- sépare les options kubectl de la commande exécutée.')

header(85,'À vous : relier selector et Service','Comparer les labels sélectionnés avec le selector du Service.','TP')
term(65,235,1470,103,'kubectl describe svc commandes -n cloudshop',34)
R(65,375,1470,337,PALE,LINE,20)
R(95,437,391,213,WHITE,TEAL,16,3); cap(103,449,375,'Service commandes',28,TEAL); tag(126,510,329,'app=commandes'); cap(103,590,375,'Selector',25,MUT)
for i,n in enumerate(['A','B','C']):
 y=399+i*98; R(983,y,490,80,WHITE,TEAL,12,2); cube(1000,y+15,45,TEAL); T(1060,y+4,400,34,'Pod Commandes '+n,25,INK,True); T(1060,y+39,400,35,'app=commandes',22,TEAL)
 L(492,543,735,543,TEAL,3); L(735,543,735,y+40,TEAL,3); arrow(735,y+40,975,y+40,TEAL,3)
cap(502,658,464,'Comparer aussi les EndpointSlices',23,MUT)
finish(85,'Un label correspondant ne garantit pas à lui seul un endpoint prêt.')

stem='J2-AM-02_S79-S85'; prs.core_properties.title='J2-AM-02 — Pods, interaction et Labels'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-AM-02</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
