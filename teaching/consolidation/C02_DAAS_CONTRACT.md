# C02 — contrat de préparation J1-AM / DaaS
[PREPARED 28/11/2026] Application des écarts C01-01/02/03 à la source, pas de validation VM. [Audit C01](C01_AUDIT_2026-11-28.md). Base C01 848c63406ffb20d869cde52743504da0a0b4a7f3.
## Contrat actif
- VM Ubuntu24.04 amd64 KVM dédiée, Docker local 29.10.0, droits utilisateur Docker ; aucun cluster avant J1-PM-02. Le garde vérifie ces propriétés, pas l'identité fournisseur ni l'isolation inter-VM. Snapshot/restauration confirmés et autorisation avant PREP mutante.
- Racine ~/cloudshop-lab, sources ~/cloudshop-lab/labs/cloudshop, scripts ~/cloudshop-lab/labs/day-01/morning. C03 construira le pack complet expurgé et vérifiera ses dépendances et blobs ; le pack initial 18 fichiers n'est pas ce pack.
- Quatre tags golden locaux restent immuables pendant les TP : cloudshop-monolith:1.0, cloudshop-catalogue:1.0, cloudshop-commandes:1.0, cloudshop-commandes:1.1. Les IDs sont ceux de cache/versions.lock.json local DaaS, pas ceux d'ENV01. Le garde vérifie aussi registry:3 et la base Python épinglée. Aucun rewrite lock, aucun overwrite golden, aucun pull registry:3 non contrôlé. Le pull public python:3.12-slim-bookworm reste une référence mutable distincte du digest de base.
| Activité | Référence image locale | Cible registre éventuelle |
|---|---|---|
| S18 monolithe préparé | cloudshop-monolith:1.0 | 127.0.0.1:15000/lab01/cloudshop-monolith:1.0 |
| S23 build Catalogue | cloudshop-catalogue:class-1.0 | aucune |
| S23 build Commandes | cloudshop-commandes:class-1.0 | aucune |
| S27 build Commandes v1.1 | cloudshop-commandes:class-1.1 | 127.0.0.1:15000/lab01/cloudshop-commandes:class-1.1 |
| J1-PM-04 import | cloudshop-catalogue:1.0 et cloudshop-commandes:1.0 | import direct ctr, pas registry local |
| J2-PM update | cloudshop-commandes:1.1 | golden, pas class-* |
La version applicative interne reste 1.0/1.1 ; un tag n'est pas le contenu du fichier VERSION. Fallback après accord : am.sh fallback-* ajoute uniquement le tag class-* absent au golden correspondant ; noter NON BUILD. Aucun tag existant écrasé. Si build partiel, STOP et diagnostic avant choix ciblé. Pas de nouveau nom de conteneur, réseau, port ou changement code métier.
## PREP vs CLASS
PREP après snapshot/individualisation : installer le pack C03, vérifier le cache, dépendances, permissions, préparer un registre par VM avec CA/clé et compte fictif uniques localement ; ne jamais cloner le registre actif, volume, CA privée, htpasswd, mot de passe ou client authentifié. Voir [README morning](../../labs/day-01/morning/README.md). Le socle golden initial doit rester propre. Dans le master de répétition, provisionner après confirmation snapshot. Pour les clones définitifs, provisionner après individualisation sous contrôle, pas avant clonage. Ne pas enregistrer un snapshot réutilisable avec secrets.
CLASS : S18 am.sh start puis pull et run ; S23 build-v1 ; S27 build-v11 ; S28/S34 retained ; S30–32 contrôle TLS/auth et destinations, login/tag/push/pull/logout. Enchaîner les commandes critiques par && et lire chaque résultat, pas de collage du TP entier. Avant cluster, vérifier retained, ferme tunnels et shell client, garder trois conteneurs métier actifs, deux sauvegardes arrêtées, registre si réussi. Le cluster utilise images golden ; les nodes n'ont pas accès au loopback hôte comme au leur. Aucune modification du manifeste Kubernetes ni du lock.
## Gates
C01-01/02 corrigés dans les sources, revalidation réelle ouverte. C01-03 protocole PREP créé mais pas exécuté (openssl, htpasswd/apt, sudo, TLS, droits bind-mount, état runtime, auth, Docker CA, isolation et push/pull à prouver). C01-04 pack C03 ouvert. C01-05 snapshot fournisseur en attente. Scripts Bash -n OK localement sur blobs exacts ; essais mock incomplets (timeout), aucune validation de comportement. Pas de mutation VM ni PASS. Les maquettes S23/S27/S32 indiquent la version applicative, non tag exact ; les scripts FR/guide/TP/correction ont été alignés, revue visuelle globale C04 reste ouverte.


[PREPARED C03] [Pack laboratoire et dépendances](C03_DEPENDENCIES.md) construit ; déploiement/verify réel après accord. Import des images futures après création cluster, aucune réécriture cache/lock.
