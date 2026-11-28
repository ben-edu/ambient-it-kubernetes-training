# PREP / CLASS — J2-AM-01
[DRAFT 28/11/2026] Aucune mutation ENV-01/03. Snapshot fournisseur en attente selon HANDOFF. Rejouer après conception des trois jours et autorisation. Pas de demande de clones.
## PREP
État hérité J1-PM-06 : 1 Catalogue/3 Commandes v1.0, 2 Services, cluster cloudshop-k8s, kubeconfig dédié. Conserver les notes réelles J1 et les fichiers. Vérifier distribution du guard existant labs/day-01/exposure/guard.sh dans le ZIP C03 construit (installation DaaS ouverte), à ~/cloudshop-lab/labs/day-01/exposure/guard.sh ; ce fichier ne faisait pas partie des 18 initiaux. Aucun nouveau script, manifeste, image ni installation requis. Le [README du lab](../../../labs/day-02/recap/README.md) documente la réutilisation. Prévoir accès DaaS et session avec groupe docker actif ; le tunnel navigateur n'est pas exigé pour ce bloc.
## CLASS
Prévoir émargement Digiforma à 09:00, mesurer sa durée à part. S75–S77 rappel/concept, S78 lecture seule : export kubeconfig de session si nécessaire, guard existant, get deployments/pods/svc. Aucune commande delete, apply, scale ou cluster create. Ne pas supposer la conservation de chaque UID/placement depuis J1 ; relever changements.
## Gates
Répétition : continuité réelle J1→J2, accès/session, garde, observations et durée, maîtrise orale, compréhension. Si divergence, garder preuve et diagnostic, sans correction aveugle ; ne pas lancer le TP suivant en mutation avant résolution. Aucun PASS nouveau, pas de test métier ni navigateur dans ce bloc. Temps provisoire. Préserver état pour J2-AM-02.

[C04b] Tunnel A fermé à S74, pas exigé pour S78 ; vérifier que PREP import_future C03 a été exécutée/validée si son créneau est approuvé ; pas de mutation cachée pendant le rappel. Aucun PASS nouveau.

[C04c] Avant S78, vérifier preuve PREP import_future.py verify si parcours nominal ; en absence, décider chemin réduit et différer toute mutation qui exige le cache, pas de nouveau pull ou import caché. Contrôle du fichier dédié avant garde ; durée 5 min à mesurer.
