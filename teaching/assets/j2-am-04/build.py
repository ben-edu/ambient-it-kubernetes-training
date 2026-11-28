"""J2-AM-04 native PPTX/SVG/HTML. python build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J2-AM-04').replace('JOUR 1','JOUR 2'),globals())
def panel(): R(65,235,1470,477,PALE,LINE,20)
def cmd(s): term(65,235,1470,103,s,32 if len(s)<65 else 28)
def monitor(x,y,w,h,title,sub):
 R(x,y,w,h-25,WHITE,BLUE,14,3); R(x+12,y+12,w-24,33,INK,None,5); C(x+29,y+28,5,MINT); C(x+45,y+28,5,WHITE); cap(x+5,y+57,w-10,title,28,BLUE); cap(x+5,y+105,w-10,sub,23,MUT); L(x+w/2,y+h-25,x+w/2,y+h-6,BLUE,4); L(x+w*.33,y+h-6,x+w*.67,y+h-6,BLUE,4)
def svc(x,y,w,h,title,sub,c=TEAL):
 R(x,y,w,h,WHITE,c,14,3); C(x+w/2,y+32,11,c)
 for dx in [-31,31]: L(x+w/2,y+43,x+w/2+dx,y+67,c,3); C(x+w/2+dx,y+67,6,c)
 cap(x+4,y+h-83,w-8,title,27,c); cap(x+4,y+h-41,w-8,sub,22,MUT)
def branches(x,y,bx,ys,end,c=TEAL):
 L(x,y,bx,y,c,4); L(bx,min([y]+ys),bx,max([y]+ys),c,4)
 for yy in ys: arrow(bx,yy,end,yy,c,4)
def smallpod(x,y,w,label,sub,c=TEAL):
 R(x,y,w,91,WHITE,c,12,2); cube(x+16,y+19,50,c); T(x+80,y+7,w-94,41,label,26,INK,True); T(x+80,y+47,w-94,36,sub,23,c)
def note(x,y,w,s,c=MUT): cap(x,y,w,s,24,c)

header(96,'ClusterIP : un point d’accès stable','Le Service sélectionne les Pods ; DNS fournit une adresse virtuelle interne.')
panel(); pod(95,403,310,175,'Catalogue',c=BLUE); arrow(415,490,560,490,BLUE); svc(575,394,365,192,'commandes','ClusterIP:8080'); branches(950,490,1054,[343,486,629],1140)
for i,n in enumerate('ABC'): smallpod(1152,298+i*143,350,'Commandes '+n,'IP Pod :8080')
note(95,621,845,'port 8080 → targetPort 8080 ; endpoints prêts'); finish(96,'Le client ne choisit pas le nom d’un Pod : il appelle le Service.')

header(97,'NodePort : une porte sur les nœuds','Le port du nœud donne accès au Service et à ses Pods sélectionnés.')
panel(); monitor(91,386,335,200,'Client dans la VM','Réseau Docker privé'); R(575,292,928,366,WHITE,LINE,18); cap(585,304,908,'Nœuds k3d (conteneurs Docker)',30)
for i,n in enumerate(['agent-0','agent-1']):
 x=600+i*431; R(x,359,397,101,SKY,BLUE,12,2); cap(x,367,397,n,27,BLUE); cap(x,412,397,'IP du nœud :30080',25,MUT)
L(435,476,500,476,BLUE,4); L(500,476,500,410,BLUE,4); arrow(500,410,594,410,BLUE,4)
svc(710,488,326,156,'Service','port :8080'); arrow(1046,564,1130,564); pod(1142,483,337,163,'Catalogue',c=BLUE); arrow(799,466,859,486,BLUE,3); arrow(1228,466,970,486,BLUE,3)
note(90,657,1420,'Pas de publication Docker vers Internet dans ce TP'); finish(97,'NodePort ≠ port publié sur la VM ; vérifier les routes et l’isolation.')

header(98,'LoadBalancer : un point d’entrée externe','Un contrôleur ou fournisseur doit réaliser le LoadBalancer demandé.')
panel(); monitor(94,408,325,196,'Client autorisé','Réseau externe'); arrow(429,490,550,490,BLUE); svc(563,378,350,222,'LB réalisé','Adresse attribuée',BLUE); arrow(923,490,1024,490,BLUE); svc(1036,378,255,222,'Service','LoadBalancer'); arrow(1300,490,1350,490); pod(1360,420,145,145,'App'); note(92,285,1416,'Cloud : fournisseur / K3s : ServiceLB (selon configuration)'); note(92,649,1416,'Si aucun contrôleur compatible ou ressources insuffisantes : adresse en attente'); finish(98,'EXTERNAL-IP ne prouve ni IP publique ni accessibilité depuis Internet.')

header(99,'Headless : DNS retourne les IP des Pods','clusterIP: None ; pas d’IP virtuelle ni de répartition par le proxy du Service.')
panel(); pod(96,435,310,175,'Catalogue',c=BLUE); R(455,268,545,125,WHITE,TEAL,14,3); cap(465,277,525,'DNS : commandes-headless',28,TEAL); cap(465,331,525,'Réponse : IP A, B, C',25,MUT); L(251,435,251,330,BLUE,3); arrow(251,330,445,330,BLUE,3); note(95,280,320,'Requête DNS'); branches(416,526,1070,[333,476,619],1140,BLUE)
for i,n in enumerate('ABC'): smallpod(1152,288+i*143,350,'Commandes '+n,'Adresse Pod directe')
note(475,577,510,'Connexions directes possibles',BLUE); finish(99,'Headless est une variante de ClusterIP, pas un quatrième type API distinct.')

header(100,'À vous : vérifier ClusterIP','État hérité de J2-AM-03 ; accès interne et navigateur via loopback.','TP')
cmd('bash guard-start.sh'); R(65,375,1470,337,PALE,LINE,20); monitor(92,443,430,200,'Navigateur Ubuntu','127.0.0.1:18083'); arrow(533,524,683,524,BLUE); svc(695,427,365,198,'svc/catalogue','port-forward'); arrow(1070,524,1148,524,BLUE); pod(1160,443,344,169,'Catalogue',c=BLUE); note(92,388,1416,'Terminal A : bash ../../day-01/exposure/open-shop.sh'); finish(100,'Le tunnel sélectionne un Pod ; ce n’est pas un LoadBalancer.')

header(101,'À vous : créer un NodePort temporaire','Vérifier l’isolation avant création ; ne pas changer les Services existants.','TP')
cmd('kubectl create -f nodeport.yaml'); R(65,375,1470,337,PALE,LINE,20); R(94,415,693,250,WHITE,LINE,16); T(120,432,641,40,'type: NodePort',32,BLUE,True,'left','Consolas'); T(120,490,641,40,'selector: app=catalogue',30,INK,False,'left','Consolas'); T(120,547,641,40,'port: 8080 → targetPort: 8080',28,INK,False,'left','Consolas'); T(120,601,641,40,'nodePort: 30080',30,TEAL,True,'left','Consolas'); arrow(797,540,958,540,BLUE); pod(970,444,515,183,'Catalogue',c=BLUE); finish(101,'Un Service supplémentaire ; pas de nouveau Pod ni de port Docker publié.')

header(102,'À vous : tester le NodePort','Depuis la VM, utiliser uniquement l’adresse privée vérifiée d’un nœud.','TP')
cmd('bash probe.sh nodeport'); R(65,375,1470,337,PALE,LINE,20); monitor(95,439,366,194,'VM Ubuntu','GET /info'); arrow(471,526,606,526,BLUE); R(618,433,423,187,WHITE,BLUE,15,3); cap(626,444,407,'NodeIP :30080',31,BLUE); cap(626,501,407,'Réseau bridge k3d',26,MUT); cap(626,558,407,'Sans proxy HTTP',25,MUT); arrow(1051,526,1163,526,BLUE); pod(1175,445,321,165,'Catalogue',c=BLUE); finish(102,'Attendu HTTP 200 et version 1.0 ; noter le résultat réel.')

header(103,'À vous : découvrir les IP avec DNS','Créer un Service headless sans toucher au Service commandes existant.','TP')
cmd('kubectl create -f headless.yaml'); R(65,375,1470,337,PALE,LINE,20); R(94,434,492,191,WHITE,TEAL,15,3); cap(104,444,472,'DNS : commandes-headless',28,TEAL); cap(104,493,472,'clusterIP: None',28,INK); cap(104,548,472,'bash probe.sh headless',26,MUT); branches(596,530,806,[421,520,619],973)
for i,n in enumerate('ABC'): smallpod(985,376+i*99,512,'Commandes '+n,'IP réelle à relever')
finish(103,'Comparer le jeu d’IP DNS aux Pods prêts ; tester /health et /info.')

header(104,'À vous : observer un LoadBalancer','Traefik de K3s, si présent : lecture seule, sans création ni exposition.','TP')
cmd('kubectl get svc -n kube-system'); R(65,375,1470,337,PALE,LINE,20); svc(95,428,383,195,'Traefik','LoadBalancer',BLUE); arrow(488,525,633,525,BLUE); R(645,416,849,236,WHITE,LINE,16); cap(655,428,829,'Informations à relever',30); T(675,483,789,40,'TYPE · CLUSTER-IP · EXTERNAL-IP',29,INK,True); T(675,535,789,40,'PORT(S) · Pods svclb (si présents)',27,MUT); T(675,587,789,40,'Aucune valeur publique supposée',27,RED); finish(104,'Si absent : expliquer le cas ; ne pas installer un contrôleur.')

header(105,'À vous : revenir aux deux Services','Supprimer seulement les deux Services temporaires ; vérifier CloudShop.','TP')
cmd('bash cleanup.sh'); R(65,375,1470,337,PALE,LINE,20); R(94,423,558,228,WHITE,LINE,15); cap(102,435,542,'Objets temporaires retirés',28); cross(132,507,15); T(163,487,472,40,'catalogue-nodeport',26,INK,True); cross(132,567,15); T(163,547,472,40,'commandes-headless',26,INK,True); arrow(662,535,803,535,TEAL); R(815,414,680,247,WHITE,TEAL,15,3); cap(827,425,656,'État CloudShop conservé',30,TEAL); check(857,492,15); T(885,471,591,42,'1 Catalogue · 3 Commandes',26,INK,True); check(857,545,15); T(885,525,591,42,'2 Services ClusterIP',26,INK,True); check(857,599,15); T(885,578,591,42,'Ordre interne : HTTP 200 attendu',25,INK,True); finish(105,'Fermer le tunnel ; garder les Deployments, Pods et le cluster.')

stem='J2-AM-04_S96-S105'; prs.core_properties.title='J2-AM-04 — Services Kubernetes'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J2-AM-04</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
