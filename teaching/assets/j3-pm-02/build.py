"""J3-PM-02 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-PM-02').replace('JOUR 1','JOUR 3'),globals())
ORANGE='BC632D'; SAND='FBEEE2'; PURPLE='6555A4'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def tp(cmd): term(65,235,1470,103,cmd,32); R(65,375,1470,337,PALE,LINE,20)
def target(x,y,w,t,sub,c=BLUE):
 R(x,y,w,106,WHITE,c,12,3); cube(x+17,y+27,49,c); T(x+81,y+8,w-92,44,t,29,c,True); T(x+81,y+52,w-92,40,sub,22,MUT)
def store(x,y,w,h):
 R(x,y,w,h,WHITE,ORANGE,14,3); C(x+60,y+h/2,36,SAND,ORANGE,2); L(x+60,y+h/2-24,x+60,y+h/2,ORANGE,3); L(x+60,y+h/2,x+78,y+h/2+9,ORANGE,3); T(x+112,y+14,w-122,45,'Prometheus',32,ORANGE,True); T(x+112,y+62,w-122,37,'TSDB · séries temporelles',24,MUT)
header(216,'Prometheus interroge ses cibles','Scrape périodique : une mesure est enregistrée avec son contexte et son temps.')
panel(); store(100,385,490,126)
for i,(t,s,c) in enumerate([('Prometheus','127.0.0.1:9090',ORANGE),('API Kubernetes','HTTPS :443',BLUE),('Argo CD','argocd-metrics :8082',PURPLE)]):
 y=272+i*132; target(1000,y,485,t,s,c); arrow(602,434,987,y+35,ORANGE,3); arrow(987,y+73,602,462,TEAL,3)
cap(105,543,480,'scrape toutes les 15 s',27,ORANGE); cap(105,589,480,'requête → /metrics',25,MUT); cap(105,632,480,'← échantillons',25,TEAL); finish(216,'Trois cibles configurées ; ni métriques métier ni conteneurs ici.')
header(217,'up : le résultat du dernier scrape','Une série est identifiée par un nom de métrique et des labels.')
panel(); R(105,290,1390,132,WHITE,ORANGE,14,3); T(135,305,1330,52,'up{job="kubernetes-api", instance="kubernetes.default.svc:443"}',30,ORANGE,True,'left','Consolas'); cap(105,365,1390,'Nom + labels · exemple de série configurée',25,MUT)
for i,(t,s,c) in enumerate([('1','scrape réussi',TEAL),('0','scrape échoué',RED),('Absent','pas de série disponible',MUT)]):
 x=120+i*460; C(x+211,505,49,WHITE,c,3); cap(x,484,422,t,25 if i==2 else 32,c); cap(x,574,422,s,27,c)
finish(217,'up = 1 ne démontre pas la réussite des commandes CloudShop.')
header(218,'Un compteur n’est pas un débit','Le compteur cumule ; rate estime la variation par seconde sur une fenêtre.')
panel(); R(110,281,870,369,WHITE,LINE,14); cap(110,291,870,'Compteur — dessin illustratif',28,ORANGE); L(180,566,919,566,MUT,3); L(180,566,180,359,MUT,3)
pts=[(180,552),(310,552),(310,503),(470,503),(470,459),(620,459),(620,412),(790,412),(790,373),(910,373)]
for a,b in zip(pts,pts[1:]): L(*a,*b,ORANGE,5)
for x,y in [(310,503),(470,459),(620,412),(790,373)]: C(x,y,7,ORANGE)
cap(180,598,739,'Temps →',24,MUT); R(1015,281,475,369,WHITE,ORANGE,14,2); cap(1015,309,475,'PromQL',31,ORANGE); cap(1015,390,475,'sum(compteur)',28,MUT); cap(1015,454,475,'sum(rate(compteur[1m]))',25,MUT); cap(1015,548,475,'Plusieurs échantillons requis',23,MUT); finish(218,'apiserver_request_total concerne Kubernetes, pas les ventes.')
header(219,'À vous : contrôler les préconditions','Conserver les cinq sessions et les cinq PVC/PV ; créer MSESSION privée.','TP')
tp('bash prom.sh prepare')
for i,(a,b,c) in enumerate([('État conservé','J2 · DB · Fluentd',TEAL),('Cache','Prometheus 3.13.5',ORANGE),('Marge VM','RAM / disque',BLUE)]):
 x=105+i*476; R(x,431,438,185,WHITE,c,12,2); cap(x,445,438,a,33,c); cap(x,516,438,b,26,MUT)
cap(105,652,1390,'PROM_PREPARED · aucun namespace métriques créé à cette étape',25,MUT); finish(219,'STOP si garde, collision, cache ou marge insuffisante.')
header(220,'À vous : créer Prometheus seul','Le manifeste historique est séparé ; Grafana reste pour J3-PM-04.','TP')
tp('bash prom.sh create'); R(110,425,570,211,WHITE,BLUE,14,3); cap(110,438,570,'ServiceAccount / RBAC',30,BLUE); cap(110,504,570,'GET /metrics uniquement',27,MUT); cap(110,566,570,'ConfigMap : 3 jobs',27,MUT); arrow(694,531,795,531,ORANGE,4); store(807,437,670,126); cap(807,585,670,'Deployment 1 · Service :9090',27,ORANGE); finish(220,'Confirmer CREER PROMETHEUS ; aucune réapplication aveugle.')
header(221,'À vous : vérifier le serveur','Ready, Service et endpoint réel ; stockage temporaire et rétention bornée.','TP')
tp('bash prom.sh ready'); pod(112,430,340,185,'Prometheus',c=ORANGE); arrow(465,525,590,525,ORANGE,3); R(603,432,430,184,WHITE,ORANGE,12,2); cap(603,443,430,'emptyDir 1 Gi',32,ORANGE); cap(603,505,430,'6 h / 512 MB',27,MUT); cap(603,558,430,'rétention TSDB',25,MUT); R(1060,432,427,184,WHITE,TEAL,12,2); cap(1060,443,427,'Service ClusterIP',29,TEAL); cap(1060,505,427,'endpoint UID / IP',27,MUT); cap(1060,558,427,'PROM_READY',25,TEAL); finish(221,'Ready ne suffit pas : vérifier les scrapes ensuite.')
header(222,'À vous : interroger les cibles','Requête up via HTTP interne depuis le Pod Catalogue.','TP')
tp('bash prom.sh targets')
for i,(a,c) in enumerate([('prometheus',ORANGE),('kubernetes-api',BLUE),('argocd',PURPLE)]):
 x=105+i*476; R(x,433,438,178,WHITE,c,12,2); cap(x,445,438,a,29,c); cap(x,518,438,'up = 1 attendu',28,MUT)
cap(105,652,1390,'UP_SAMPLES : relever les trois valeurs et labels réellement renvoyés',25,MUT); finish(222,'Cible absente ou DOWN : pas de preuve complète.')
header(223,'À vous : lire deux métriques','Compteur de requêtes API et état GitOps ; débit optionnel si disponible.','TP')
tp('bash prom.sh samples'); R(107,426,1386,210,WHITE,LINE,12); T(137,438,1320,54,'sum(apiserver_request_total)',32,BLUE,True,'left','Consolas'); T(137,504,1320,54,'argocd_app_info{name="cloudshop-gitops"}',32,PURPLE,True,'left','Consolas'); T(137,570,1320,44,'sum(rate(apiserver_request_total[1m]))',27,ORANGE,False,'left','Consolas'); finish(223,'Noter valeurs réelles, labels et absence éventuelle du débit.')
header(224,'À vous : conserver la collecte','Relire les preuves et les ressources précédentes ; garder Prometheus actif.','TP')
tp('bash prom.sh final')
for i,(a,b,c) in enumerate([('5 PVC/PV','stockage / DB',TEAL),('Fluentd','verdict conservé',PURPLE),('Prometheus','3 jobs + échantillons',ORANGE)]):
 x=105+i*476; R(x,431,438,185,WHITE,c,12,2); cap(x,445,438,a,32,c); cap(x,516,438,b,25,MUT)
cap(105,650,1390,'MSESSION et cinq sessions précédentes · aucun tunnel ouvert',25,MUT); finish(224,'J3_PM02_METRICS_MATCH ; suite : OpenTelemetry Operator.')
stem='J3-PM-02_S216-S224'; prs.core_properties.title='J3-PM-02 — Prometheus'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-PM-02</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
