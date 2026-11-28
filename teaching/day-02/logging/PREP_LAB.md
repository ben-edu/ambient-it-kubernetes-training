# PREP / CLASS — J2-PM-01
[DRAFT 28/11/2026] PREPARED ; aucune VM modifiée. Snapshot Pascal en attente selon HANDOFF. 
## PREP (hors classe, après création cluster J1)
Distribuer labs/day-02/logging/{fluentd.yaml,guard-start.sh,prepare-cache.sh,probe.py,verify.sh,README.md} sous ~/cloudshop-lab. Dépendances : garde J1/configuration, snapshot J1, check-order/probe, cache/versions.lock.json DaaS. Image Fluentd v1.19.4-debian-1.0 déjà dans cache host selon historique DaaS ; vérifier localement, pas de pull. Sur VM dédiée et cluster J1 vérifié, uniquement en répétition/phase PREP autorisée :
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/logging
bash prepare-cache.sh
```
Vérifie ID host lock/architecture puis import offline par ctr séquentiel sur trois nodes. Aucune installation de workload ; si échec garder cache et sorties. Intégrer ce coût à la consolidation J1 (cluster créé pendant J1, impossible d'importer avant création), ou prévoir créneau PREP autorisé ; pas de mutation cachée pendant pause, pas de supposition image node disponible. Temps à mesurer. 
Avant CLASS confirmer isolation VM/réseau et données uniquement fictives ; accès hostPath root readOnly sensible, pas de TLS/auth, namespace non isolant. Si non établi, pas d'installation. Préparer état CloudShop, chemins CRI, image cache, ressources/disque ; vérifier pas de namespace logging ou objets précédents. Pas de nouveau téléchargement. 
## CLASS
S120 émargement, S121–123 théorie. S124 garde et accord formateur ; S125 create ns + manifeste, UID, rollouts ; S126 verify.sh (deux sources de nœuds distincts si possible, sinon PARTIAL), ordre interne ; S127 état final et métriques facultatives. Garder collecte pour suite, aucun nettoyage nominal ; retour ciblé seulement sur erreur/accord selon correction. 
## Gates
Parsing PyYAML 4 docs, vérifications scope/globs/montage/port ; Bash -n 3 scripts ; Python compile et syntaxe code embarqué, 6 assertions synthétiques de matches/select. Pas de test fluentd config, image import, hostPath/admission, API, logs réels, réseau, temps ou métier. En répétition vérifier 20 min incluant rollouts 120s chacun, discovery 10s et poll 60s + commandes, parser stdout et CRI, DS placements, maintien état app, sécurité et durée. Ajuster si besoin, ne pas réduire garde. Pas de PASS nouveau. [Journal](../../../tests/J2_PM01_LOCAL_2026-11-28.md). J3-07 réutiliser installation et approfondir collecte/analyse et adaptation de sources ; pas de réapplication historique.


[C03 PREPARED] [Pack et dépendances](../../consolidation/C03_DEPENDENCIES.md). Les 13 images futures sont destinées à l'import PREP groupé J1 via import_future.py (plan/import/verify) ; ne pas répéter les anciennes commandes d'import si les stores sont déjà conformes. Ne jamais supposer le cache node à partir du cache host. Aucun PASS ni durée réelle.

[C04c] Préférer import_future C03 vérifié ; anciens scripts PREP alternatifs, non cumulés. Fiche réseau C04C_NETWORK_GATE : isolation et données fictives obligatoires, hostPath readOnly ne restreint pas lecture à la seule glob. Installation absente/partielle bloque le gate J2 final et J3 ; noter la divergence, proposer correction contrôlée avant passage nominal. Pas de nouvelle mutation cachée. Émargement envoyé 13h, reprise 13h30.
