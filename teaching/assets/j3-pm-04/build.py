"""J3-PM-04 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-PM-04').replace('JOUR 1','JOUR 3'),globals())
ORANGE='BC632D'; SAND='FBEEE2'; PURPLE='6555A4'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def tp(cmd): term(65,235,1470,103,cmd,32); R(65,375,1470,337,PALE,LINE,20)
def screen(x,y,w,h):
 R(x,y,w,h,WHITE,ORANGE,14,3); R(x+12,y+12,w-24,38,INK,None,5); cap(x+12,y+8,w-24,'Dashboard · Grafana',23,WHITE)
 R(x+w*.43,y+h,w*.14,30,INK); R(x+w*.29,y+h+30,w*.42,9,INK,None,3)
def tile(x,y,w,a,b,c):
 R(x,y,w,106,WHITE,c,12,3); cube(x+18,y+28,49,c); T(x+80,y+8,w-92,43,a,29,c,True); T(x+80,y+52,w-92,40,b,23,MUT)
def three(x,y,w,h):
 R(x,y,w,h,WHITE,LINE,10,2)
 cap(x,y+5,w,'Disponibilité des cibles',27,TEAL)
 for i,t in enumerate(['prometheus','kubernetes-api','argocd']):
  xx=x+25+i*(w-50)/3; C(xx+20,y+79,10,WHITE,MUT,2); T(xx+40,y+59,(w-50)/3-45,40,t,22,MUT)
 R(x+15,y+116,(w-45)/2,h-132,SKY,BLUE,7,2); R(x+30+(w-45)/2,y+116,(w-45)/2,h-132,MINT,TEAL,7,2)
 cap(x+15,y+126,(w-45)/2,'Requêtes API / s',25,BLUE); cap(x+30+(w-45)/2,y+126,(w-45)/2,'État GitOps',25,TEAL)
 cap(x+15,y+181,(w-45)/2,'rate(...[1m])',23,MUT); cap(x+30+(w-45)/2,y+181,(w-45)/2,'labels Argo CD',23,MUT)
header(234,'Grafana interroge Prometheus','Le navigateur lit Grafana ; Grafana interroge la datasource, pas les Pods.')
panel(); screen(100,320,425,239); cap(112,399,401,'Utilisateur',34,ORANGE); cap(112,455,401,'lecture des panneaux',24,MUT); arrow(537,417,646,417,ORANGE,4); tile(660,364,420,'Grafana','datasource proxy',ORANGE); arrow(1094,417,1166,417,ORANGE,4); tile(1180,364,313,'Prometheus','TSDB',BLUE); cap(546,468,641,'requêtes / réponses de métriques',25,MUT); cap(105,649,1390,'Fluentd et Collector OTel restent distincts : aucun backend logs/traces ici.',24,MUT); finish(234,'Un dashboard ne remplace ni la collecte, ni le diagnostic.')
header(235,'Trois panneaux, trois questions','Maquette de lecture : aucune valeur ni courbe réelle affichée.')
panel(); three(110,275,1380,375); cap(110,655,1380,'up · sum(rate(apiserver_request_total[1m])) · argocd_app_info',25,MUT); finish(235,'Le débit concerne Kubernetes ; l’état GitOps ne prouve pas une vente.')
header(236,'À vous : contrôler les préconditions','Conserver sept sessions ; créer GSESSION privée pour Grafana.','TP')
tp('bash graf.sh prepare'); tile(110,466,420,'État conservé','J2 · DB · OTel',TEAL); tile(590,466,420,'Cache Grafana','version 12.4.16',ORANGE); tile(1070,466,420,'Port local','13000 libre',BLUE); cap(110,650,1380,'GRAFANA_PREPARED · aucun objet créé à cette étape',26,MUT); finish(236,'STOP si garde, collision, cache ou marge insuffisante.')
header(237,'À vous : créer Grafana seul','Dans cloudshop-metrics existant ; aucun remplacement de Prometheus.','TP')
tp('bash graf.sh create'); R(110,436,426,191,WHITE,PURPLE,12,2); cap(110,449,426,'Secret privé',31,PURPLE); cap(110,507,426,'mot de passe aléatoire',25,MUT); cap(110,565,426,'jamais sur écran partagé',22,MUT); arrow(548,528,629,528,ORANGE,4); pod(641,425,352,201,'Grafana',c=ORANGE); arrow(1006,528,1070,528,ORANGE,4); tile(1082,477,408,'Service :3000','ClusterIP',TEAL); finish(237,'Confirmer CREER GRAFANA ; pas de réapplication du manifeste combiné.')
header(238,'À vous : vérifier API et datasource','D’abord Ready, puis requêtes authentifiées via un tunnel local temporaire.','TP')
term(65,235,1470,93,'bash graf.sh ready',32); term(65,342,1470,93,'bash graf.sh api',32); R(65,459,1470,251,PALE,LINE,20)
for i,(a,b,c) in enumerate([('Ready','Pod / endpoint UID',TEAL),('Dashboard','UID et 3 panneaux',ORANGE),('Datasource','up / API / Argo',BLUE)]):
 x=105+i*476; R(x,484,438,158,WHITE,c,12,2); cap(x,496,438,a,31,c); cap(x,561,438,b,26,MUT)
cap(105,654,1390,'GRAFANA_API_EVIDENCE · débit absent = NON OBSERVÉ',25,MUT); finish(238,'Une preuve API ne valide pas encore le rendu dans le navigateur.')
header(239,'À vous : lire le vrai dashboard','Ouvrir uniquement sur loopback ; garder le mot de passe hors partage.','TP')
tp('bash graf.sh view'); screen(105,419,815,208); cap(118,485,789,'127.0.0.1:13000',32,ORANGE); cap(118,542,789,'/d/cloudshop-overview',26,MUT); R(961,418,527,234,WHITE,TEAL,12,2); cap(961,430,527,'Observation réelle',31,TEAL); cap(961,492,527,'3 panneaux · fenêtre 15 min',25,MUT); cap(961,545,527,'VU / PARTIEL / NON OBSERVE',24,MUT); cap(961,601,527,'Fermer session et tunnel',23,MUT); finish(239,'Noter les valeurs vues ; ne pas inventer une courbe ou une capture.')
header(240,'À vous : conserver les preuves','Contrôle final de toute la chaîne ; aucune suppression ni nouveau test de trace.','TP')
tp('bash graf.sh final'); tile(110,467,420,'5 PVC/PV','stockage et DB',TEAL); tile(590,467,420,'Signaux conservés','Fluentd / Prom / OTel',PURPLE); tile(1070,467,420,'Grafana','API + constat visuel',ORANGE); cap(110,650,1380,'8 sessions · tunnel fermé · aucune nouvelle baseline',25,MUT); finish(240,'J3_PM04_RETAINED · suite : diagnostic et évaluation.')
stem='J3-PM-04_S234-S240'; prs.core_properties.title='J3-PM-04 — Grafana'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-PM-04</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
