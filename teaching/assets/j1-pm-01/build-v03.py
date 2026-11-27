"""J1-PM-01 v0.3 — native editable PPTX and matching SVG, 1600x900.
Dependency: python-pptx. Run: python build.py [output directory].
Original illustrations; no official template or external logo embedded.
"""
from pathlib import Path
from html import escape
import math, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement

W,H=1600,900
S=7620
INK='172B3B'; MUT='526878'; TEAL='087F78'; DARK='075B60'; MINT='E5F5EF'; LINE='D4E1E5'; WHITE='FFFFFF'; PALE='F4F8FA'; BLUE='2877BD'; SKY='E7F1FB'; RED='C84452'; ROSE='FCEBED'; GRAY='9BAAB5'; AMBER='C48935'
prs=Presentation(); prs.slide_width=W*S; prs.slide_height=H*S
scenes=[]; ops=[]
def R(x,y,w,h,fill=WHITE,stroke=None,r=0,sw=2): ops.append(('r',x,y,w,h,fill,stroke,r,sw))
def C(x,y,r,fill,stroke=None,sw=2): ops.append(('c',x,y,r,fill,stroke,sw))
def L(x1,y1,x2,y2,color=LINE,sw=3): ops.append(('l',x1,y1,x2,y2,color,sw))
def P(points,fill,stroke=None,sw=2): ops.append(('p',points,fill,stroke,sw))
def T(x,y,w,h,s,size=30,color=INK,bold=False,align='left',font='Arial'): ops.append(('t',x,y,w,h,s,size,color,bold,align,font))
def arrow(x1,y1,x2,y2,color=TEAL,sw=5,head=16):
 a=math.atan2(y2-y1,x2-x1); ux,uy=math.cos(a),math.sin(a); bx,by=x2-head*ux,y2-head*uy
 L(x1,y1,bx,by,color,sw); P([(x2,y2),(bx-head*.5*uy,by+head*.5*ux),(bx+head*.5*uy,by-head*.5*ux)],color)
def route(points,color=TEAL,sw=4):
 for (x,y),(xx,yy) in zip(points[:-2],points[1:-1]): L(x,y,xx,yy,color,sw)
 arrow(*points[-2],*points[-1],color,sw)
def check(x,y,r=17,color=TEAL):
 C(x,y,r,color); L(x-r*.48,y,x-r*.12,y+r*.35,WHITE,4); L(x-r*.12,y+r*.35,x+r*.55,y-r*.42,WHITE,4)
def cross(x,y,r=17):
 C(x,y,r,RED); L(x-r*.4,y-r*.4,x+r*.4,y+r*.4,WHITE,4); L(x-r*.4,y+r*.4,x+r*.4,y-r*.4,WHITE,4)
def cube(x,y,s,color=TEAL):
 pts=[(x+s*.5,y),(x+s,y+s*.27),(x+s,y+s*.78),(x+s*.5,y+s),(x,y+s*.78),(x,y+s*.27)]
 P(pts,None,color,max(2,s*.06)); L(x,y+s*.27,x+s*.5,y+s*.52,color,max(2,s*.06)); L(x+s,y+s*.27,x+s*.5,y+s*.52,color,max(2,s*.06)); L(x+s*.5,y+s*.52,x+s*.5,y+s,color,max(2,s*.06))
def tile(x,y,w=100,h=85,state='ok',label=False):
 f=TEAL if state=='ok' else MINT if state=='new' else ROSE
 st=TEAL if state!='missing' else RED
 R(x,y,w,h,f,st,13,3 if state!='ok' else 1)
 if state=='missing':
  L(x+w*.39,y+h*.32,x+w*.61,y+h*.68,RED,5); L(x+w*.61,y+h*.32,x+w*.39,y+h*.68,RED,5)
 else: cube(x+w/2-h*.27,y+h*.23,h*.54,WHITE if state=='ok' else TEAL)
 if label: T(x,y+h+5,w,28,'nouveau' if state=='new' else 'absente',20,TEAL if state=='new' else RED,True,'center')
def server(x,y,w,h,states,title):
 R(x+6,y+7,w,h,'E6EDF0',None,18); R(x,y,w,h,WHITE,LINE,18,2); R(x,y,w,42,INK,None,13); R(x,y+24,w,18,INK)
 C(x+20,y+20,5,'B0DAD1'); C(x+37,y+20,5,'C2D3DE'); T(x+55,y+3,w-65,36,title,21,WHITE,True)
 pad=15; th=(h-42-3*pad)/2
 for i,state in enumerate(states): tile(x+pad,y+42+pad+i*(th+pad),w-2*pad,th,state)
def rack(x,y,w=90,h=132):
 R(x+4,y+5,w,h,'DEE8EC',None,10); R(x,y,w,h,WHITE,'97ACB6',9,2)
 for i in range(3):
  yy=y+9+i*(h-16)/3; R(x+8,yy,w-16,(h-22)/3,INK,None,4); C(x+18,yy+(h-22)/6,3,'B2ECDD'); L(x+29,yy+(h-22)/6,x+w-15,yy+(h-22)/6,'9AB5C2',2)
def person(x,y,s=1):
 # Head, hair, shirt and laptop: original flat illustration.
 C(x+72*s,y+38*s,29*s,INK); C(x+72*s,y+43*s,22*s,'F2D8C6'); R(x+44*s,y+16*s,55*s,19*s,INK,None,9*s)
 R(x+21*s,y+75*s,103*s,81*s,TEAL,None,30*s); R(x+10*s,y+130*s,125*s,12*s,INK,None,5*s)
 P([(x+42*s,y+105*s),(x+142*s,y+105*s),(x+130*s,y+168*s),(x+31*s,y+168*s)],INK); C(x+87*s,y+137*s,6*s,'E4F2EF')
 L(x+23*s,y+172*s,x+144*s,y+172*s,INK,5*s)
def icon(x,y,kind,size=58,color=TEAL):
 C(x,y,size/2,MINT if color==TEAL else SKY)
 if kind=='observe':
  C(x-4,y-5,size*.16,None,color,4); L(x+5,y+5,x+15,y+16,color,5)
 elif kind=='restart':
  for i in range(8):
   a=-.8+i*math.pi/5; b=a+math.pi/5; L(x+14*math.cos(a),y+14*math.sin(a),x+14*math.cos(b),y+14*math.sin(b),color,4)
  P([(x+18,y-13),(x+6,y-15),(x+15,y-2)],color)
 elif kind=='place':
  C(x,y-6,11,None,color,4); P([(x-11,y),(x+11,y),(x,y+18)],color); C(x,y-6,4,WHITE)
 elif kind=='doc':
  R(x-13,y-17,25,34,WHITE,color,3,3); L(x-7,y-6,x+6,y-6,color,3); L(x-7,y+3,x+6,y+3,color,3)
 elif kind=='tag':
  P([(x-17,y-13),(x+2,y-13),(x+17,y+2),(x+1,y+18),(x-17,y+1)],None,color,3); C(x-8,y-5,3,color)
 elif kind=='status':
  L(x-18,y,x-9,y,color,3); L(x-9,y,x-3,y-13,color,3); L(x-3,y-13,x+4,y+12,color,3); L(x+4,y+12,x+11,y,color,3); L(x+11,y,x+18,y,color,3)
 else:
  R(x-16,y-13,32,26,None,color,3,3); L(x-7,y+7,x+7,y+7,color,3)
def helm(x,y,r=57):
 pts=[(x+r*math.cos(-math.pi/2+2*math.pi*i/7),y+r*math.sin(-math.pi/2+2*math.pi*i/7)) for i in range(7)]
 P(pts,BLUE); C(x,y,r*.54,None,WHITE,5)
 for i in range(7):
  a=2*math.pi*i/7; L(x+r*.16*math.cos(a),y+r*.16*math.sin(a),x+r*.75*math.cos(a),y+r*.75*math.sin(a),WHITE,5)
 C(x,y,r*.16,WHITE)
def header(n,title,sub,kind='CONCEPT'):
 global ops
 ops=[]; R(0,0,W,H,WHITE); R(0,0,W,10,TEAL); P([(1330,10),(1600,10),(1600,160),(1510,160)],MINT)
 T(66,33,1240,34,'KUBERNETES   /   CLOUDSHOP   /   JOUR 1',22,MUT,True)
 T(66,86,1380,77,title,57,INK,True); R(68,177,64,7,TEAL,None,3); T(149,158,1320,48,sub,30,MUT)
 helm(1513,79,49)
 L(65,842,1535,842,LINE,2); T(66,853,900,31,'Ambient IT  •  Kubernetes  •  J1-PM-01',20,MUT); T(1170,853,365,31,kind+'     |     S'+str(n),20,MUT,True,'right')
def banner(s,color=DARK):
 R(65,754,1470,65,color,None,12); T(95,765,1410,43,s,30,WHITE,True,'center')
def finish(n): scenes.append((n,list(ops)))

header(35,'Pourquoi Kubernetes ?','Quand les instances se multiplient, le pilotage devient un problème.')
R(66,234,1000,488,PALE,LINE,24); T(93,250,915,45,'Sans orchestration',32,INK,True)
server(337,324,238,270,['ok','missing'],'Machine A'); server(744,324,238,270,['ok'],'Machine B')
person(112,381,1.05); T(93,574,185,40,'Opérateur',23,MUT,True,'center'); arrow(269,457,329,457,MUT,4); route([(269,494),(302,494),(302,634),(863,634),(863,604)],MUT,4)
T(327,662,652,35,'2 instances actives · 1 instance disparue',27,RED,True,'center')
R(1102,234,433,488,WHITE,LINE,24); T(1130,260,370,45,'Qui s’en charge ?',32,INK,True)
for i,(k,s) in enumerate([('observe','Détecter la panne'),('restart','Relancer une instance'),('place','Choisir la machine')]):
 yy=353+i*115; icon(1169,yy,k,73); T(1222,yy-24,290,48,s,25,INK,True)
banner('Une image ne suffit pas pour gérer toutes ses instances.'); finish(35)

header(36,'État souhaité ≠ état réel','La consigne reste la même, même lorsqu’une instance disparaît.')
for y,title,num,fill,col in [(245,'ÉTAT SOUHAITÉ','3',MINT,TEAL),(463,'ÉTAT RÉEL','2',ROSE,RED)]:
 R(66,y,1110,184,fill,None,22); icon(129,y+52,'doc' if num=='3' else 'observe',68,TEAL if num=='3' else BLUE); T(180,y+20,390,54,title,31,col,True); T(180,y+76,370,78,num+' instances',43,INK,True)
 for i in range(3): tile(575+i*190,y+35,155,113,'missing' if num=='2' and i==2 else 'ok')
R(1204,245,331,402,PALE,LINE,22); T(1224,268,291,48,'ÉCART',30,MUT,True,'center'); T(1224,330,291,145,'1',118,RED,True,'center'); T(1225,490,289,50,'instance manquante',29,INK,True,'center'); T(1225,555,289,43,'3 − 2 = 1',32,TEAL,True,'center')
banner('L’objectif : rapprocher la réalité de la consigne.'); finish(36)

header(37,'Réconcilier en continu','Kubernetes observe, compare et agit pour rapprocher les deux états.')
R(66,252,338,333,MINT,None,22); icon(235,302,'doc',65); T(88,350,294,53,'Déclarer',38,DARK,True,'center'); T(88,410,294,40,'3 instances',30,INK,True,'center')
for i in range(3): tile(100+i*91,482,80,68)
arrow(417,418,494,418); R(507,252,330,333,SKY,None,22); helm(672,351,62); T(528,428,288,53,'Réconcilier',36,INK,True,'center'); T(528,484,288,42,'Comparer · agir',27,MUT,False,'center'); arrow(851,418,927,418)
R(940,252,595,333,PALE,LINE,22); T(963,266,548,42,'Même infrastructure',30,INK,True,'center'); server(972,323,250,220,['ok','new'],'Machine A'); server(1260,323,245,220,['ok'],'Machine B'); T(962,550,550,30,'3 instances · placement illustratif',23,TEAL,True,'center')
route([(1240,595),(1240,677),(672,677),(672,596)],TEAL,5); T(754,690,430,36,'Observer de nouveau',28,TEAL,True,'center')
banner('Convergence si l’image, les ressources et le cluster le permettent.'); finish(37)

header(38,'Un cluster, plusieurs environnements','Même modèle Kubernetes, infrastructures et responsabilités différentes.')
for x,name,desc in [(65,'Local / DaaS','Un seul hôte'),(568,'Datacenter','Machines distinctes possibles'),(1071,'Cloud','Service géré possible')]:
 R(x,240,464,473,WHITE,LINE,22); R(x,240,464,67,DARK,None,18); R(x,281,464,26,DARK); T(x+15,252,434,45,name,34,WHITE,True,'center'); T(x+12,643,440,48,desc,25,MUT,True,'center')
# Local: one host boundary with three logical nodes.
R(93,333,408,280,PALE,'A7BAC4',17,2); T(106,346,382,42,'1 VM Ubuntu · Docker',27,INK,True,'center'); R(110,399,374,182,SKY,'8DB6D9',14,2); T(125,408,344,35,'k3d · 3 nœuds logiques',24,BLUE,True,'center')
for i,name in enumerate(['Server','Agent','Agent']): rack(137+i*115,458,90,83); T(126+i*115,545,111,30,name,21,MUT,True,'center')
# Datacenter: distinct host boundaries.
for i in range(3):
 x=589+i*142; R(x,357,134,219,PALE,LINE,12); rack(x+23,386,88,116); T(x+5,519,124,39,'VM / serveur',19,MUT,True,'center'); L(x+67,576,x+67,599,MUT,3)
L(656,599,940,599,MUT,3)
# Cloud: managed control plane may be separate.
R(1104,335,398,108,SKY,'8DB6D9',17); helm(1161,389,39); T(1212,353,272,73,'Control plane\ngéré (option)',28,BLUE,True)
for i in range(3):
 x=1110+i*133; route([(1303,446),(1303,467),(x+59,467),(x+59,487)],MUT,3); rack(x+17,495,85,108)
banner('3 nœuds k3d ≠ 3 machines indépendantes.'); finish(38)

header(39,'À vous : observer avant d’agir','Activité individuelle · 5 minutes · lecture seule','TP')
R(65,242,740,472,PALE,LINE,22); R(91,271,688,157,INK,None,15); C(117,296,6,'E8878E'); C(138,296,6,'E6CA7D'); C(159,296,6,'8AD9C9'); T(185,278,560,39,'Terminal Ubuntu',23,'BBD0D8'); T(126,333,620,74,'$ docker ps',51,WHITE,True,'left','Consolas')
for i,(k,label,desc) in enumerate([('tag','IMAGE','Quelle version ?'),('status','STATUS','En cours d’exécution ?'),('name','NAMES','Quelle instance ?')]):
 yy=478+i*75; icon(130,yy,k,54); T(173,yy-23,178,46,label,27,TEAL,True); T(354,yy-23,419,46,desc,26,INK)
R(840,242,695,472,MINT,None,22); T(870,268,635,55,'Notre consigne',38,DARK,True,'center'); T(870,330,635,48,'3 instances Commandes',31,INK,True,'center')
for i in range(3): tile(931+i*175,409,150,119)
T(868,560,639,50,'Combien en manque-t-il ?',37,DARK,True,'center'); T(868,619,639,46,'Notez le nombre réellement observé.',28,MUT,False,'center')
banner('Observer · compter · expliquer — ne rien créer ni arrêter.'); finish(39)

# Common backend: every diagram element and text remains a native PPTX object.
def rgb(c): return RGBColor.from_string(c)
def style(sh,fill,stroke,sw):
 spPr=sh._element.spPr
 if spPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}effectLst") is None: spPr.append(OxmlElement("a:effectLst"))
 if fill: sh.fill.solid(); sh.fill.fore_color.rgb=rgb(fill)
 elif hasattr(sh,"fill"): sh.fill.background()
 if stroke: sh.line.color.rgb=rgb(stroke); sh.line.width=Pt(sw*.6)
 else: sh.line.fill.background()
def svg_color(c): return '#'+c if c else 'none'
def svg_style(f,st,sw): return f'fill="{svg_color(f)}" stroke="{svg_color(st)}" stroke-width="{sw}"'
def render(n,items,out):
 slide=prs.slides.add_slide(prs.slide_layouts[6]); svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="J1-PM-01 S{n}">']
 for op in items:
  typ,*v=op
  if typ=='r':
   x,y,w,h,f,st,r,sw=v; sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,round(x*S),round(y*S),round(w*S),round(h*S));
   if r: sh.adjustments[0]=min(.5,r/min(w,h))
   style(sh,f,st,sw); svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {svg_style(f,st,sw)}/>')
  elif typ=='c':
   x,y,r,f,st,sw=v; sh=slide.shapes.add_shape(MSO_SHAPE.OVAL,round((x-r)*S),round((y-r)*S),round(2*r*S),round(2*r*S)); style(sh,f,st,sw); svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" {svg_style(f,st,sw)}/>')
  elif typ=='l':
   x,y,xx,yy,c,sw=v; sh=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,round(x*S),round(y*S),round(xx*S),round(yy*S)); style(sh,None,c,sw); svg.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="#{c}" stroke-width="{sw}" stroke-linecap="round"/>')
  elif typ=='p':
   points,f,st,sw=v; fb=slide.shapes.build_freeform(*points[0],scale=S); fb.add_line_segments(points[1:],close=True); sh=fb.convert_to_shape(); style(sh,f,st,sw); coords=' '.join(f'{x},{y}' for x,y in points); svg.append(f'<polygon points="{coords}" {svg_style(f,st,sw)} stroke-linejoin="round"/>')
  else:
   x,y,w,h,s,z,c,b,a,font=v; sh=slide.shapes.add_textbox(round(x*S),round(y*S),round(w*S),round(h*S)); tf=sh.text_frame; tf.clear(); tf.word_wrap=False; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
   lines=s.split('\n');
   for i,ss in enumerate(lines):
    p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[a]; p.space_before=p.space_after=Pt(0); p.line_spacing=Pt(z*.6*1.05); run=p.add_run(); run.text=ss; run.font.name=font; run.font.size=Pt(z*.6); run.font.bold=b; run.font.color.rgb=rgb(c)
    xx={'left':x,'center':x+w/2,'right':x+w}[a]; yy=y+h/2+(i-(len(lines)-1)/2)*z*1.05; anchor={'left':'start','center':'middle','right':'end'}[a]; svg.append(f'<text x="{xx}" y="{yy}" dominant-baseline="central" text-anchor="{anchor}" font-family="{font},sans-serif" font-size="{z}" font-weight="{700 if b else 400}" fill="#{c}">{escape(ss)}</text>')
 svg.append('</svg>'); (out/f'S{n}.svg').write_text('\n'.join(svg)+'\n',encoding='utf-8'); return '\n'.join(svg)

out=Path(sys.argv[1] if len(sys.argv)>1 else '.'); out.mkdir(parents=True,exist_ok=True)
svgs=[render(n,items,out) for n,items in scenes]
prs.core_properties.title='J1-PM-01 — Pourquoi Kubernetes ? — v0.3'; prs.core_properties.subject='Maquettes éditables S35–S39 ; SRC-03 non appliqué'; prs.save(out/'J1-PM-01_v03.pptx')
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J1-PM-01 v0.3</title><style>body{margin:0;background:#e8eff2;font:18px Arial}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/'preview.html').write_text(html,encoding='utf-8')
