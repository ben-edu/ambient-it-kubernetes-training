export function render(id,title,left,right,kind){
const B="#487FB5",T="#238C81",N="#18364D",G="#64748B",R="#C73D43",L="#EAF2F7",E="#E1F2ED",W="#FFFFFF";
const e=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
const tx=(x,y,s,z=27,c=N,w=600)=>'<text x="'+x+'" y="'+y+'" font-family="Arial,sans-serif" font-size="'+z+'" font-weight="'+w+'" fill="'+c+'" text-anchor="middle">'+e(s)+'</text>';
const rr=(x,y,w,h,c,st="none",rx=15)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+rx+'" fill="'+c+'" stroke="'+st+'" stroke-width="3"/>';
const pp=(d,c="none",s=N,w=4)=>'<path d="'+d+'" fill="'+c+'" stroke="'+s+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round"/>';
const cc=(x,y,r,c,st="none")=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" stroke="'+st+'" stroke-width="3"/>';
const arrow=(x,y,X,Y,c=G)=>{let k=Math.atan2(Y-y,X-x),a=X-12*Math.cos(k),b=Y-12*Math.sin(k);return pp('M'+x+' '+y+' L'+a+' '+b,"none",c,4)+pp('M'+X+' '+Y+' L'+(a+7*Math.sin(k))+' '+(b-7*Math.cos(k))+' L'+(a-7*Math.sin(k))+' '+(b+7*Math.cos(k))+' Z',c,c,1)};
const ico=(n,x,y,s=1,col=B)=>{let q="";
if(n==="git")q=pp("M30 20 V100 M30 78 Q30 55 76 55 V26","none",col,7)+[ [30,20],[30,100],[76,26] ].map(([a,b])=>cc(a,b,11,W,col)).join("");
if(n==="file")q=pp("M24 7 H76 L98 29 V112 H24 Z",W,N)+pp("M76 7 V29 H98 M39 50 H81 M39 67 H81 M39 84 H69","none",col,5);
if(n==="box")q=pp("M6 30 L60 6 L114 30 V88 L60 114 L6 88 Z",L,N)+pp("M6 30 L60 56 L114 30 M60 56 V114 M31 19 L85 44","none",col,4);
if(n==="gear")q=cc(60,60,38,L,col)+cc(60,60,15,W,N)+Array.from({length:8},(_,i)=>'<rect x="53" y="8" width="14" height="18" rx="3" fill="'+col+'" transform="rotate('+i*45+' 60 60)"/>').join("");
if(n==="db")q=pp("M13 29 V91 C13 114 107 114 107 91 V29 Z",E,N)+ '<ellipse cx="60" cy="29" rx="47" ry="17" fill="'+W+'" stroke="'+col+'" stroke-width="4"/>'+pp("M13 59 C13 82 107 82 107 59","none",col);
if(n==="shop")q=rr(17,43,86,69,W,N,6)+pp("M8 43 L20 13 H100 L112 43 Z",col,N)+pp("M36 14 L29 43 M60 14 V43 M84 14 L91 43","none",W,5)+rr(27,57,35,35,L,N,3)+rr(74,59,18,53,"#F9E7C9",N,3);
if(n==="cart")q=pp("M4 15 H18 L32 78 H97 L114 30 H23",E,N,5)+pp("M45 35 V68 M65 35 V68 M85 35 V68","none",col)+cc(43,96,9,col,N)+cc(87,96,9,col,N);
if(n==="screen")q=rr(10,13,100,76,W,N,7)+rr(20,23,80,56,L,"none",4)+pp("M2 94 H118 L105 107 H15 Z",G,N,3)+pp("M34 40 H86 M34 55 H76","none",col);
if(n==="server")q=[10,46,82].map(Y=>rr(10,Y,100,28,L,N,5)+cc(24,Y+14,5,col)+pp("M40 "+(Y+14)+" H93","none",G,3)).join("");
if(n==="terminal")q=rr(5,12,110,94,N,"none",9)+pp("M23 40 L42 57 L23 74 M51 76 H92","none","#A7E9D8",5);
if(n==="clock")q=cc(60,60,49,W,N)+pp("M60 26 V60 L88 76","none",col,5);
if(n==="check")q=cc(60,60,46,E,col)+pp("M35 60 L53 79 L86 40","none",col,9);
if(n==="cross")q=cc(60,60,46,"#FBE7E8",R)+pp("M35 35 L85 85 M85 35 L35 85","none",R,9);
if(n==="log")q=[20,47,74].map(Y=>cc(20,Y,5,col)+pp("M35 "+Y+" H105","none",N,5)).join("");
if(n==="port")q=rr(18,12,84,94,L,N,10)+rr(37,30,46,44,W,col,6)+pp("M46 49 H74 M46 61 H74 M60 75 V109","none",col,5);
return '<g transform="translate('+x+' '+y+') scale('+s+')">'+q+'</g>';};
const obj=(n,x,y,label,c=B,s=1.12)=>ico(n,x-60*s,y,s,c)+tx(x,y+132*s,label,25,N,600);
let q="";
const line=(y)=>pp("M64 "+y+" H1216","none","#CEDDE5",2);
if(kind==="code"){q+=obj("git",170,215,"Git",B,1.3)+arrow(262,286,389,286)+obj("file",460,215,"Code CloudShop",B,1.3)+arrow(549,286,672,286)+obj("box",744,215,"Dépendances",T,1.3)+arrow(835,286,960,286)+obj("server",1040,215,"Exécution",T,1.3)+tx(640,525,"Versionner • déclarer • isoler",37,N,700)+tx(640,575,"Un environnement reproductible",28,G,400);}
if(kind==="config"){q+=obj("gear",180,207,"SHOP_MESSAGE",B,1.2)+arrow(263,273,381,273)+obj("shop",462,207,"Catalogue",B,1.2)+arrow(546,273,666,273)+obj("cart",747,207,"Commandes",T,1.2)+arrow(832,273,953,273)+obj("db",1040,207,"Base (J3)",T,1.2)+tx(320,218,"env",22,G)+tx(606,218,"URL",22,G)+tx(895,218,"exemple futur",19,G)+line(410)+obj("box",360,442,"Même image",B,.9)+arrow(430,490,625,490)+obj("gear",700,442,"Réglage différent",T,.9)+tx(1000,504,"Sans rebuild",32,T,700);}
if(kind==="release"){q+=obj("file",140,220,"Code",B,1.1)+arrow(222,280,321,280)+obj("box",394,220,"Build",B,1.1)+arrow(473,280,566,280)+obj("gear",641,220,"Release",T,1.1)+arrow(721,280,815,280)+obj("server",894,220,"Run",T,1.1)+arrow(973,280,1045,280)+obj("cart",1120,220,"Commande",T,.95)+line(414)+ico("server",190,447,1.1,T)+ico("server",360,447,1.1,T)+arrow(510,510,718,510)+ico("db",760,447,1.1,B)+tx(440,605,"Processus remplaçables",27)+tx(978,507,"État durable",30)+tx(978,545,"hors processus (J3)",22,G,400);}
if(kind==="runtime"){q+=obj("screen",145,211,"Client",B,1.1)+arrow(230,275,332,275)+obj("port",405,211,"8080",B,1.1)+arrow(488,275,604,275)+obj("server",678,211,"Processus A",T,1.1)+ico("server",910,211,1.1,T)+ico("server",1040,211,1.1,T)+tx(1035,356,"Plus d’instances",25)+arrow(765,275,895,275)+line(418)+ico("server",215,454,1,T)+ico("cross",320,455,.65,R)+arrow(450,515,620,515)+ico("server",657,454,1,T)+ico("check",763,455,.65,T)+ico("clock",950,454,.9,T)+tx(640,615,"Démarrage rapide • arrêt propre • remplacement",27);}
if(kind==="ops"){q+=obj("screen",150,212,"Dev",B,1.0)+arrow(223,268,315,268)+obj("screen",390,212,"Test",B,1.0)+arrow(462,268,554,268)+obj("server",630,212,"Prod (concept)",G,1.0)+tx(390,390,"Versions et environnements proches",28)+line(420)+ico("server",90,449,1,T)+arrow(221,507,310,507)+ico("log",330,449,1,B)+tx(510,503,"Flux de logs",30)+ico("terminal",810,449,1,T)+arrow(942,507,1016,507)+ico("check",1032,449,1,T)+tx(931,613,"Tâche ponctuelle",27);}
if(kind==="extract"){q+=rr(65,205,510,255,L,N,24)+ico("shop",135,260,1.25,B)+ico("cart",365,260,1.25,T)+arrow(290,327,351,327)+tx(320,238,"Une unité",29)+tx(320,439,"Appel interne",24,G)+arrow(590,331,690,331)+rr(708,205,225,255,L,B,24)+rr(980,205,225,255,E,T,24)+ico("shop",748,260,1.2,B)+ico("cart",1020,260,1.2,T)+arrow(940,311,973,311)+arrow(973,347,940,347)+tx(957,278,"HTTP",19,G)+tx(820,435,"Catalogue",26)+tx(1092,435,"Commandes",26)+tx(640,550,"1. Définir le contrat   2. Extraire   3. Vérifier",32)+tx(640,602,"Le client conserve le même point d’entrée",26,G,400);}
if(kind==="verify"){q+=ico("shop",92,215,1.15,B)+arrow(235,280,350,280)+ico("cart",370,215,1.15,T)+arrow(514,280,620,280)+ico("check",650,215,1.1,T)+tx(900,274,"2 × 25 € = 50 €",36,T,700)+tx(900,318,"HTTP 200",28,T)+line(410)+ico("shop",92,447,1.05,B)+ico("check",210,455,.65,T)+arrow(307,506,430,506,R)+ico("cart",454,447,1.05,T)+ico("cross",564,449,.65,R)+tx(891,493,"Produits : 200",31,T,700)+tx(891,543,"Commande : 503",31,R,700)+tx(640,620,"CS-08e • CS-06 — observations du laboratoire",24,G,400);}
return '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720" role="img"><title>'+e(id+" — "+title)+'</title><rect width="1280" height="720" fill="#FAFCFD"/><rect width="1280" height="10" fill="'+N+'"/>'+tx(640,53,"JOUR 1 / CLOUDSHOP",20,G,700)+tx(640,118,title,title.length>55?37:46,N,700)+tx(315,168,left,25,B,700)+tx(965,168,right,25,T,700)+q+line(657)+tx(640,689,"Kubernetes • J1-AM-03-"+id+" • maquette v0.1",19,G,400)+'</svg>';
}