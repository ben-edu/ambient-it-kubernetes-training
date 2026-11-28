"""J2-AM-03 native PPTX/SVG/HTML. python build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-AM-03').replace('JOUR 1','JOUR 2'),globals())

def panel(): R(65,235,1470,477,PALE,LINE,20)
def doc(x,y,w,h,title,key,val,c=BLUE):
 R(x,y,w,h,WHITE,c,14,3); P([(x+w-48,y),(x+w,y+48),(x+w-48,y+48)],SKY,c,2)
 cap(x+10,y+12,w-70,title,29,c); L(x+22,y+72,x+w-22,y+72,LINE,2)
 T(x+22,y+82,w-44,40,key,25,MUT,True); T(x+22,y+128,w-44,45,val,28,INK,True)
def browser(x,y,w,h,msg):
 R(x,y,w,h,WHITE,BLUE,14,3); R(x+12,y+12,w-24,35,INK,None,6); C(x+29,y+29,5,MINT); C(x+47,y+29,5,WHITE)
 T(x+25,y+58,w-50,48,'CloudShop (schéma)',30,BLUE,True); R(x+25,y+115,w-50,53,SKY,None,7); T(x+36,y+119,w-72,44,msg,27,INK,True)
 T(x+25,y+184,w-50,38,'Clavier  ·  25 €',25,MUT)
def lock(x,y,s=1):
 C(x+48*s,y+32*s,28*s,None,AMBER,6); R(x+9*s,y+35*s,78*s,65*s,'FFF3DE',AMBER,9*s,3); C(x+48*s,y+62*s,6*s,AMBER); L(x+48*s,y+67*s,x+48*s,y+81*s,AMBER,4)
def image(x,y,w,h):
 R(x,y,w,h,SKY,BLUE,14,3); cube(x+23,y+24,69,BLUE); T(x+111,y+15,w-125,48,'Image Catalogue',28,BLUE,True); T(x+111,y+62,w-125,40,'1.0 · inchangée',26,MUT)
def cmd(s): term(65,235,1470,103,s,31 if len(s)<65 else 27)

header(86,'Même image, autre configuration','CloudShop lit SHOP_MESSAGE au démarrage ; inutile de reconstruire son image.')
panel(); image(94,276,457,123); doc(94,453,457,190,'ConfigMap','SHOP_MESSAGE','Message de formation'); arrow(559,337,719,440,BLUE,4); arrow(559,547,719,463,TEAL,4)
pod(730,362,322,183,'Catalogue',c=BLUE); arrow(1062,454,1116,454,BLUE,4); browser(1125,330,378,262,'Message de formation')
cap(715,615,782,'Schéma : même image, configuration injectée',24,MUT); finish(86,'Le code reste le même ; la valeur vient de l’extérieur.')

header(87,'Variable ou fichier ?','Deux modes d’injection ; leurs mises à jour ne se comportent pas pareil.')
panel(); doc(100,385,407,195,'ConfigMap','clé : SHOP_MESSAGE','valeur non sensible'); L(515,482,626,482,TEAL,4); L(626,350,626,590,TEAL,4); arrow(626,350,730,350); arrow(626,590,730,590)
R(742,267,755,178,WHITE,BLUE,16,3); cap(750,278,739,'Variable d’environnement',31,BLUE); T(770,331,690,44,'Valeur fournie au démarrage du conteneur',26,INK); T(770,382,690,40,'Changement : remplacer le Pod',25,MUT,True)
R(742,484,755,185,WHITE,TEAL,16,3); cap(750,494,739,'Volume monté en fichier',31,TEAL); T(770,549,690,43,'Mise à jour projetée avec un délai possible',26,INK); T(770,599,690,40,'L’application doit relire ; pas avec subPath',25,MUT,True)
finish(87,'Dans CloudShop, nous testons la variable d’environnement.')

header(88,'Secret : sensible, pas magique','Un objet distinct pour les données sensibles ; base64 n’est pas du chiffrement.')
panel(); R(92,296,423,324,WHITE,AMBER,16,3); lock(247,334,1.1); cap(100,453,407,'Secret',34,AMBER); cap(100,511,407,'LAB_TOKEN (fictif)',25,MUT); arrow(524,455,650,455,AMBER,4)
R(661,296,425,324,WHITE,LINE,16); cap(673,312,401,'Accès à contrôler',30); cap(673,375,401,'RBAC · moindre privilège',24,MUT); cap(673,427,401,'Chiffrement au repos',24,MUT); cap(673,479,401,'Pas de valeur dans les logs',24,MUT); cap(673,541,401,'Pas de vrai secret dans Git',24,RED)
arrow(1096,455,1171,455,AMBER,4); R(1182,330,315,251,WHITE,AMBER,15,3); cube(1299,355,80,AMBER); cap(1190,458,299,'Pod de test isolé',27,INK); cap(1190,507,299,'Env + fichier',25,MUT)
finish(88,'Dans ce TP : une valeur factice, jamais un identifiant réel.')

header(89,'À vous : relever le point de départ','Terminal B · garde dédiée · fermer le tunnel Catalogue s’il est actif.','TP')
cmd('bash guard-start.sh'); R(65,375,1470,337,PALE,LINE,20); image(100,421,475,123); arrow(585,482,697,482,BLUE,4); browser(710,407,779,256,'Bienvenue dans CloudShop'); cap(100,577,475,'bash show-message.sh',28,BLUE); finish(89,'Relever message, version, noms et imageID avant toute modification.')

header(90,'À vous : injecter la ConfigMap','Créer A, puis référencer sa clé dans le Deployment Catalogue.','TP')
cmd('kubectl create --save-config -f config-a.yaml'); R(65,375,1470,337,PALE,LINE,20); doc(95,425,451,202,'cloudshop-config','SHOP_MESSAGE','CloudShop - Jour 2 A'); arrow(556,520,666,520); R(678,417,819,226,WHITE,LINE,16); cap(692,428,791,'Deployment Catalogue : env.valueFrom',27,BLUE); T(702,490,771,42,'configMapKeyRef.name: cloudshop-config',26,INK,False,'left','Consolas'); T(702,544,771,42,'key: SHOP_MESSAGE',26,INK,False,'left','Consolas'); cap(692,592,791,'Attendre le rollout ; lire /info',24,MUT); finish(90,'La fiche donne le patch ciblé ; aucune reconstruction d’image.')

header(91,'À vous : changer A en B','Modifier uniquement l’objet ConfigMap, puis relire le Pod actuel.','TP')
cmd('kubectl apply -f config-b.yaml'); R(65,375,1470,337,PALE,LINE,20); doc(95,425,502,202,'ConfigMap actualisée','SHOP_MESSAGE','CloudShop - Jour 2 B'); arrow(607,520,760,520,RED,4); cross(684,520,22); browser(779,407,708,256,'CloudShop - Jour 2 A'); finish(91,'Prédire : le processus déjà démarré conserve A si le Pod reste le même.')

header(92,'À vous : faire prendre effet à B','Le nouveau Pod relit la configuration au démarrage.','TP')
cmd('kubectl rollout restart deploy/catalogue -n cloudshop'); R(65,375,1470,337,PALE,LINE,20); pod(97,442,317,178,'Catalogue A',c=BLUE); arrow(426,531,580,531,BLUE,4); pod(593,442,317,178,'Catalogue B',c=BLUE); arrow(920,531,1017,531,BLUE,4); browser(1029,407,458,256,'CloudShop - Jour 2 B'); finish(92,'Comparer les noms, imageID et message après rollout ; pas de garantie zéro coupure.')

header(93,'À vous : créer un Secret fictif','La valeur de démonstration n’est pas un mot de passe utilisable.','TP')
cmd('kubectl create secret generic ...'); R(65,375,1470,337,PALE,LINE,20); R(100,426,505,224,WHITE,AMBER,16,3); lock(306,444,.8); cap(108,544,489,'LAB_TOKEN',30,AMBER); cap(108,593,489,'Valeur factice connue',25,MUT); arrow(617,538,759,538,AMBER,4); R(771,426,716,224,WHITE,LINE,16); cap(783,438,692,'Vérifier sans afficher la valeur',29); term(790,504,678,102,'kubectl get secret -n cloudshop',26); cap(783,610,692,'Commande complète dans la fiche',24,MUT); finish(93,'Ne jamais copier une valeur réelle dans la commande ou dans Git.')

header(94,'À vous : vérifier l’injection','Un Pod temporaire lit la même valeur fictive par env et par fichier.','TP')
cmd('kubectl create -f secret-probe.yaml'); R(65,375,1470,337,PALE,LINE,20); R(100,439,359,182,WHITE,AMBER,16,3); lock(130,473,.9); T(235,463,212,44,'Secret',31,AMBER,True); T(235,515,212,44,'LAB_TOKEN',25,MUT); L(469,530,594,530,AMBER,4); L(594,461,594,607,AMBER,4); arrow(594,461,715,461,AMBER,4); arrow(594,607,715,607,AMBER,4)
R(727,402,760,275,WHITE,LINE,16); cap(739,410,736,'Pod cloudshop-secret-probe',29); T(755,456,700,45,'secretKeyRef → variable',28,INK,True); T(755,511,700,45,'Volume Secret → fichier',28,INK,True); cap(739,593,736,'Attendu : SECRET_INJECTION_PASS',27,TEAL); finish(94,'Lire les logs et la phase Succeeded ; aucune valeur affichée.')

header(95,'À vous : retrouver l’état initial','Retirer la référence, attendre, puis nettoyer les seuls objets de ce TP.','TP')
cmd('kubectl set env deploy/catalogue SHOP_MESSAGE- -n cloudshop'); R(65,375,1470,337,PALE,LINE,20); browser(100,416,651,256,'Bienvenue dans CloudShop'); arrow(763,544,852,544,TEAL,4); R(864,414,623,259,WHITE,LINE,16); cap(877,428,597,'Contrôles avant J2-AM-04',29); check(908,500,17); T(939,477,524,46,'Catalogue 1/1 · Commandes 3/3',26,INK,True); check(908,553,17); T(939,530,524,46,'Deux Services · commande simulée',26,INK,True); check(908,606,17); T(939,583,524,46,'Objets temporaires retirés',26,INK,True); finish(95,'Ne pas réappliquer le manifeste J1 complet : il ramènerait Commandes à 1.')

stem='J2-AM-03_S86-S95'; prs.core_properties.title='J2-AM-03 — ConfigMaps et Secrets'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-AM-03</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
