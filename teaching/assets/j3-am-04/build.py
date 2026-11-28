"""J3-AM-04 editable slides. build.py OUTPUT_DIR [PM06_BASE]."""
from pathlib import Path
import hashlib,sys
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent.parent/'j1-pm-06/build.py'
b=base.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()=='c62c342f81d921df38350999dda21dd4a2d93d77'
exec(b.decode().split('header(69,',1)[0].replace('J1-PM-06','J3-AM-04').replace('JOUR 1','JOUR 3'),globals())
PURPLE='6555A4'; LAV='F0EDF9'; OCHRE='B47D28'; SAND='FBEEE2'
def panel(): R(65,235,1470,477,PALE,LINE,20)
def disk(x,y,w,h,t,c=TEAL):
 R(x,y,w,h,WHITE,c,12,3); R(x+12,y+12,57,h-24,MINT,c,6,2)
 for i in range(3): L(x+21,y+24+i*12,x+60,y+24+i*12,c,2)
 T(x+81,y+8,w-92,h-16,t,24,c,True)
def database(x,y,w,h,role,detail,c):
 R(x,y,w,h,WHITE,c,15,3); R(x+24,y+31,105,h-62,MINT if c==TEAL else SKY,c,12,3)
 for i in range(3): L(x+36,y+54+i*27,x+117,y+54+i*27,c,3)
 C(x+113,y+h-48,6,c); T(x+150,y+21,w-160,53,role,34,c,True); T(x+150,y+80,w-160,48,detail,25,MUT)
def dbpair(y=340):
 database(100,y,510,160,'Primary','pg-primary-0',BLUE); database(990,y,510,160,'Standby','pg-standby-0',TEAL); arrow(625,y+80,975,y+80,PURPLE,5); cap(625,y+23,350,'WAL',31,PURPLE)
 disk(130,y+192,450,78,'PVC 2Gi · agent 0',BLUE); disk(1020,y+192,450,78,'PVC 2Gi · agent 1',TEAL); L(355,y+160,355,y+192,BLUE,3); L(1245,y+160,1245,y+192,TEAL,3)
def tp(mode):
 term(65,235,1470,103,'bash db.sh '+mode+' "$SESSION" "$VSESSION" "$SSESSION" "$DSESSION"',25); R(65,375,1470,337,PALE,LINE,20)
def labelbox(x,y,w,t,s,c=TEAL):
 R(x,y,w,122,WHITE,c,12,2); cap(x,y+12,w,t,32,c); cap(x,y+65,w,s,24,MUT)
header(184,'Deux instances : une source d’écriture','PostgreSQL Primary / Standby : réplication applicative, pas deux PVC seuls.')
panel(); cap(100,250,1400,'Une VM k3d · deux nœuds logiques',31,MUT); dbpair(326); cap(100,644,1400,'Primary : écritures et lectures     •     Standby : lectures en recovery',26,MUT); finish(184,'Le StatefulSet maintient les identités ; PostgreSQL réplique les données.')
header(185,'Du backup initial au flux WAL','Copier une base existante, puis rejouer les modifications suivantes.')
panel(); database(105,303,500,165,'Primary','base initiale',BLUE); database(995,303,500,165,'Standby','base restaurée',TEAL); arrow(621,385,980,385,PURPLE,5); cap(621,323,359,'pg_basebackup',28,PURPLE); L(355,478,355,543,BLUE,3); L(1245,478,1245,543,TEAL,3); R(105,545,500,94,WHITE,BLUE,12,2); cap(105,560,500,'Nouvelle transaction',30,BLUE); arrow(620,590,980,590,PURPLE,5); cap(620,534,360,'WAL streaming',26,PURPLE); R(995,545,500,94,WHITE,TEAL,12,2); cap(995,560,500,'Rejeu du WAL',30,TEAL); finish(185,'Le marqueur du TP sera écrit après le bootstrap, pas avant.')
header(186,'Asynchrone : le décalage est possible','Un COMMIT sur Primary n’attend pas la confirmation du Standby dans ce scénario.')
panel(); L(150,389,1450,389,BLUE,4); L(150,563,1450,563,TEAL,4); cap(97,289,290,'Primary',30,BLUE); cap(97,478,290,'Standby',30,TEAL)
for x,t in [(435,'COMMIT'),(780,'WAL envoyé')]: C(x,389,14,BLUE); cap(x-135,322,270,t,26,BLUE)
C(1090,563,14,TEAL); cap(955,580,270,'Donnée visible',26,TEAL); arrow(790,409,1073,547,PURPLE,4); R(435,421,655,61,SAND,OCHRE,10,2); cap(435,429,655,'Décalage possible — non mesuré',27,OCHRE); cap(110,651,1380,'Si le Primary est perdu avant rejeu : perte possible des dernières transactions.',24,RED); finish(186,'Pas de bascule automatique, pas de garantie zéro perte.')
header(187,'Quelles preuves pour la réplication ?','Trois contrôles complémentaires, sur les instances réelles.')
panel();
for i,(t,s,c) in enumerate([('Rôles','recovery : f / t',BLUE),('Transport','streaming / async',PURPLE),('Donnée','même marqueur',TEAL)]):
 x=103+i*477; R(x,325,438,261,WHITE,c,16,3); C(x+219,390,41,MINT if c==TEAL else LAV,c,2); check(x+219,390,22); cap(x,452,438,t,33,c); cap(x,509,438,s,26,MUT)
cap(103,636,1392,'Ready ≠ réplication • streaming ≠ preuve du contenu • un test ≠ HA',27,MUT); finish(187,'Écrire après streaming et lire le même marqueur sur Standby.')
header(188,'À vous : contrôler les préconditions','Conserver les trois couples PVC/PV ; vérifier cache, capacité et CIDR réel.','TP')
tp('prepare'); labelbox(105,423,434,'3 PVC/PV','identités et fichiers',TEAL); labelbox(583,423,434,'Cache PostgreSQL','17.12 · amd64',BLUE); labelbox(1061,423,434,'Marge VM','RAM / disque',OCHRE); cap(105,603,1390,'DB_PREFLIGHT : CIDR de agent-1 relevé, pas de namespace DB créé.',25,MUT); finish(188,'STOP si garde ou marge provisoire insuffisante.')
header(189,'À vous : créer le Primary','Secret de lab généré sans affichage ; un StatefulSet sur agent-0.','TP')
tp('primary'); database(120,427,666,167,'pg-primary-0','PostgreSQL 17.12',BLUE); disk(170,612,566,73,'PVC data-pg-primary-0',BLUE); R(846,427,631,216,WHITE,PURPLE,14,3); cap(846,447,631,'Secret + ConfigMap',32,PURPLE); cap(846,509,631,'authentification SCRAM',26,MUT); cap(846,565,631,'rôle replicator · CIDR réel',26,MUT); finish(189,'Confirmer CREER PRIMARY après vérification ; ne jamais afficher le Secret.')
header(190,'À vous : vérifier le Primary','Ready, PVC Bound, version, rôle et configuration de réplication.','TP')
tp('primary-ready'); database(125,429,671,172,'Primary','pg_is_in_recovery() = f',BLUE); disk(175,615,570,70,'PVC / PV Bound',BLUE); R(842,420,643,246,WHITE,LINE,14); cap(842,435,643,'PRIMARY_READY',32,TEAL); cap(842,500,643,'wal_level = replica',27,MUT); cap(842,554,643,'replicator : login + replication',25,MUT); cap(842,609,643,'HBA SCRAM conforme',25,MUT); finish(190,'Un seul Primary prêt ne prouve aucune réplication.')
header(191,'À vous : créer le Standby','Initialisation par pg_basebackup, puis démarrage en recovery.','TP')
tp('standby'); database(110,434,495,150,'Primary','agent-0',BLUE); database(995,434,495,150,'Standby','agent-1',TEAL); arrow(620,509,980,509,PURPLE,5); cap(620,443,360,'pg_basebackup',27,PURPLE); disk(1030,610,425,72,'PVC distinct 2Gi'); cap(110,618,495,'Primary conservé',25,MUT); finish(191,'Confirmer CREER STANDBY ; ne pas effacer un bootstrap partiel.')
header(192,'À vous : observer le flux WAL','Deux Pods Ready, deux PV distincts, sender et receiver en streaming.','TP')
tp('streaming'); database(110,433,495,153,'Primary','recovery = f',BLUE); database(995,433,495,153,'Standby','recovery = t',TEAL); arrow(620,509,980,509,PURPLE,5); cap(620,447,360,'streaming / async',26,PURPLE); cap(110,622,495,'pg_stat_replication',26,BLUE); cap(995,622,495,'pg_stat_wal_receiver',26,TEAL); finish(192,'DB_STREAMING : vérifier l’IP réelle du Standby et les rôles.')
header(193,'À vous : écrire sur le Primary','Une transaction crée la table et insère un marqueur unique après bootstrap.','TP')
tp('write'); R(110,420,1380,245,WHITE,BLUE,14,3); cap(110,435,1380,'SQL sur pg-primary-0',32,BLUE); term(140,490,1320,112,'INSERT INTO public.replication_probe VALUES (…);',29); cap(140,612,1320,'BEGIN · CREATE TABLE · INSERT · COMMIT · SELECT de contrôle',25,MUT); finish(193,'Confirmer ECRIRE PRIMARY ; conserver PRIMARY_MARKER réel.')
header(194,'À vous : lire sur le Standby','Lire uniquement ; comparer exactement la valeur insérée après bootstrap.','TP')
tp('read'); labelbox(110,432,624,'PRIMARY_MARKER','CLOUDSHOP-…',BLUE); arrow(745,493,849,493,PURPLE,4); labelbox(861,432,629,'STANDBY_MARKER','même valeur attendue',TEAL); cap(110,618,1380,'SELECT marker … WHERE marker = valeur réelle · attente bornée',26,MUT); finish(194,'REPLICATION_DATA_MATCH uniquement si les deux valeurs correspondent.')
header(195,'À vous : interpréter les rôles','Le Standby accepte des lectures, mais reste en recovery.','TP')
tp('inspect'); labelbox(110,428,650,'Primary','pg_is_in_recovery() = f',BLUE); labelbox(840,428,650,'Standby','pg_is_in_recovery() = t',TEAL); cap(110,605,1380,'transaction_read_only = on sur Standby · aucune promotion',29,PURPLE); finish(195,'Réplication observée ≠ failover automatique ni haute disponibilité physique.')
header(196,'À vous : conserver les preuves','Contrôler les ressources précédentes et les deux bases avant la suite.','TP')
tp('final'); R(105,420,1390,245,WHITE,LINE,14); cap(105,434,1390,'5 PVC/PV conservés · 7 Gi demandés',33,TEAL)
for i,(t,c) in enumerate([('TP volumes',TEAL),('StatefulSet ×2',TEAL),('Primary',BLUE),('Standby',TEAL)]):
 x=130+i*342; disk(x,504,314,79,t,c); check(x+157,620,19)
finish(196,'J3_AM04_REPLICATION_MATCH ; prochain thème : observabilité.')
stem='J3-AM-04_S184-S196'; prs.core_properties.title='J3-AM-04 — PostgreSQL et réplication'; prs.core_properties.subject='Maquettes éditables ; SRC-03 non appliqué'; prs.save(out/(stem+'.pptx'))
html='<!doctype html><html lang="fr"><meta charset="utf-8"><title>J3-AM-04</title><style>body{margin:0;background:#e8eff2}figure{max-width:1600px;margin:24px auto}svg{width:100%;height:auto;display:block}@media print{figure{margin:0;break-after:page}figure:last-child{break-after:auto}}</style>'+''.join('<figure>'+s+'</figure>' for s in svgs)+'</html>\n'
(out/(stem+'.html')).write_text(html,encoding='utf-8')
