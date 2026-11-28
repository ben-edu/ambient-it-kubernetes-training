"""J3-AM-03 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-AM-03').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'; OCHRE='B47D28'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def disk(x,y,w,h,t,c=TEAL):
 R(x,y,w,h,WHITE,c,12,3); R(x+12,y+12,57,h-24,MINT,c,6,2)
 for i in range(3): L(x+21,y+24+i*12,x+60,y+24+i*12,c,2)
 T(x+81,y+8,w-92,h-16,t,24,c,True)
def smallpod(x,y,w,t,uid,c=BLUE):
 R(x,y,w,115,WHITE,c,12,3); cube(x+18,y+28,56,c); T(x+88,y+12,w-100,47,t,30,c,True); T(x+88,y+59,w-100,39,uid,24,MUT)
def tp(cmd): term(65,235,1470,103,cmd,30); R(65,375,1470,337,PALE,LINE,20)
header(176,'StatefulSet : une identité stable','Même nom logique après remplacement ; UID du nouvel objet différent.')
panel(); cap(88,255,650,'Deployment',34,BLUE); cap(862,255,650,'StatefulSet',34,TEAL)
for i,(x,a,b) in enumerate([(92,'volumes-…-abc','volumes-…-xyz'),(866,'stockage-0','stockage-0')]):
 c=BLUE if i==0 else TEAL; smallpod(x+70,317,510,a,'UID A',c); arrow(x+325,444,x+325,486,MUT,3); smallpod(x+70,498,510,b,'UID B',c); cap(x,641,650,'Nom différent' if i==0 else 'Même nom, UID différent',27,c)
L(800,274,800,675,LINE,3); finish(176,'L’identité ordinale ne signifie pas que le Pod lui-même est immortel.')
header(177,'Un nom DNS pour chaque Pod','Le Service headless fournit les adresses des Pods, sans IP virtuelle.')
panel(); R(536,261,528,105,LAV,PURPLE,12,3); cap(536,273,528,'Service stockage',32,PURPLE); cap(536,319,528,'clusterIP: None',26,MUT)
for i,x in enumerate([125,871]):
 L(800,366,800,402,PURPLE,3); L(800,402,x+302,402,PURPLE,3); arrow(x+302,402,x+302,439,PURPLE,3); smallpod(x,450,604,'stockage-'+str(i),'IP du Pod (variable)',TEAL); cap(x,580,604,'stockage-'+str(i)+'.stockage',31,PURPLE); cap(x,627,604,'cloudshop-storage.svc.cluster.local',22,MUT)
finish(177,'Le DNS désigne un ordinal ; il ne garantit pas une connexion disponible.')
header(178,'Un stockage distinct par ordinal','volumeClaimTemplates génère un PVC par Pod ; aucune copie de données.')
panel(); R(420,260,760,85,LAV,PURPLE,12,2); cap(420,279,760,'volumeClaimTemplates : data · 1Gi · RWO',29,PURPLE)
for i,x in enumerate([134,866]):
 smallpod(x,382,600,'stockage-'+str(i),'ordinal '+str(i),TEAL); arrow(x+300,500,x+300,541,TEAL,3); disk(x+70,551,460,80,'data-stockage-'+str(i)); cap(x,645,600,'PV distinct · marqueur '+str(i),25,TEAL)
L(800,380,800,648,LINE,2); cross(800,515,22); finish(178,'Deux Pods et deux PVC ne constituent pas une base répliquée.')
header(179,'À vous : déclarer le StatefulSet','Namespace cloudshop-storage ; conserver les volumes du TP précédent.','TP')
tp('bash stateful.sh create "$SESSION" "$VSESSION" "$SSESSION"'); R(110,416,1380,245,WHITE,LINE,14); R(136,444,550,182,LAV,PURPLE,12,2); cap(136,461,550,'Service headless',32,PURPLE); cap(136,520,550,'stockage · clusterIP: None',26,MUT); cap(136,574,550,'Sélecteur dédié',24,MUT); arrow(888,535,700,535,PURPLE,4); cap(690,472,208,'serviceName',22,PURPLE); R(905,444,555,182,MINT,TEAL,12,2); cap(905,461,555,'StatefulSet stockage',32,TEAL); cap(905,520,555,'replicas: 2 · OrderedReady',27,MUT); cap(905,574,555,'volumeClaimTemplates : data',25,MUT); finish(179,'Confirmer CREER STOCKAGE uniquement après les contrôles.')
header(180,'À vous : relever les identités','Observer les deux Pods Ready et leurs claims Bound.','TP')
tp('bash stateful.sh bound "$SESSION" "$VSESSION" "$SSESSION"')
for i,x in enumerate([116,820]):
 smallpod(x,412,655,'stockage-'+str(i),'UID réel à relever',TEAL); arrow(x+327,530,x+327,552,TEAL,3); disk(x+75,563,505,82,'data-stockage-'+str(i)); cap(x,658,655,'PV · nœud · IP · UID',24,MUT)
finish(180,'STATEFUL_BEFORE : enregistrer les vraies identités des deux Pods.')
header(181,'À vous : écrire et joindre par DNS','Un marqueur différent dans chaque PVC ; requêtes HTTP entre les Pods.','TP')
tp('bash stateful.sh write "$SESSION" "$VSESSION" "$SSESSION"')
for i,x in enumerate([115,825]):
 smallpod(x,418,650,'stockage-'+str(i),'marqueur '+str(i),TEAL); disk(x+80,567,490,80,'Fichier '+str(i))
arrow(785,475,817,475,PURPLE,3); arrow(817,503,785,503,PURPLE,3); cap(116,658,1358,'DNS_HTTP : FQDN → IP réelle → HTTP 200 → marqueur de la cible',25,PURPLE); finish(181,'Deux fichiers différents : le StatefulSet ne les synchronise pas.')
header(182,'À vous : remplacer stockage-0','Une seule suppression normale, après contrôle des deux identités.','TP')
tp('bash stateful.sh replace "$SESSION" "$VSESSION" "$SSESSION"'); pod(112,433,350,181,'stockage-0','missing'); arrow(479,520,687,520,TEAL,4); smallpod(700,442,412,'stockage-0','nouvel UID',TEAL); smallpod(1151,442,330,'stockage-1','UID conservé',BLUE); disk(700,591,412,76,'Même PVC / PV'); cap(112,654,350,'SUPPRIMER stockage-0',23,RED); finish(182,'Ne jamais supprimer le PVC, ni forcer ou répéter la suppression.')
header(183,'À vous : vérifier et conserver','Même nom / DNS / stockage, UID nouveau ; aucun changement de stockage-1.','TP')
tp('bash stateful.sh final "$SESSION" "$VSESSION" "$SSESSION"')
for i,x in enumerate([115,825]):
 smallpod(x,418,650,'stockage-'+str(i),'UID nouveau' if i==0 else 'UID inchangé',TEAL); disk(x+80,562,490,83,'Même marqueur '+str(i)); check(x+605,616,19)
cap(115,659,1360,'3 PVC/PV conservés au total · prochain TP : réplication PostgreSQL',25,MUT); finish(183,'Identités et fichiers vérifiés ne prouvent ni réplication ni HA.')
stem='J3-AM-03_S176-S183'; prs.core_properties.title='J3-AM-03 — StatefulSet'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-AM-03</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
