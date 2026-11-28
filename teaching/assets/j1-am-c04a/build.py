"""C04a J1-AM S01-S34 — native editable illustrations, not screenshots.
Run: python build.py OUTPUT_DIR. python-pptx required. Source ID/timing unchanged.
"""
from pathlib import Path
from html import escape
import math, sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
W,H,S=1600,900,7620
INK='172B3B'; MUT='526878'; TEAL='087F78'; DARK='075B60'; MINT='E5F5EF'; LINE='D4E1E5'; WHITE='FFFFFF'; PALE='F4F8FA'; BLUE='2877BD'; SKY='E7F1FB'; RED='C84452'; ROSE='FCEBED'; AMBER='C48935'; GOLD='FBF1DF'
prs=Presentation(); prs.slide_width=W*S; prs.slide_height=H*S
out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True); svgs=[]
def rgb(c): return RGBColor.from_string(c)
def style(sh,f,c,sw):
 p=sh._element.spPr
 for e in list(sh._element):
  if e.tag.endswith('}style'): sh._element.remove(e)
 if p.find('{http://schemas.openxmlformats.org/drawingml/2006/main}effectLst') is None: p.append(OxmlElement('a:effectLst'))
 if f: sh.fill.solid(); sh.fill.fore_color.rgb=rgb(f)
 elif hasattr(sh,'fill'): sh.fill.background()
 if c: sh.line.color.rgb=rgb(c); sh.line.width=Pt(sw*.6)
 else: sh.line.fill.background()
def sty(f,c,sw): return f'fill="{("#"+f) if f else "none"}" stroke="{("#"+c) if c else "none"}" stroke-width="{sw}"'
def R(x,y,w,h,f=WHITE,c=None,r=0,sw=2):
 sh=sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,round(x*S),round(y*S),round(w*S),round(h*S))
 if r: sh.adjustments[0]=min(.5,r/min(w,h))
 style(sh,f,c,sw); svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {sty(f,c,sw)}/>')
def C(x,y,r,f,c=None,sw=2):
 sh=sl.shapes.add_shape(MSO_SHAPE.OVAL,round((x-r)*S),round((y-r)*S),round(2*r*S),round(2*r*S)); style(sh,f,c,sw); svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" {sty(f,c,sw)}/>')
def L(x,y,X,Y,c=LINE,sw=3):
 sh=sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,round(x*S),round(y*S),round(X*S),round(Y*S)); style(sh,None,c,sw); svg.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="#{c}" stroke-width="{sw}"/>')
def P(pts,f,c=None,sw=2):
 fb=sl.shapes.build_freeform(*pts[0],scale=S); fb.add_line_segments(pts[1:],close=True); style(fb.convert_to_shape(),f,c,sw); svg.append('<polygon points="'+' '.join(f'{x},{y}' for x,y in pts)+'" '+sty(f,c,sw)+'/>')
def T(x,y,w,h,s,z=30,c=INK,b=False,a='left',font='Arial'):
 sh=sl.shapes.add_textbox(round(x*S),round(y*S),round(w*S),round(h*S)); tf=sh.text_frame; tf.clear(); tf.word_wrap=False; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
 p=tf.paragraphs[0]; p.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[a]; p.space_before=p.space_after=Pt(0); p.line_spacing=Pt(z*.65); run=p.add_run(); run.text=s; run.font.name=font; run.font.size=Pt(z*.6); run.font.bold=b; run.font.color.rgb=rgb(c)
 xx={'left':x,'center':x+w/2,'right':x+w}[a]; anchor={'left':'start','center':'middle','right':'end'}[a]; svg.append(f'<text x="{xx}" y="{y+h/2}" dominant-baseline="central" text-anchor="{anchor}" font-family="{font},sans-serif" font-size="{z}" font-weight="{700 if b else 400}" fill="#{c}">{escape(s)}</text>')
def cap(x,y,w,s,z=28,c=INK): T(x,y,w,42,s,z,c,True,'center')
def arrow(x,y,X,Y,c=TEAL,sw=5):
 a=math.atan2(Y-y,X-x); u,v=math.cos(a),math.sin(a); q,r=X-18*u,Y-18*v; L(x,y,q,r,c,sw); P([(X,Y),(q-9*v,r+9*u),(q+9*v,r-9*u)],c)
def check(x,y,bad=False):
 C(x,y,20,RED if bad else TEAL)
 if bad: L(x-9,y-9,x+9,y+9,WHITE,4); L(x-9,y+9,x+9,y-9,WHITE,4)
 else: L(x-10,y,x-3,y+8,WHITE,4); L(x-3,y+8,x+11,y-10,WHITE,4)
def cube(x,y,s,c=TEAL):
 P([(x+s/2,y),(x+s,y+s*.27),(x+s,y+s*.78),(x+s/2,y+s),(x,y+s*.78),(x,y+s*.27)],None,c,3); L(x,y+s*.27,x+s/2,y+s*.52,c,3); L(x+s,y+s*.27,x+s/2,y+s*.52,c,3); L(x+s/2,y+s*.52,x+s/2,y+s,c,3)
def icon(x,y,k,c=TEAL):
 # Each glyph uses native drawing primitives inside a 120 x 120 area.
 if k=='person':
  C(x+60,y+29,25,c); R(x+23,y+60,74,52,c,None,18)
 elif k in ('screen','terminal'):
  R(x+4,y+12,112,78,WHITE,c,10,5); R(x+12,y+20,96,60,INK if k=='terminal' else SKY,None,5); L(x+60,y+90,x+60,y+108,c,5); L(x+32,y+108,x+88,y+108,c,5)
  if k=='terminal': L(x+28,y+38,x+43,y+50,WHITE,4); L(x+43,y+50,x+28,y+62,WHITE,4); L(x+51,y+62,x+76,y+62,WHITE,4)
  else: R(x+22,y+30,76,10,c); R(x+22,y+48,32,20,WHITE,c,2); R(x+62,y+48,35,20,WHITE,c,2)
 elif k in ('rack','registry','cluster'):
  R(x+20,y+4,80,112,WHITE,c,9,4)
  for i in range(3): R(x+28,y+13+33*i,64,26,INK,None,4); C(x+39,y+26+33*i,4,'B0DAD1'); L(x+50,y+26+33*i,x+82,y+26+33*i,'A9C0CA',3)
 elif k in ('image','layers'):
  for i in range(4): P([(x+7,y+76-i*18),(x+60,y+98-i*18),(x+113,y+76-i*18),(x+60,y+54-i*18)],MINT if i%2 else SKY,c,3)
 elif k in ('container','pod'):
  R(x+7,y+20,106,82,MINT if c==TEAL else SKY,c,10,4); cube(x+36,y+34,48,c)
 elif k=='bag':
  R(x+23,y+40,74,70,SKY,c,8,4); C(x+60,y+42,24,None,c,4); R(x+28,y+45,64,23,SKY)
 elif k=='cart':
  P([(x+20,y+34),(x+106,y+34),(x+91,y+79),(x+33,y+79)],MINT,c,4); L(x+8,y+18,x+20,y+18,c,5); L(x+20,y+18,x+32,y+79,c,5); L(x+37,y+89,x+91,y+89,c,4); C(x+41,y+101,9,c); C(x+85,y+101,9,c)
 elif k in ('file','log','git','job'):
  P([(x+25,y+9),(x+77,y+9),(x+99,y+31),(x+99,y+111),(x+25,y+111)],WHITE,c,4); L(x+77,y+9,x+77,y+31,c,3); L(x+77,y+31,x+99,y+31,c,3)
  for i in range(3): L(x+38,y+49+i*17,x+83,y+49+i*17,c,4)
 elif k=='tag':
  P([(x+13,y+20),(x+65,y+20),(x+112,y+65),(x+63,y+112),(x+13,y+63)],MINT,c,4); C(x+35,y+40,8,WHITE,c,3)
 elif k=='lock':
  C(x+60,y+45,29,None,c,7); R(x+23,y+48,74,61,c,None,9); C(x+60,y+72,9,WHITE); R(x+56,y+72,8,20,WHITE)
 elif k=='db':
  R(x+20,y+29,80,64,SKY,c,0,4); sh=sl.shapes.add_shape(MSO_SHAPE.OVAL,(x+20)*S,(y+13)*S,80*S,32*S); style(sh,WHITE,c,4); svg.append(f'<ellipse cx="{x+60}" cy="{y+29}" rx="40" ry="16" {sty(WHITE,c,4)}/>'); L(x+20,y+93,x+100,y+93,c,4)
 elif k=='gear':
  C(x+60,y+60,44,MINT,c,5); C(x+60,y+60,16,WHITE,c,4)
  for i in range(8):
   a=i*math.pi/4; L(x+45*math.cos(a)+60,y+45*math.sin(a)+60,x+57*math.cos(a)+60,y+57*math.sin(a)+60,c,9)
 elif k=='network':
  C(x+60,y+25,14,c); C(x+20,y+91,14,c); C(x+100,y+91,14,c); L(x+60,y+39,x+20,y+77,c,5); L(x+60,y+39,x+100,y+77,c,5)
 elif k=='observe':
  C(x+49,y+48,35,None,c,6); L(x+73,y+73,x+105,y+105,c,9)
 elif k=='clock':
  C(x+60,y+60,48,WHITE,c,5); L(x+60,y+60,x+60,y+28,c,5); L(x+60,y+60,x+87,y+76,c,5)
 else: cube(x+10,y+10,100,c)
def obj(cx,y,k,name,sub='',c=TEAL,w=270):
 icon(cx-60,y,k,c); cap(cx-w/2,y+124,w,name,31,c); T(cx-w/2,y+169,w,38,sub,23,MUT,False,'center')
def term(x,y,w,cmd,z=34):
 R(x,y,w,105,INK,None,13); C(x+22,y+23,5,'E8878E'); C(x+43,y+23,5,'E6CA7D'); C(x+64,y+23,5,'8AD9C9'); T(x+25,y+40,w-50,55,cmd,z,WHITE,True,'left','Consolas')
def head(n,title,sub,kind='CONCEPT'):
 global sl,svg,block
 block=1 if n<=3 else 2 if n<=8 else 3 if n<=15 else 4 if n<=21 else 5 if n<=28 else 6
 sl=prs.slides.add_slide(prs.slide_layouts[6]); svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="J1-AM-{block:02} S{n:02}">']; R(0,0,W,H,WHITE); R(0,0,W,10,TEAL); P([(1430,10),(1600,10),(1600,160),(1510,160)],MINT)
 T(66,33,1330,34,'KUBERNETES   /   CLOUDSHOP   /   JOUR 1',22,MUT,True); T(66,86,1390,75,title,54 if len(title)<48 else 46,INK,True); R(68,177,64,7,TEAL,None,3); T(149,158,1370,50,sub,29,MUT)
 L(65,842,1535,842,LINE,2); T(66,853,900,31,'CloudShop  •  Formation Kubernetes  •  7–9 décembre 2026',20,MUT); T(1170,853,365,31,f'{kind}  |  J1-AM-{block:02}  |  S{n:02}',20,MUT,True,'right')
def end(n,msg):
 R(65,754,1470,65,DARK,None,12); T(95,765,1410,43,msg,29,WHITE,True,'center'); svg.append('</svg>'); data='\n'.join(svg); svgs.append(data); (out/f'S{n:02}.svg').write_text(data+'\n',encoding='utf-8')
def flow(items,y=320):
 # items = icon, label, subtitle, color
 count=len(items); step=1400/count; centers=[100+step*(i+.5) for i in range(count)]
 for i,(k,l,s,c) in enumerate(items):
  obj(centers[i],y,k,l,s,c,min(285,step-16))
  if i<count-1: arrow(centers[i]+85,y+59,centers[i+1]-85,y+59,MUT,4)
def panel(x,y,w,h,title,fill=PALE):
 R(x,y,w,h,fill,LINE,19); cap(x+10,y+12,w-20,title,29)
def shop(cx,y,mono=False):
 if mono: R(cx-245,y-20,490,250,WHITE,BLUE,18,3)
 obj(cx-120,y,'bag','Catalogue','',BLUE,220); obj(cx+120,y,'cart','Commandes','',TEAL,220); arrow(cx-53,y+59,cx+53,y+59,MUT,4)
 if not mono:
  R(cx-245,y-20,235,250,None,BLUE,18,3); R(cx+10,y-20,235,250,None,TEAL,18,3)
def small_state(cx,y,k,label,bad=False,c=TEAL):
 icon(cx-60,y,k,RED if bad else c); check(cx+62,y+5,bad); cap(cx-150,y+130,300,label,28,RED if bad else c)

head(1,'De l’application à Kubernetes','Une seule boutique fictive, trois jours pour comprendre et pratiquer.','ACCUEIL')
flow([('screen','Application','CloudShop',BLUE),('container','Conteneurs','Docker',TEAL),('cluster','Kubernetes','Déployer et gérer',TEAL)],320)
end(1,'Comprendre → manipuler → vérifier → expliquer.')
head(2,'Faisons connaissance','45 secondes par personne ; parler ou écrire dans le chat.','ACCUEIL')
flow([('person','Votre activité','Contexte professionnel',BLUE),('terminal','Votre expérience','Linux / Docker / Kubernetes',TEAL),('observe','Votre objectif','Une compétence concrète',TEAL)],320)
end(2,'Les attentes réelles orientent le rythme, pas le programme officiel.')
head(3,'Trois jours, un même projet','09:00–12:30  •  13:30–17:00  |  émargements 09h et 13h','ACCUEIL')
for i,(k,t,a,b,c) in enumerate([('container','Jour 1','Architecture & Docker','Cluster & scale',BLUE),('network','Jour 2','Pods & Services','Déploiement & GitOps',TEAL),('db','Jour 3','Stockage & réplication','Observabilité & diagnostic',TEAL)]):
 x=76+i*492; panel(x,250,464,372,t); icon(x+172,324,k,c); cap(x+10,468,444,a,28,c); cap(x+10,517,444,b,25,MUT)
end(3,'Aucun accès production ; les résultats seront vérifiés pendant les TP.')
head(4,'Une boutique, deux responsabilités','Le client consulte des produits et simule une commande.')
obj(215,330,'person','Client','',BLUE); arrow(310,390,500,390); shop(800,315,True); arrow(1050,390,1220,390); cap(1210,337,310,'25 € × 2',40); cap(1210,405,310,'50 €',48,TEAL)
end(4,'Pas de paiement réel, pas de commande enregistrée en base.')
head(5,'Monolithe : une unité de déploiement','Des modules distincts peuvent être livrés et exécutés ensemble.')
obj(245,335,'screen','Navigateur','',BLUE); arrow(330,395,507,395); cap(330,338,180,'HTTP',22,MUT); shop(800,315,True); cap(555,565,490,'Une seule unité CloudShop',28,BLUE); obj(1320,330,'image','Nouvelle image','Ensemble redéployé',TEAL)
end(5,'Un monolithe bien organisé peut aussi avoir plusieurs instances.')
head(6,'Microservices : deux unités séparées','Le client passe toujours par Catalogue ; Commandes a son propre déploiement.')
obj(210,330,'screen','Client','HTTP',BLUE); arrow(305,390,500,390); shop(800,315,False); cap(690,555,220,'HTTP interne',24,MUT); arrow(870,445,730,445,MUT,3); obj(1330,330,'network','Contrat','Requête / réponse',TEAL)
end(6,'Un service indépendant reste dépendant d’un contrat compatible.')
head(7,'Séparer ne supprime pas les dépendances','Deux observations historiques ENV-01 ; à vérifier pendant le TP.')
panel(65,239,715,445,'Mise à jour observée (CS-05)'); small_state(248,338,'bag','Catalogue 1.0',False,BLUE); small_state(602,338,'cart','Commandes 1.1'); arrow(330,396,520,396); cap(80,575,685,'Total inchangé : 50 €',32,TEAL)
panel(805,239,730,445,'Panne observée (CS-06)'); small_state(988,338,'bag','Produits 200',False,BLUE); small_state(1350,338,'cart','Commandes arrêtée',True); arrow(1070,396,1268,396,RED); cap(820,575,700,'Commande : HTTP 503',32,RED)
end(7,'Aucune garantie de mise à jour sans interruption.')
head(8,'Le bon choix dépend du contexte','Unité de livraison, besoin de scale et coût d’exploitation.')
panel(65,239,715,450,'Monolithe'); shop(422,318,True); cap(85,586,675,'Livraison simple · scale de l’ensemble',27,BLUE)
panel(805,239,730,450,'Microservices'); shop(1170,318,False); cap(820,586,700,'Évolution séparée · réseau à gérer',27,TEAL)
end(8,'Quel choix pour une petite équipe ? Justifiez votre réponse.')
head(9,'Un code, des dépendances maîtrisées','I Codebase  •  II Dependencies — versionner, déclarer, isoler.')
flow([('git','Git','Code versionné',BLUE),('file','Dépendances','Base Python épinglée',TEAL),('image','Image','Artefact reproductible',TEAL),('container','Exécution','Environnement connu',TEAL)],330)
end(9,'Reproductibilité facilitée, pas automatiquement garantie.')
head(10,'Changer le réglage, pas le code','III Configuration  •  IV Backing services')
obj(250,320,'gear','SHOP_MESSAGE','Réglage au lancement',BLUE); arrow(330,380,498,380); obj(580,320,'bag','Catalogue','Même image',BLUE); arrow(660,380,830,380); obj(910,320,'cart','Commandes','URL configurable',TEAL); L(1100,260,1100,605,LINE,3); obj(1330,320,'db','Base de données','TP séparé au J3',TEAL)
end(10,'Séparer configuration et code ; les contrats doivent rester compatibles.')
head(11,'Construire, préparer, exécuter','V Build / release / run  •  VI Processes')
flow([('file','Code','Sources + dépendances',BLUE),('image','Build','Image',BLUE),('tag','Release','Image + réglages',TEAL),('container','Run','Processus',TEAL)],250)
R(520,536,560,130,MINT,None,16); icon(550,541,'db'); cap(680,553,380,'État durable',29); cap(680,600,380,'Hors du processus (J3)',24,MUT)
end(11,'Un processus sans état durable local peut utiliser une base de données.')
head(12,'Un processus remplaçable et multipliable','VII Port binding  •  VIII Concurrency  •  IX Disposability')
obj(240,320,'screen','Client','HTTP',BLUE); arrow(330,380,490,380); cap(350,331,130,'8080',24); obj(570,320,'container','Instance','Port d’écoute',TEAL); arrow(655,380,785,380,MUT); R(805,242,715,348,PALE,LINE,18); cap(820,256,685,'Autre état : trois instances',29); obj(925,338,'container','A','',TEAL,180); obj(1162,338,'container','B','',TEAL,180); obj(1395,338,'container','C','',TEAL,180); cap(805,615,715,'Scale possible, pas un trajet réseau',25,TEAL)
end(12,'Démarrage rapide et arrêt propre souhaités, pas encore démontrés.')
head(13,'Rapprocher les environnements','X Dev/prod parity  •  XI Logs  •  XII Admin processes')
flow([('rack','Dev','Versions proches',BLUE),('rack','Test','Même artefact',BLUE),('rack','Prod','Concept, pas notre lab',TEAL)],260)
obj(475,494,'log','Flux de logs','Sortie standard',TEAL,380); obj(1135,494,'job','Tâche ponctuelle','Migration / Job',TEAL,380)
end(13,'Les tâches d’administration ne tournent pas forcément en permanence.')
head(14,'Extraire une responsabilité','Définir le contrat, séparer Commandes, vérifier le résultat.')
panel(65,240,715,440,'Avant : appel interne'); shop(422,325,True); cap(80,581,685,'Une unité de livraison',25,BLUE)
panel(805,240,730,440,'Après : échange HTTP'); shop(1170,325,False); cap(820,581,700,'Deux unités de livraison',25,TEAL)
end(14,'Le client conserve le même point d’entrée.')
head(15,'Garder le résultat, tester la panne','Prédire avant de montrer les résultats historiques.')
panel(65,240,715,440,'Fonction équivalente · CS-08e'); obj(285,335,'cart','2 × 25 €','',TEAL); arrow(375,392,500,392); cap(488,342,250,'50 €',46,TEAL); cap(488,410,250,'HTTP 200',30,TEAL)
panel(805,240,730,440,'Dépendance indisponible · CS-06'); small_state(980,330,'bag','Produits 200',False,BLUE); small_state(1350,330,'cart','Commande 503',True); arrow(1060,390,1268,390,RED)
end(15,'L’équivalence observée n’est pas une preuve de tous les cas possibles.')
head(16,'Qui lance réellement le conteneur ?','Chemin de contrôle simplifié — pas le trajet des requêtes HTTP.')
flow([('terminal','Docker CLI','Client',BLUE),('gear','dockerd','API / gestion',TEAL),('gear','containerd','Cycle de vie',TEAL),('container','shim / OCI','runc au démarrage',TEAL),('cube','Processus','Application',BLUE)],285)
R(75,560,1450,85,PALE,LINE,13); cap(85,575,1430,'Noyau Linux partagé · isolation des processus et des ressources',32,MUT)
end(16,'Le CLI Docker n’est pas l’application.')
head(17,'Une image, plusieurs conteneurs','Les couches de l’image sont réutilisées ; chaque instance a sa propre écriture.')
obj(240,320,'registry','Registre','pull',BLUE); arrow(330,380,490,380); obj(590,320,'layers','Image','Couches en lecture seule',TEAL); L(675,380,820,380,MUT,4); L(820,380,820,285,MUT,4); L(820,380,820,515,MUT,4); arrow(820,285,970,285); arrow(820,515,970,515); obj(1080,225,'container','Conteneur A','Écriture A',TEAL); obj(1080,455,'container','Conteneur B','Écriture B',TEAL)
end(17,'pull récupère · run crée et démarre · start relance une instance existante.')
head(18,'Récupérer puis démarrer CloudShop','Vérifier la garde, exécuter les commandes une par une.','TP')
term(65,240,1470,'docker pull python:3.12-slim-bookworm',36)
obj(255,412,'registry','Docker Hub','Image publique',BLUE); arrow(350,472,515,472); obj(600,412,'image','Python','Cache possible',BLUE); obj(980,412,'image','CloudShop','Image locale golden',TEAL); arrow(1070,472,1225,472); obj(1340,412,'container','docker run','127.0.0.1:18080',TEAL)
end(18,'Le pull Python ne lance pas CloudShop. Voir TP A/B pour run et garde.')
head(19,'Up ne signifie pas que tout fonctionne','Prédire le total ; vérifier santé, produits et commande.','TP')
obj(225,330,'screen','Navigateur','VM DaaS',BLUE); arrow(310,390,512,390); cap(330,340,180,'18080 → 8080',22); obj(620,330,'container','CloudShop','',TEAL)
R(825,260,700,390,WHITE,LINE,16); R(825,260,700,57,INK,None,9); T(850,270,650,38,'CloudShop — schéma attendu',26,WHITE,True); cap(845,338,660,'/health · /api/products',30,BLUE); cap(845,410,660,'Clavier × 2',36); cap(845,485,660,'50 €  ·  HTTP 200 attendu',40,TEAL); cap(845,574,660,'Comparer les sorties réellement obtenues.',23,MUT)
end(19,'Le navigateur de la VM utilise son propre loopback ; tunnel facultatif.')
head(20,'Observer sans modifier','Lire les sorties, exécuter seulement les commandes de lecture du TP.','TP')
term(65,239,1470,'docker ps'); flow([('observe','ps','État / ports',BLUE),('log','logs','Événements',TEAL),('terminal','exec','Commande interne',TEAL),('file','inspect','Métadonnées / identités',BLUE)],395); cap(85,665,1430,'Les commandes complètes figurent dans le TP D.',26,MUT)
end(20,'Un shell supplémentaire n’est pas le processus principal.')
head(21,'Arrêter et retrouver le même conteneur','Une instance unique ; relever les ID et les réponses HTTP.','TP')
small_state(285,320,'container','Running'); arrow(390,380,685,380); cap(420,330,240,'docker stop',28); small_state(800,320,'container','Exited',True); arrow(905,380,1200,380); cap(930,330,250,'docker start',28); small_state(1315,320,'container','Running'); cap(135,563,300,'HTTP 200',30,TEAL); cap(650,563,300,'Pas de réponse HTTP',26,RED); cap(1165,563,300,'HTTP 200',30,TEAL)
end(21,'Même ID attendu ; comparer avant / après et vérifier la reprise métier.')
head(22,'Du Dockerfile à l’image','Le build décrit la construction, pas le lancement permanent.')
R(65,242,680,440,INK,None,15); cap(90,255,630,'Dockerfile.commandes — extrait',29,WHITE)
for i,s in enumerate(['FROM python@sha256:…','WORKDIR /app','COPY …','ARG / RUN …','USER 10001:10001','CMD ["python", …]']): T(105,320+i*48,600,44,s,28,'C4E8DE',False,'left','Consolas')
arrow(760,465,945,465); obj(1065,400,'image','Image','Artefact local',TEAL); arrow(1150,465,1290,465,MUT); obj(1390,400,'container','Run ensuite','Processus',BLUE)
end(22,'Le fichier réel est fourni. COPY n’exécute pas le programme.')
head(23,'Deux images, deux responsabilités','Tags de classe distincts des images golden verrouillées.','TP')
obj(260,330,'layers','Base Python','Digest épinglé',BLUE); L(345,390,550,390,MUT,4); L(550,390,550,295,MUT,4); L(550,390,550,530,MUT,4); arrow(550,295,765,295); arrow(550,530,765,530); obj(880,235,'bag','Catalogue','Dockerfile.catalogue',BLUE); obj(880,470,'cart','Commandes','Dockerfile.commandes',TEAL); cap(1090,285,420,'class-1.0',36,BLUE); cap(1090,520,420,'class-1.0',36,TEAL)
end(23,'docker build : lire le résultat ; fallback annoncé NON BUILD, jamais écraser golden.')
head(24,'Un réseau privé relie les services','Le bridge Docker relie Catalogue et Commandes.','TP')
obj(235,335,'screen','Navigateur','VM DaaS',BLUE); arrow(320,395,510,395); cap(330,344,180,'18081',25); R(520,242,1015,443,PALE,TEAL,22,3); cap(540,258,975,'cloudshop-lab · bridge',32,TEAL); obj(790,342,'bag','Catalogue','8080',BLUE); arrow(880,402,1170,402); cap(905,349,240,'HTTP :8080',25); obj(1275,342,'cart','Commandes','Alias DNS : commandes',TEAL,370); cap(540,607,975,'Seul Catalogue publie un port hôte, sur 127.0.0.1.',27,MUT)
end(24,'Les IP internes peuvent changer : utiliser le nom de réseau.')
head(25,'Même boutique, deux chemins','Comparer les deux architectures dans la même VM.','TP')
panel(65,242,715,440,'Monolithe · port 18080'); shop(422,320,True); cap(80,580,685,'Total attendu : 50 €',30,TEAL)
panel(805,242,730,440,'Microservices · port 18081'); shop(1170,320,False); cap(820,580,700,'Total attendu : 50 €',30,TEAL)
end(25,'Relever la version et l’instance qui répond, pas seulement le prix.')
head(26,'Changer le réglage, garder l’image','Comparer identifiant image et identifiant conteneur.','TP')
obj(230,330,'image','Catalogue','class-1.0',BLUE); L(315,390,550,390,MUT,4); L(550,390,550,285,MUT,4); L(550,390,550,520,MUT,4); arrow(550,285,765,285); arrow(550,520,765,520); obj(875,225,'container','Avant','Bienvenue',BLUE); obj(875,455,'container','Après','Formation Kubernetes',BLUE); cap(1080,290,430,'Même image',32,TEAL); cap(1080,525,430,'Nouveau conteneur',32,TEAL)
end(26,'SHOP_MESSAGE au run ; Commandes reste inchangé.')
head(27,'Mettre à jour Commandes uniquement','Le tag de classe change ; le contrat métier reste compatible.','TP')
panel(65,242,715,440,'Avant'); shop(422,320,False); cap(85,590,675,'Catalogue 1.0 · Commandes class-1.0',25,MUT)
panel(805,242,730,440,'Après'); shop(1170,320,False); check(1050,315); cap(820,590,700,'Même Catalogue · Commandes class-1.1',25,TEAL)
end(27,'Version 1.1 : vérifier 50 € et le message. Aucune garantie de zéro coupure.')
head(28,'Une panne partielle, puis la reprise','Prédire les trois statuts avant l’arrêt de Commandes.','TP')
panel(65,242,715,440,'Pendant l’arrêt'); small_state(245,330,'bag','Produits 200',False,BLUE); small_state(600,330,'cart','Commande 503',True); arrow(330,390,515,390,RED)
panel(805,242,730,440,'Après start'); small_state(990,330,'bag','Catalogue',False,BLUE); small_state(1350,330,'cart','Commande 200'); arrow(1075,390,1265,390)
end(28,'La santé locale ne garantit pas la disponibilité de la fonction dépendante.')
head(29,'Distribuer une image, pas un conteneur','Public / privé : une différence de politique d’accès.')
obj(230,330,'screen','Machine A','Image locale',BLUE); arrow(315,390,590,390); obj(700,235,'registry','Public','Accès selon conditions',BLUE); obj(700,470,'lock','Privé','Accès autorisé',TEAL); L(590,390,590,295,MUT,4); L(590,390,590,530,MUT,4); arrow(590,295,630,295); arrow(590,530,630,530); L(780,295,1030,295,MUT,4); L(780,530,1030,530,MUT,4); L(1030,295,1030,530,MUT,4); arrow(1030,390,1210,390); obj(1320,330,'screen','Machine B','Image récupérée',BLUE)
end(29,'Un registre stocke et distribue ; il ne démarre pas la boutique.')
head(30,'Deux contrôles : TLS et authentification','Registre local de chaque VM, 127.0.0.1:15000.','TP')
obj(220,340,'terminal','Client','curl',BLUE); arrow(305,400,520,400); obj(640,340,'lock','TLS / CA','Vérifier le serveur',TEAL); arrow(725,400,940,400); obj(1050,340,'registry','Registry','Authentification',TEAL); R(1240,270,275,104,ROSE,None,10); cap(1250,281,255,'Sans compte',23,RED); cap(1250,320,255,'401 attendu',31,RED); R(1240,420,275,104,MINT,None,10); cap(1250,431,255,'Avec compte',23,TEAL); cap(1250,470,255,'200 attendu',31,TEAL)
end(30,'Jamais -k ; saisir le mot de passe hors partage écran.')
head(31,'Tag → push → pull','Vérifier d’abord que la destination est libre.','TP')
flow([('image','Image locale','Monolithe 1.0',BLUE),('tag','docker tag','Référence lab01',TEAL),('registry','docker push','Digest manifeste',TEAL),('image','docker pull','Cache possible',BLUE)],310)
end(31,'Comparer le digest push/pull et les ID ; ce n’est pas un pull à froid.')
head(32,'Les couches communes sont réutilisées','Le stockage du registre n’est pas la somme des tailles affichées.','TP')
for x,t,c in [(160,'Monolithe',BLUE),(1140,'Commandes 1.1',TEAL)]:
 cap(x,250,300,t,30,c)
 for i in range(4): R(x,330+i*64,300,48,SKY if i==0 and c==BLUE else MINT if i==0 else PALE,c if i==0 else LINE,6)
 cap(x,600,300,'Base commune',26,MUT)
arrow(485,490,690,490); arrow(1115,490,910,490); obj(800,405,'registry','Registre','Couches partagées',TEAL)
end(32,'Pushed · Mounted · Already exists : observer les messages réels.')
head(33,'Défi : retrouver les preuves','10 minutes · choisir les commandes · ne modifier aucun objet Docker.','TP')
obj(800,344,'screen','CloudShop','Commande simulée',TEAL); obj(230,250,'observe','État / images','',BLUE); obj(230,495,'log','Logs','',BLUE); obj(1370,250,'gear','Configuration','',TEAL); obj(1370,495,'cart','Commande','',TEAL); arrow(325,340,685,390,MUT,4); arrow(325,550,685,450,MUT,4); arrow(1275,340,915,390,MUT,4); arrow(1275,550,915,450,MUT,4)
end(33,'Noter quatre observations, une explication et le digest réellement relevé.')
head(34,'Et si nous avions plusieurs machines ?','Du pilotage manuel au besoin d’orchestration.')
panel(65,242,715,445,'Gestion manuelle'); obj(205,335,'person','Opérateur','',BLUE,230); arrow(290,395,428,395,MUT); obj(510,335,'rack','A','',BLUE,125); obj(680,335,'rack','B','',BLUE,125); cap(80,589,685,'Observer et intervenir à la main',27,MUT)
panel(805,242,730,445,'Avec orchestration'); obj(950,335,'gear','Kubernetes','',TEAL,230); arrow(1035,395,1170,395); obj(1245,335,'rack','A','',TEAL,125); obj(1415,335,'rack','B','',TEAL,125); cap(820,589,700,'Même infrastructure, consigne déclarée',27,TEAL)
end(34,'Qui maintient le nombre d’instances quand un processus disparaît ?')

prs.save(out/'J1-AM-C04a_S01-S34.pptx')
(out/'preview.html').write_text('<!doctype html><html lang="fr"><meta charset="utf-8"><title>CloudShop J1-AM C04a</title><style>body{margin:0;background:#e8eff1}section{max-width:1280px;margin:24px auto;background:#fff}svg{width:100%;height:auto}</style>'+''.join('<section>'+x+'</section>' for x in svgs)+'</html>',encoding='utf-8')
print('CREATED',len(prs.slides),'native slides;',len(svgs),'SVG')
