"""J3-PM-05: 8 editable slides + SVG/HTML. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-PM-05').replace('JOUR 1','JOUR 3'),globals())
def panel(): R(65,235,1470,477,PALE,LINE,20)
def node(x,y,w,h,title,sub,c=TEAL):
 R(x,y,w,h,WHITE,c,12,3); symbol(x+18,y+28,title,c); T(x+80,y+10,w-92,43,title,30,c,True); T(x+80,y+55,w-92,40,sub,23,MUT)
def symbol(x,y,title,c):
 if title=='kubectl':
  R(x,y,49,42,INK,None,4); L(x+8,y+12,x+16,y+20,WHITE,3); L(x+16,y+20,x+8,y+28,WHITE,3); L(x+22,y+28,x+37,y+28,WHITE,3)
 elif title=='API server': helm(x+25,y+25,25)
 elif title=='Contrôleurs':
  C(x+25,y+25,17,None,c,3); arrow(x+9,y+8,x+36,y+8,c,3); arrow(x+41,y+42,x+14,y+42,c,3)
 elif title=='Scheduler':
  R(x+2,y+2,46,46,None,c,4,3); L(x+2,y+20,x+48,y+20,c,3); L(x+19,y+20,x+19,y+48,c,3); check(x+35,y+34,8)
 elif title=='Kubelet + runtime':
  R(x,y,49,49,INK,None,5); R(x+7,y+6,35,15,None,WHITE,2); R(x+7,y+27,35,15,None,WHITE,2); C(x+12,y+13,2,MINT); C(x+12,y+34,2,MINT)
 elif title in ('Service','EndpointSlice'):
  C(x+25,y+10,7,c); L(x+25,y+17,x+25,y+26,c,3); L(x+8,y+26,x+42,y+26,c,3)
  for dx in (8,25,42): L(x+dx,y+26,x+dx,y+40,c,3); C(x+dx,y+43,5,c)
 elif title=='Catalogue':
  R(x+8,y+16,33,30,None,c,4,3); L(x+17,y+16,x+17,y+8,c,3); L(x+17,y+8,x+32,y+8,c,3); L(x+32,y+8,x+32,y+16,c,3)
 elif title in ('Stockage / DB','État et données'):
  R(x+4,y+11,41,31,WHITE,c,0,3); C(x+24,y+12,20,WHITE,c,3); R(x+4,y+13,41,17,WHITE,None); L(x+4,y+12,x+4,y+42,c,3); L(x+45,y+12,x+45,y+42,c,3); L(x+4,y+42,x+45,y+42,c,3)
 elif title in ('Observabilité','Observer'):
  L(x+3,y+43,x+48,y+43,c,3); L(x+3,y+43,x+3,y+3,c,3); L(x+8,y+34,x+20,y+18,c,3); L(x+20,y+18,x+30,y+29,c,3); L(x+30,y+29,x+46,y+7,c,3)
 elif title=='GitOps / CloudShop':
  L(x+12,y+6,x+12,y+43,c,3); L(x+12,y+29,x+37,y+17,c,3); C(x+12,y+6,5,c); C(x+12,y+43,5,c); C(x+37,y+17,5,c)
 else: cube(x,y,49,c)
def neutral_pod(x,y,w,h,name):
 R(x,y,w,h,WHITE,TEAL,16,3); R(x+12,y+38,w-24,h-50,MINT,None,10); cap(x,y,w,'Pod',22,TEAL); cube(x+w/2-24,y+48,48,TEAL); cap(x+4,y+h-45,w-8,name,24,TEAL)
def tp(cmd): term(65,235,1470,103,cmd,32); R(65,375,1470,337,PALE,LINE,20)
def doc(x,y,w,h,c=BLUE):
 R(x,y,w,h,WHITE,c,9,3)
 for i in range(3): L(x+22,y+37+i*29,x+w-22,y+37+i*29,c,3)
header(241,'Qui fait quoi dans Kubernetes ?','Le plan de contrôle décrit et coordonne ; le nœud exécute.')
panel(); node(105,330,300,110,'kubectl','client API',BLUE); arrow(415,385,525,385,BLUE)
node(540,330,385,110,'API server','état des objets',BLUE); node(1040,270,440,110,'Contrôleurs','réconciliation',TEAL); arrow(935,360,1025,325,TEAL); arrow(1040,367,935,402,TEAL)
node(1040,435,440,110,'Scheduler','choix du nœud',BLUE); arrow(925,407,1025,461,BLUE); arrow(1025,491,925,431,BLUE,3)
node(540,565,510,110,'Kubelet + runtime','exécution sur le nœud',TEAL); arrow(715,450,715,550,TEAL); arrow(755,550,755,450,TEAL,3)
cap(108,638,385,'Rôles, pas processus séparés',23,MUT); finish(241,'kubectl ne lance pas directement le conteneur.')
header(242,'Suivre le chemin d’une commande','Les règles réseau s’appuient sur les destinations rapportées.')
panel(); node(105,380,310,110,'Catalogue','client / DNS',BLUE); arrow(425,435,490,435,BLUE)
node(505,380,315,110,'Service','IP stable',TEAL); arrow(830,435,1120,435,TEAL); neutral_pod(1135,330,350,210,'Commandes')
cap(830,364,290,'dataplane / règles',24,TEAL); node(760,560,420,105,'EndpointSlice','info. destinations',BLUE); arrow(970,550,970,453,BLUE,3); cap(105,645,620,'Schéma conceptuel, pas état observé',24,MUT); cap(1185,585,300,'proxy selon config.',22,MUT); finish(242,'Service présent et endpoint prêt ne prouvent pas le succès métier.')
header(243,'Un symptôme n’est pas une cause','Exemple hypothétique : le Catalogue ne joint plus Commandes.')
panel()
for i,(a,b,c) in enumerate([('Symptôme','observer',RED),('Hypothèses','expliquer',BLUE),('Preuves','vérifier',TEAL),('Action','cibler',AMBER),('Contrôle','confirmer',TEAL)]):
 x=99+i*292; C(x+123,380,62,WHITE,c,4)
 if i==0: cross(x+123,380,30)
 elif i==2: C(x+112,370,23,None,c,5); L(x+130,388,x+153,410,c,6)
 elif i==4: check(x+123,380,29)
 elif i==1: T(x+92,344,62,70,'?',54,c,True,'center')
 else: L(x+105,398,x+142,361,c,10); C(x+142,361,14,None,c,5); C(x+105,398,7,c)
 cap(x,472,246,a,29,c); cap(x,520,246,b,24,MUT)
 if i<4: arrow(x+205,380,x+273,380,c,4)
cap(110,640,1380,'Objets · événements · logs · métriques · traces',28,MUT); finish(243,'Pas de suppression, redémarrage ou scale sans preuve.')
header(244,'À vous : observer le chemin','Comparer sélecteur, labels et destinations ; aucune panne provoquée.','TP')
tp('bash diagnostic.sh inspect'); node(112,436,365,120,'Service','selector',BLUE); L(487,495,609,495,MUT,3); cap(480,448,130,'association',19,MUT)
node(620,436,390,120,'EndpointSlice','targetRef / ready ?',TEAL); L(1020,495,1140,495,MUT,3); cap(1015,448,130,'référence',20,MUT); neutral_pod(1155,414,340,193,'Pod cible')
cap(115,641,1370,'Comparer les objets : liens d’information, pas trajet réseau',26,MUT); finish(244,'Comparer les sorties réellement obtenues, sans modifier.')
header(245,'À vous : construire un diagnostic','Les événements et redémarrages donnent des indices, pas une cause.','TP')
tp('bash diagnostic.sh events'); doc(150,421,210,200,BLUE); cap(110,625,290,'Raisons / compteurs',25,BLUE)
arrow(395,510,515,510,TEAL); R(535,425,910,207,WHITE,TEAL,12,2); T(563,444,850,42,'Cas historique K3D-04a puis K3D-04b',29,TEAL,True); T(563,501,850,41,'30 succès / 1 Pod → 9 + 12 + 9',31,INK,True); T(563,558,850,41,'Quelle lecture avant une action ?',28,MUT)
finish(245,'Historique daté ≠ panne actuelle ; exit 137 seul ne prouve pas OOM.')
header(246,'À vous : préserver l’état final','Relire la chaîne de contrôles existante, si le temps le permet.','TP')
tp('bash diagnostic.sh final'); node(105,462,430,110,'Stockage / DB','5 PVC/PV · 7Gi demandés',TEAL); node(585,462,430,110,'Observabilité','signaux séparés',BLUE); node(1065,462,430,110,'GitOps / CloudShop','8 sessions conservées',TEAL)
cap(110,640,1380,'À vérifier : verdict réel, tunnel fermé, aucun nouveau workload',25,MUT); finish(246,'Préserver le créneau QCM et satisfaction, même si le contrôle reste partiel.')
header(247,'Évaluation individuelle','QCM de validation des acquis dans Digiforma.','QCM')
panel(); doc(170,305,320,305,BLUE)
for i in range(4): C(660,336+i*75,14,WHITE,TEAL,3); L(698,336+i*75,1345,336+i*75,MUT,3)
cap(125,645,1340,'Une seule réponse par question · vérifier l’enregistrement',30,MUT); finish(247,'Ne pas projeter le corrigé ni les résultats individuels.')
header(248,'Ce que nous retenons','Bilan, satisfaction à chaud et ressources à conserver.','BILAN')
panel(); node(105,355,440,120,'Application','conteneurs → cluster',BLUE); arrow(555,415,625,415,TEAL)
node(640,355,440,120,'État et données','réconciliation / volumes',TEAL); arrow(1090,415,1130,415,TEAL); node(1145,355,350,120,'Observer','preuves / limites',BLUE)
R(105,540,1390,106,WHITE,TEAL,10,2); cap(105,551,1390,'Questionnaire de satisfaction avant 17h',34,TEAL); cap(105,596,1390,'Conserver les supports autorisés, jamais les secrets',26,MUT)
finish(248,'Merci — diagnostiquer avant de modifier.')
stem='J3-PM-05_S241-S248'; prs.core_properties.title='J3-PM-05 — Diagnostic et évaluation'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-PM-05</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
