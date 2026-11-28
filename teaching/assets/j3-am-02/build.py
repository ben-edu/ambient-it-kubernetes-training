"""J3-AM-02 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-AM-02').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'; OCHRE='B47D28'; SAND='FBEEE2'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def disk(x,y,w,h,c=TEAL):
 R(x,y,w,h,WHITE,c,12,3)
 for i in range(3): L(x+12,y+h*(.25+i*.20),x+w-12,y+h*(.25+i*.20),c,3)
 C(x+w-16,y+h-14,6,c)
def doc(x,y,c=TEAL):
 R(x,y,67,84,WHITE,c,5,2); P([(x+45,y),(x+67,y+22),(x+45,y+22)],PALE,c,2)
 for i in range(3): L(x+12,y+36+i*12,x+54,y+36+i*12,c,2)
def objbox(x,y,w,h,t,s,c=TEAL):
 R(x,y,w,h,WHITE,c,14,3); cap(x,y+12,w,t,32,c); cap(x,y+65,w,s,24,MUT)
def tp(cmd): term(65,235,1470,103,cmd,32 if len(cmd)<65 else 26); R(65,375,1470,337,PALE,LINE,20)
def vol(x,y,w,t,s,c=TEAL):
 R(x,y,w,120,WHITE,c,12,2); disk(x+19,y+18,75,84,c); T(x+113,y+14,w-125,44,t,29,c,True); T(x+113,y+63,w-125,42,s,23,MUT)
header(166,'PV, PVC : demander et monter','Le PVC est la demande ; le PV représente le stockage disponible.')
panel(); objbox(91,339,365,136,'Pod','volumeMount : /data',BLUE); arrow(467,405,560,405,BLUE,4); objbox(573,339,373,136,'PVC','1Gi · ReadWriteOnce',PURPLE); arrow(958,405,1049,405,PURPLE,4); vol(1060,339,444,'PV','stockage réel associé'); L(1282,459,1282,521,TEAL,4); arrow(1282,521,1282,550,TEAL,4); disk(1197,560,170,103); cap(91,543,855,'Pod et PVC : namespace · PV : portée cluster',26,MUT); cap(91,592,855,'Le binding relie une demande à un volume.',26,PURPLE); finish(166,'Le Pod référence le PVC ; il ne choisit pas directement le disque.')
header(167,'Quand le volume est-il créé ?','Provisionnement dynamique avec local-path et WaitForFirstConsumer.')
panel(); objbox(98,303,420,130,'StorageClass','local-path · provisioner',PURPLE); arrow(529,368,642,368,PURPLE,4); objbox(653,303,402,130,'PVC Pending','pas de consommateur',OCHRE); R(1121,303,377,130,WHITE,BLUE,14,3); cap(1121,316,377,'Pod créé',31,BLUE); cap(1121,372,377,'référence le PVC',24,MUT); arrow(1111,368,1064,368,BLUE,4); L(854,435,854,491,TEAL,4); arrow(854,491,854,522,TEAL,4); vol(613,534,482,'PV Bound','sur le nœud choisi'); cap(98,562,475,'Provisioner local-path',26,TEAL); cap(98,603,475,'crée le stockage local',24,MUT); cap(1115,560,389,'Binding PVC ↔ PV',26,PURPLE); finish(167,'Pending avant le premier Pod est attendu dans ce scénario.')
header(168,'Persistant ne veut pas dire répliqué','RWO : lecture-écriture sur un seul nœud ; Delete : attention au PVC.')
panel(); R(92,274,968,380,WHITE,BLUE,16,3); cap(92,286,968,'Une VM — trois nœuds logiques',32,BLUE)
for i,t in enumerate(['server','agent 0','agent 1']):
 x=120+i*303; R(x,352,275,252,SKY,BLUE,12,2); cap(x,367,275,t,28,BLUE)
 if i==1:
  R(x+51,416,173,92,WHITE,TEAL,12,2); cube(x+66,439,45,TEAL); T(x+119,431,95,60,'Pod',27,TEAL,True); L(x+137,508,x+137,523,TEAL,3); disk(x+92,525,90,64,TEAL)
 else: cap(x,470,275,'Sans ce volume',24,MUT)
R(1080,274,426,380,WHITE,RED,16,3); cap(1080,286,426,'Reclaim : Delete',31,RED); doc(1260,352,RED); cap(1080,450,426,'Suppression du PVC',26,RED); arrow(1293,496,1293,530,RED,4); cap(1080,553,426,'Risque de perte',29,RED); cap(92,668,1410,'1Gi demandé ≠ quota garanti · RWO ≠ un seul Pod · pas de HA physique',26,MUT); finish(168,'Nous remplaçons uniquement le Pod de test, jamais son PVC.')
header(169,'À vous : créer la demande','Namespace dédié cloudshop-volumes ; garde de reprise et cache vérifiés.','TP')
tp('bash volume.sh claim "$SESSION" "$VSESSION"'); objbox(108,433,423,143,'PVC data-volumes','local-path · 1Gi · RWO',PURPLE); arrow(542,507,663,507,PURPLE,4); R(675,433,809,143,WHITE,OCHRE,14,3); cap(675,445,809,'Pending : aucun consommateur',32,OCHRE); cap(675,505,809,'Aucun PV attendu à cette étape',26,MUT); cap(108,643,1376,'Lire pvc.yaml ; confirmation CREER VOLUMES ; relever UID du PVC.',26,MUT); finish(169,'Ne pas corriger Pending en changeant la StorageClass.')
header(170,'À vous : monter deux volumes','Deployment de test, un Pod, aucune exposition réseau.','TP')
tp('bash volume.sh deploy "$SESSION" "$VSESSION"'); R(101,409,1388,249,WHITE,BLUE,14,3); cap(101,420,1388,'Pod de test — image Catalogue utilisée comme runtime Python',29,BLUE); R(125,484,351,133,SKY,BLUE,12); cap(125,499,351,'Conteneur test',29,BLUE); cap(125,551,351,'volumeMounts',25,MUT); arrow(488,526,695,507,TEAL,4); arrow(488,577,695,606,RED,4); R(707,467,758,84,WHITE,TEAL,10,2); disk(728,478,76,61,TEAL); T(825,479,253,59,'/data',29,TEAL,True); T(1083,479,360,59,'PVC data-volumes',25,MUT); R(707,562,758,84,WHITE,RED,10,2); disk(728,573,76,61,RED); T(825,574,253,59,'/temporaire',29,RED,True); T(1083,574,360,59,'emptyDir',25,MUT); finish(170,'Deux montages distincts dans le même Pod ; pas de serveur HTTP.')
header(171,'À vous : vérifier le binding','Attendre le vrai Pod Ready et vérifier la chaîne PVC → PV → nœud.','TP')
tp('bash volume.sh bound "$SESSION" "$VSESSION"'); objbox(99,438,417,131,'PVC Bound','UID et volumeName',PURPLE); arrow(527,502,622,502,PURPLE,4); vol(632,438,430,'PV Bound','claimRef · UID'); arrow(1073,502,1155,502,TEAL,4); pod(1167,425,318,160,'Pod Ready'); cap(99,644,1386,'Relever nom/UID du Pod, du PVC et du PV, nœud et affinité.',26,MUT); finish(171,'BOUND_BEFORE : le relevé initial doit être réel, pas une valeur d’exemple.')
header(172,'À vous : écrire deux fichiers','Même marqueur unique dans les deux volumes ; lecture immédiate.','TP')
tp('bash volume.sh write "$SESSION" "$VSESSION"');
for i,(t,s,c) in enumerate([('/data/marker.txt','PVC',TEAL),('/temporaire/marker.txt','emptyDir',RED)]):
 x=102+i*705; R(x,420,681,244,WHITE,c,14,3); cap(x,435,681,t,31,c); doc(x+62,514,c); T(x+158,512,500,49,'CLOUDSHOP-…',32,c,True); T(x+158,566,500,44,s+' · même marqueur',26,MUT)
finish(172,'FILES_WRITE : les deux fichiers doivent être lus avant suppression.')
header(173,'À vous : remplacer un seul Pod','Relever le vrai nom/UID et confirmer la suppression normale.','TP')
tp('bash volume.sh replace "$SESSION" "$VSESSION"'); pod(112,438,346,175,'Ancien Pod','missing'); arrow(474,525,645,525,BLUE,4); objbox(655,438,410,142,'ReplicaSet','consigne : 1',BLUE); arrow(1076,510,1150,510,BLUE,4); pod(1160,438,330,175,'Nouveau Pod'); cap(112,652,1378,'SUPPRIMER + nom réel · un seul delete · jamais le PVC.',26,MUT); finish(173,'Le script refuse une nouvelle tentative ; conserver les sorties si échec.')
header(174,'À vous : comparer les fichiers','Nouveau Pod, même PVC/PV ; relever les données réellement présentes.','TP')
tp('bash volume.sh verify "$SESSION" "$VSESSION"'); R(99,417,680,246,WHITE,TEAL,14,3); cap(99,430,680,'/data/marker.txt',31,TEAL); doc(157,503,TEAL); T(254,496,500,48,'Marqueur identique',30,TEAL,True); T(254,554,500,44,'Même PVC et même PV',26,MUT); R(801,417,693,246,WHITE,RED,14,3); cap(801,430,693,'/temporaire/marker.txt',30,RED); cross(875,542,29); T(930,496,535,48,'Fichier absent',30,RED,True); T(930,554,535,44,'emptyDir du nouveau Pod',26,MUT); finish(174,'Attendu : PERSISTENCE_FILES_MATCH. Ne pas recopier l’attendu comme preuve.')
header(175,'À vous : conserver la preuve','Contrôler l’état final et préparer StatefulSet sans supprimer le PVC.','TP')
tp('bash volume.sh final "$SESSION" "$VSESSION"'); R(99,414,655,247,WHITE,TEAL,14,3); cap(99,430,655,'cloudshop-volumes',31,TEAL); pod(134,490,216,145,'Pod actuel'); arrow(363,560,462,560,TEAL,4); disk(478,504,145,116); cap(459,621,183,'PVC / PV',24,TEAL); R(778,414,716,247,WHITE,BLUE,14,3); cap(778,430,716,'Base CloudShop inchangée',31,BLUE); cap(778,499,716,'Argo CD + GitOps + Fluentd',27,MUT); cap(778,562,716,'Session, UID, fichiers conservés',26,TEAL); finish(175,'Suite : identité stable avec StatefulSet, dans un autre namespace.')
stem='J3-AM-02_S166-S175'; prs.core_properties.title='J3-AM-02 — Volumes, PV et PVC'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-AM-02</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
