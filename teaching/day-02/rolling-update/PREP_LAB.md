# PREP / CLASS — J2-PM-02
[DRAFT 28/11/2026] PREPARED ; aucune VM modifiée. Snapshot Pascal en attente selon HANDOFF.
## PREP (hors classe, après création cluster J1)
Distribuer labs/day-02/rolling-update/{check.sh,check.py,traffic.sh,traffic.py,prepare-cache.sh,README.md} sous ~/cloudshop-lab. Dépendances ../../day-01/exposure/guard.sh, ../../day-01/recovery/recover-one.py, ../configuration/guard-start.sh, cache/versions.lock.json DaaS. Les images Commandes 1.0 et 1.1 sont construites dans cache DaaS, 1.1 uniquement importée par script PREP si absente, jamais pull en classe. Après création cluster J1, dans phase PREP autorisée et sur VM dédiée :
```bash
export KUBECONFIG="$HOME/.cloudshop-kubeconfig"
cd ~/cloudshop-lab/labs/day-02/rolling-update
bash prepare-cache.sh
```
Script vérifie ID host lock/amd64 et importe offline 1.1 par ctr sur trois nodes ; ne pas réimporter inutilement si déjà vérifiée. Le garde start vérifie tag exact et amd64 1.0/1.1 dans chaque store ; pas digest réel sur node. Coût import à intégrer à consolidation J1/PREP avec Fluentd et images futures, pas de mutation cachée pendant pause. Vérifier capacité transitoire, readiness, scheduling, historique révision et absence acteur concurrent. Aucun changement de stratégie, pas de nouveau YAML/secret/image. Préparer terminaux B et C (A fermé), fiche et fichiers logs privés.
## CLASS
S128–130 théorie ; S131 état initial, S132 REV et IMAGE ; S133 trafic C démarré à la fin juste avant S134 set image B et premiers samples v1.0 ; S135 état1.1 et bilan C ; S136 log1.1 ; S137 contrôle cible/UID et second trafic C démarré en fin de slide juste avant S138 undo et premiers samples v1.1 ; S139 état1.0, garde config, log1.0 si disponible, bilan. Seules mutations nominales set image et undo explicites par stagiaire après accord. Aucun script ne change d'objet, POST fictif/GET404 produisent logs. Comparaison identités manuelle, pas de protection atomique ; VM dédiée et sans concurrent. Si collecte non conforme, décision explicite formateur pour poursuite partielle, pas de PASS logs. STOP et retour ciblé sur erreur ; conserver installation et historique.
## Gates
Bash -n 3 scripts, Python compile 2 scripts, ast.parse INFO/ORDER/GET404, tests synthétiques order_ok/traffic.validate/revision_target/matches (version/message/total, cible non valide et template drift, marker/path/version). Aucun API, garde réelle, Docker/import, réseau/HTTP/Fluentd réel, temps, rollback ou test de charge. Rejouer 45 min pratique (deux fenêtres 90s, 2 rollouts 120s chacun, 2 logs discovery/poll + commandes), format API et comparaison stricte du template, coordination C/B, vrais états, timings, sécurité et oral FR. Ajuster si besoin, ne pas réduire contrôles. [Journal](../../../tests/J2_PM02_LOCAL_2026-11-28.md). 


[C03 PREPARED] [Pack et dépendances](../../consolidation/C03_DEPENDENCIES.md). Les 13 images futures sont destinées à l'import PREP groupé J1 via import_future.py (plan/import/verify) ; ne pas répéter les anciennes commandes d'import si les stores sont déjà conformes. Ne jamais supposer le cache node à partir du cache host. Aucun PASS ni durée réelle.

[C04c] Répéter orchestration B/C et échec mktemp, décalage 90s/120s, critères couverture intervalle. Si collecte non installée, chemin réduit explicitement distinct du handover nominal. Aucune nouvelle commande d'import si C03 verify conforme. Précondition garde/UID avant déclenchement.
