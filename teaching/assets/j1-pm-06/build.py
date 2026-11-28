"""J1-PM-06: original editable PPTX + SVG/HTML, python-pptx 1.0.2.
Run: python build.py OUTPUT_DIR. CloudShop v0.3 palette and header.
"""
from pathlib import Path
from html import escape
import math,sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE,MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
W,H,S=1600,900,7620
INK='172B3B'; MUT='526878'; TEAL='087F78'; DARK='075B60'; MINT='E5F5EF'; LINE='D4E1E5'; WHITE='FFFFFF'; PALE='F4F8FA'; BLUE='2877BD'; SKY='E7F1FB'; RED='C84452'; ROSE='FCEBED'; AMBER='C48935'
prs=Presentation(); prs.slide_width=W*S; prs.slide_height=H*S
out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True)
svgs=[]
def rgb(c): return RGBColor.from_string(c)
def style(sh,f,c,sw):
 p=sh._element.spPr
 if p.find('{http://schemas.openxmlformats.org/drawingml/2006/main}effectLst') is None: p.append(OxmlElement('a:effectLst'))
 if f: sh.fill.solid(); sh.fill.fore_color.rgb=rgb(f)
 elif hasattr(sh,"fill"): sh.fill.background()
 if c: sh.line.color.rgb=rgb(c); sh.line.width=Pt(sw*.6)
 else: sh.line.fill.background()
def color(c): return '#'+c if c else 'none'
def sty(f,c,sw): return f'fill="{color(f)}" stroke="{color(c)}" stroke-width="{sw}"'
def R(x,y,w,h,f=WHITE,c=None,r=0,sw=2):
 sh=sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,round(x*S),round(y*S),round(w*S),round(h*S))
 if r: sh.adjustments[0]=min(.5,r/min(w,h))
 style(sh,f,c,sw); svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {sty(f,c,sw)}/>')
def C(x,y,r,f,c=None,sw=2):
 sh=sl.shapes.add_shape(MSO_SHAPE.OVAL,round((x-r)*S),round((y-r)*S),round(2*r*S),round(2*r*S)); style(sh,f,c,sw); svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" {sty(f,c,sw)}/>')
def L(x,y,X,Y,c=LINE,sw=3):
 sh=sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,round(x*S),round(y*S),round(X*S),round(Y*S)); style(sh,None,c,sw); svg.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="#{c}" stroke-width="{sw}" stroke-linecap="round"/>')
def P(pts,f,c=None,sw=2):
 fb=sl.shapes.build_freeform(*pts[0],scale=S); fb.add_line_segments(pts[1:],close=True); style(fb.convert_to_shape(),f,c,sw); svg.append('<polygon points="'+' '.join(f'{x},{y}' for x,y in pts)+'" '+sty(f,c,sw)+'/>')
def T(x,y,w,h,s,z=30,c=INK,b=False,a='left',font='Arial'):
 sh=sl.shapes.add_textbox(round(x*S),round(y*S),round(w*S),round(h*S)); tf=sh.text_frame; tf.clear(); tf.word_wrap=False; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
 p=tf.paragraphs[0]; p.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[a]; p.space_before=p.space_after=Pt(0); p.line_spacing=Pt(z*.63); run=p.add_run(); run.text=s; run.font.name=font; run.font.size=Pt(z*.6); run.font.bold=b; run.font.color.rgb=rgb(c)
 xx={'left':x,'center':x+w/2,'right':x+w}[a]; anchor={'left':'start','center':'middle','right':'end'}[a]; svg.append(f'<text x="{xx}" y="{y+h/2}" dominant-baseline="central" text-anchor="{anchor}" font-family="{font},sans-serif" font-size="{z}" font-weight="{700 if b else 400}" fill="#{c}">{escape(s)}</text>')
def cap(x,y,w,s,z=28,c=INK): T(x,y,w,42,s,z,c,True,'center')
def arrow(x,y,X,Y,c=TEAL,sw=5):
 a=math.atan2(Y-y,X-x); u,v=math.cos(a),math.sin(a); q,r=X-18*u,Y-18*v; L(x,y,q,r,c,sw); P([(X,Y),(q-9*v,r+9*u),(q+9*v,r-9*u)],c)
def cube(x,y,s,c=TEAL):
 P([(x+s/2,y),(x+s,y+s*.27),(x+s,y+s*.78),(x+s/2,y+s),(x,y+s*.78),(x,y+s*.27)],None,c,3); L(x,y+s*.27,x+s/2,y+s*.52,c,3); L(x+s,y+s*.27,x+s/2,y+s*.52,c,3); L(x+s/2,y+s*.52,x+s/2,y+s,c,3)
def check(x,y,r=17):
 C(x,y,r,TEAL); L(x-r*.48,y,x-r*.12,y+r*.35,WHITE,4); L(x-r*.12,y+r*.35,x+r*.55,y-r*.42,WHITE,4)
def cross(x,y,r=17):
 C(x,y,r,RED); L(x-r*.4,y-r*.4,x+r*.4,y+r*.4,WHITE,4); L(x-r*.4,y+r*.4,x+r*.4,y-r*.4,WHITE,4)
def pod(x,y,w,h,name,state='ok',c=TEAL):
 bad=state=='missing'; f=ROSE if bad else SKY if c==BLUE else MINT; k=RED if bad else c
 R(x,y,w,h,WHITE,k,16,3); R(x+12,y+38,w-24,h-50,f,None,10); cap(x,y,w,'Pod',22,k)
 if bad: cross(x+w/2,y+71,23)
 else: cube(x+w/2-24,y+48,48,k); check(x+w-18,y+18,13)
 cap(x+4,y+h-45,w-8,name,24,k)
def term(x,y,w,h,cmd,z=33):
 R(x,y,w,h,INK,None,13)
 for i,c in enumerate(['E8878E','E6CA7D','8AD9C9']): C(x+22+i*21,y+23,5,c)
 T(x+25,y+40,w-50,h-46,cmd,z,WHITE,True,'left','Consolas')
def helm(x,y,r=49):
 P([(x+r*math.cos(-math.pi/2+2*math.pi*i/7),y+r*math.sin(-math.pi/2+2*math.pi*i/7)) for i in range(7)],BLUE); C(x,y,r*.54,None,WHITE,5)
 for i in range(7):
  a=2*math.pi*i/7; L(x+r*.16*math.cos(a),y+r*.16*math.sin(a),x+r*.75*math.cos(a),y+r*.75*math.sin(a),WHITE,5)
 C(x,y,r*.16,WHITE)
def header(n,title,sub,kind='CONCEPT'):
 global sl,svg
 sl=prs.slides.add_slide(prs.slide_layouts[6]); svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="J1-PM-06 S{n}">']; R(0,0,W,H,WHITE); R(0,0,W,10,TEAL); P([(1330,10),(1600,10),(1600,160),(1510,160)],MINT)
 T(66,33,1240,34,'KUBERNETES   /   CLOUDSHOP   /   JOUR 1',22,MUT,True); T(66,86,1380,77,title,57,INK,True); R(68,177,64,7,TEAL,None,3); T(149,158,1320,48,sub,30,MUT); helm(1513,79)
 L(65,842,1535,842,LINE,2); T(66,853,900,31,'Ambient IT  •  Kubernetes  •  J1-PM-06',20,MUT); T(1170,853,365,31,kind+'     |     S'+str(n),20,MUT,True,'right')
def finish(n,msg):
 R(65,754,1470,65,DARK,None,12); T(95,765,1410,43,msg,30,WHITE,True,'center'); svg.append('</svg>'); s='\n'.join(svg); svgs.append(s); (out/f'S{n}.svg').write_text(s+'\n',encoding='utf-8')

header(69,'Trois réplicas, même si un Pod disparaît','Le Deployment conserve la consigne ; le nombre prêt peut baisser.')
R(65,235,1470,480,PALE,LINE,20); R(473,254,654,75,INK,None,13); cap(483,270,634,'Deployment Commandes  ·  replicas: 3',30,WHITE)
for i,(label,names,count) in enumerate([('État initial',['A','B','C'],'3 prêts'),('Suppression',['A','B','C'],'2 prêts (possible)'),('Convergence',['A','D','C'],'3 prêts')]):
 x=83+i*491; cap(x,351,452,label,32); cap(x,409,452,count,28,RED if i==1 else TEAL)
 for j,name in enumerate(names): pod(x+j*153,489,142,146,name,'missing' if i==1 and j==1 else 'ok')
 if i<2: arrow(x+460,558,x+485,558,MUT,3)
cap(83,662,1434,'Schéma conceptuel : noms illustratifs, pas une capture du cluster.',24,MUT)
finish(69,'Prédiction : quel objet garde la consigne de trois réplicas ?')

header(70,'Qui recrée le Pod ?','Les composants coopèrent via l’API ; ils ne réparent pas le code métier.')
R(65,235,1470,480,PALE,LINE,20)
R(91,287,323,109,WHITE,TEAL,14,3); cap(91,303,323,'Deployment',32,TEAL); cap(91,345,323,'consigne : 3',24,MUT)
cap(420,285,117,'gère',22,MUT); arrow(421,342,538,342); R(546,287,346,109,WHITE,TEAL,14,3); cap(546,303,346,'ReplicaSet',32,TEAL); cap(546,345,346,'crée un Pod',24,MUT)
arrow(899,342,1016,342); R(1024,275,479,133,INK,None,14); helm(1085,340,39); T(1141,298,347,39,'API Kubernetes',31,WHITE,True); T(1141,341,347,36,'état et nouveaux objets',25,WHITE)
L(1263,408,1263,445,MUT,4); L(719,445,1263,445,MUT,4); arrow(719,445,719,480,MUT,4); arrow(1263,445,1263,480,MUT,4)
R(546,487,346,145,WHITE,LINE,16); C(594,539,26,SKY); P([(580,539),(608,539),(594,556)],BLUE); C(594,533,8,BLUE); T(635,506,248,43,'Scheduler',30,INK,True); T(635,551,248,39,'choisit un nœud',24,MUT)
R(1024,487,479,145,WHITE,LINE,16); R(1048,512,69,92,INK,None,8); C(1064,532,4,MINT); L(1074,532,1104,532,WHITE,3); cube(1128,525,59,TEAL); T(1202,506,280,43,'kubelet + runtime',28,INK,True); T(1202,551,280,39,'lancent le conteneur',24,MUT)
cap(90,655,1418,'Readiness : le nouveau Pod doit devenir éligible au trafic.',26,MUT)
finish(70,'Le ReplicaSet maintient le nombre de Pods ; le Service reste en place.')

header(71,'À vous : observer avant de modifier','Terminal B : relever le nombre, les noms et les nœuds.','TP')
term(65,235,1470,108,'kubectl get pods -n cloudshop -o wide',35)
R(65,375,1470,329,PALE,LINE,20); cap(80,391,1440,'État de départ requis — schéma, pas sortie réelle',31)
for j,name in enumerate(['A','B','C']): pod(108+j*272,470,246,160,'Commandes '+name)
pod(1135,470,339,160,'Catalogue',c=BLUE); cap(80,655,1440,'Commandes 3/3 · Catalogue 1/1 · deux Services ClusterIP',27,MUT)
finish(71,'Si l’état initial est différent, arrêter et demander de l’aide.')

header(72,'À vous : supprimer un seul Pod','Choisir son nom réel, confirmer, puis observer la convergence.','TP')
term(65,235,1470,108,'bash recover-one.sh',38)
R(65,375,1470,329,PALE,LINE,20)
for j,name in enumerate(['A','B','C']): pod(102+j*194,478,177,158,name,'missing' if j==1 else 'ok')
cap(90,398,564,'Cible : B, un seul Pod',29); arrow(683,557,855,557,TEAL,6)
R(871,430,635,237,WHITE,LINE,18); cap(884,443,609,'Le script contrôle puis exécute',28); term(890,500,597,90,'kubectl delete pod NOM -n cloudshop',23); cap(884,599,609,'NOM réel · délai borné dans le script',24,MUT)
finish(72,'Une seule suppression normale. Ni force, ni scale, ni deuxième essai.')

header(73,'À vous : vérifier la récupération','Comparer les identités avant/après ; tester aussi la fonction métier.','TP')
R(65,235,785,477,PALE,LINE,20); cap(79,251,757,'Après — attendu',32)
for j,name in enumerate(['A','D','C']): pod(90+j*251,330,229,160,name)
cap(79,503,757,'3 prêts · D nouveau · A et C conservés',26,TEAL); R(93,573,731,101,WHITE,LINE,14); cap(99,582,719,'Service commandes inchangé',26); cap(99,625,719,'3 endpoints prêts',24,MUT)
R(880,235,655,477,MINT,None,20); R(936,287,543,310,WHITE,LINE,18); R(950,301,515,43,INK,None,6); C(973,322,5,MINT); C(990,322,5,WHITE); T(1020,307,420,32,'CloudShop · navigateur',25,WHITE,True)
T(976,366,455,45,'Clavier × 2',35,INK,True); T(976,423,455,45,'50,00 €',44,TEAL,True); check(1001,510,21); T(1040,490,390,44,'Commande simulée',29,INK,True)
cap(894,625,627,'Exemple attendu, pas une capture',23,MUT); cap(894,664,627,'Relever l’instance qui répond',24,TEAL)
finish(73,'Une réponse après récupération ne prouve pas zéro interruption.')

header(74,'Jour 1 : de l’image au service disponible','Reconstituer le parcours avant de passer aux objets du jour 2.','BILAN')
R(65,235,1470,480,PALE,LINE,20)
for i,(name,sub) in enumerate([('Image','construire'),('Conteneur','exécuter'),('Pod','déployer'),('Service','connecter'),('Réplicas','réconcilier')]):
 x=92+i*290; C(x+117,405,95,WHITE,LINE,3)
 if i==0: cube(x+77,365,80,BLUE)
 elif i==1: R(x+64,366,106,77,SKY,BLUE,10,3); cube(x+94,383,46,BLUE)
 elif i==2: R(x+58,351,118,108,MINT,TEAL,14,3); cube(x+91,378,52,TEAL)
 elif i==3:
  C(x+117,374,14,TEAL)
  for dx in [-42,42]: L(x+117,389,x+117+dx,428,TEAL,4); C(x+117+dx,428,10,TEAL)
 else:
  for j in range(3): R(x+56+j*43,379,37,53,MINT,TEAL,6,2)
  check(x+167,367,16)
 cap(x,524,234,name,32); cap(x,573,234,sub,25,MUT)
 if i<4: arrow(x+223,405,x+274,405,MUT,3)
cap(80,651,1440,'Demain : configuration, réseau, contrôleurs et déploiement continu.',26,MUT)
finish(74,'Fermer le tunnel local ; conserver le cluster et les trois réplicas.')

stem='J1-PM-06_S69-S74'; prs.core_properties.title='J1-PM-06 — Diagnostic et auto-réparation'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J1-PM-06</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
