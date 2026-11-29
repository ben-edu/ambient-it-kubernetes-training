# C05a — préparation de reprise et mesure (29/11/2026)

[PREPARED, NOT EXECUTED ON DAAS] Fiche privée formateur. Ne distribuer ni le dépôt ni cette fiche aux stagiaires. Le calendrier canonique reste [TIMETABLE](../TIMETABLE.json), les références de reprise par bloc sont dans [la feuille 33 blocs](C05A_REPLAY_MEASURES.csv) et [BLOCK_INDEX](BLOCK_INDEX.json). C05a ne change aucun état de VM.

## 0. Contrôles C05a reproductibles sur poste Linux de confiance (pas DaaS, pas production)

Le ZIP C03 est disponible à delivery/lab-pack/CloudShop-Lab-C03.zip, blob f831239dc21f7e73812615bed6a2c6c4cbfde0bd, SHA256 b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa. Contrôle en mémoire puis extraction Python sur disque réalisés le 29/11/2026, 121/119/18, 88 contrôles et staging 27->130 conformes ; voir [journal §7](../../tests/C05A_OFFLINE_2026-11-29.md). Depuis la racine d'un checkout de confiance existant :

```bash
python3 tests/c05a_offline_verify.py delivery/lab-pack/CloudShop-Lab-C03.zip delivery/lab-pack/install_c03.py --checkout .
python3 delivery/lab-pack/test_install_c03.py
python3 tests/test_c02_mocks.py labs/day-01/morning
```

Prérequis Python 3, PyYAML, Bash ; aucun accès Docker/Kubernetes ni sudo. Le premier script vérifie les pins, extrait seulement dans un dossier temporaire, contrôle les 121 entrées et les 119 hashes, bash -n / compile / safe_load_all (syntaxe, pas validation API ni doublons YAML), staging synthétique 27->130 avec payload réel, cache/IDs fictifs. Sans checkout, placer ZIP, installateur et vérificateur dans un dossier de confiance puis lancer python3 c05a_offline_verify.py CloudShop-Lab-C03.zip install_c03.py. Ne pas installer de paquet sur DaaS pour ce contrôle. Arrêt si STATIC_ERROR/STOP ; conserver sortie expurgée et réconcilier la source avant toute modification du ZIP. Attendus C03_REAL_ZIP_EXTRACTED=121, STATIC_OK bash=34 python=27 yaml=27, STAGE_FIXTURE_OK 27->130, C05A_OFFLINE_CHECKS_OK. Ces marqueurs sont les résultats observés le 29/11/2026 avec le ZIP fourni ; pour une nouvelle exécution ils restent les critères attendus, non une garantie. C05a technique terminé ; gate fournisseur toujours ouverte.

## 1. Gate fournisseur et droits (STOP si inconnu)

- Confirmer l'identité de la VM de référence ENV03 et l'existence d'un snapshot fournisseur pris avant C03/registry/cluster. Obtenir la méthode de retour, la preuve de restauration et la correspondance avec DAAS_GOLDEN_RESET_PASS. Une demande de snapshot ou le checkpoint guest ne vaut pas preuve.
- Confirmer isolation de chaque VM, accès sortant nécessaires, réseau inter-VM/NodePort (pas d'exposition publique), droits non root / groupe Docker et VM formateur dédiée. Trois inscrits confirmés au 27/11, capacité maximale cible quatre ; pas de clone demandé avant replay et restauration.
- Réponse écrite ou preuve fournisseur expurgée ; autorisation explicite du formateur avant mutation. Pas d'accès DaaS, mail, clone ou reset automatique. N'utiliser jamais une VM de production.

## 2. C05b — commandes préparées, non exécutées

Une fois tous les gates fermés, sur ENV03 dédiée et après autorisation, transférer uniquement le ZIP, install_c03.py et SHA256SUMS dans un répertoire hors cloudshop-lab selon [INSTALLATION_FR](../../delivery/lab-pack/INSTALLATION_FR.md). Pas de clone privé ni clé/token sur DaaS. Séparer lecture et écriture :

```bash
sha256sum -c SHA256SUMS
python3 install_c03.py verify CloudShop-Lab-C03.zip b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa
python3 install_c03.py plan CloudShop-Lab-C03.zip b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa
```

Attendus PACK_VERIFIED 119, INITIAL_PACK_MATCH=27, CACHE_IMAGES_MATCH=19. STOP si écart, ne pas refaire le cache ni réécrire lock. Après plan conforme et autorisation distincte, commande install exacte du mode opératoire, phrase INSTALLER C03 ; attendu 130 fichiers, original préservé à côté. Une erreur après renommage peut laisser la nouvelle racine et l'original : ne pas relancer, conserver les deux et diagnostiquer ; le backup guest ne remplace pas snapshot. Ne pas lancer le checkpoint initial sur un lot étendu.

PREP registry (après installation et gates) : bash "$HOME/cloudshop-lab/labs/day-01/morning/registry.sh" preflight. Lecture seule, vérifier les dépendances ; si htpasswd manque, accord ciblé avant installation apache2-utils. create séparé sur accord (CREER REGISTRE), CA et auth fictives uniques par VM, puis verify et test PREP distinct documenté dans labs/day-01/morning/README.md ; pas de registre/CA/credentials dans golden clonable. En cas d'échec partiel ne pas relancer create.

## 3. C06 — mesure et reprise nominale

Créer une copie de C05A_REPLAY_MEASURES.csv par répétition (une ligne par bloc et tentative ; ne pas écraser un échec). Ajouter les lignes PREP hors classe / reset / incident / émargement / évaluation / pause dans un journal séparé si non rattachées à un bloc. Ne pas remplacer TIMETABLE par le tableau de mesure. Chaque bloc : lire les références PREP, TP, correction, oral FR ; contrôler l'état attendu avant puis après, chronométrer, comparer et consigner preuve, incident et plan B. Les 3 premiers repères n'ont pas de TP technique. Ne pas confondre démo, attente passive, administration, pause et TP participant. Chronométrer séparément l'explication en français. Aucune valeur inconnue n'est zéro ; laisser vide.

Sur l'environnement autorisé seulement, observations locales non mutantes pour la mesure (pas de données d'identification, pas de sortie intégrale de docker inspect, de Secret, de kubeconfig ou de logs bruts) :

```bash
date --iso-8601=seconds
free -k
df -B1 --output=avail "$HOME/cloudshop-lab" /
awk '/^MemAvailable:|^SwapTotal:|^SwapFree:/ {print}' /proc/meminfo
awk '/^cpu / {print; exit}' /proc/stat
```

Après garde du daemon local et sur la VM autorisée seulement : docker info --format '{{.DockerRootDir}}' puis df -B1 --output=avail "$DOCKER_ROOT" où DOCKER_ROOT est la valeur exacte vérifiée et accessible (STOP si inaccessible pour PREP import ; pas de sudo/chmod improvisé). Mesurer sur un terminal distinct toutes les 5 s ou intervalle réellement noté. Deux lectures /proc/stat consécutives : total = somme des 8 premiers compteurs (ne pas recompter guest), idle = idle+iowait ; CPU % = 100*(delta total - delta idle)/delta total si delta total >0 ; maximum **échantillonné** et non pic absolu. SwapUsed = SwapTotal - SwapFree ; MemAvailable minimum échantillonné. Disk free début/fin/min et stockage Docker séparé si accessible. Mesures hôte VM, pas consommation par Pod. Arrêter la mesure en fin de bloc ; ne pas compter l'instrumentation comme TP. Aucun export automatique. 

- J1-AM : chemin canonique ~/cloudshop-lab/labs/cloudshop ; am.sh lock/start avant actions prévues, class-* distinct de golden. En cas de collision/échec partiel, STOP et diagnostic ciblé ; fallback uniquement mode canonique et accord NON BUILD. Aucun kubectl avant cluster.
- J1-PM : avant création, preflight.sh du bloc cluster. Ne pas recréer le cluster en reprise si déjà présent ; vérifier état réel et utiliser les gardes de PREP, kubeconfig dédié ~/.cloudshop-kubeconfig, contexte k3d-cloudshop-k8s et endpoint loopback 16443. Après J1-PM-06, PREP hors classe autorisée : python3 "$HOME/cloudshop-lab/labs/day-01/cluster/import_future.py" plan ; si conforme et accord explicite, import avec IMPORTER CACHE FUTUR, puis verify. 13 refs x 3 stores, tags/architecture pas digest ; mesurer temps et espace. Aucune relance si import partiel.
- J2 : état hérité strict, contrôles lecture seule d'abord ; consulter PREP/TP/correction de la ligne du bloc. Ne pas lancer cleanup nominal si création partielle/chemin réseau réduit ; vérifier UID et objets effectivement créés. Ne pas recréer SESSION release/GitOps, ne pas répéter push. Fin J2 préserver état et fichiers privés.
- J3 : idem pour VSESSION, SSESSION, DSESSION, LSESSION, MSESSION, TSESSION, GSESSION avec SESSION J2 ; jamais substituer un mktemp neuf ni supprimer les volumes pour faire passer un garde. Vérifier les gates propres à chaque bloc et preuves du bloc précédent. Le final n'est pas un PASS de tous les tests. Garder les cinq PVC/PV (7 Gi demandés) si parcours nominal. Pas de script reset générique, pas de suppression de ressources cluster-scoped ou de données. Après divergence, documenter état, sélectionner correction ciblée selon PREP/correction avec accord, puis rejouer depuis état prouvé ou demander restauration fournisseur.

## 4. Critères de classement

Technique : NOT_TESTED / EXECUTED_FAIL / EXECUTED_PARTIAL / EXECUTED_PASS uniquement si protocole exact, critères et sorties réelles. Un résultat mock ou un hash ne valide pas un TP. Oral FR : NOT_TESTED / REHEARSAL_NEEDS_WORK / REHEARSAL_OK avec vérification et approbation formateur séparées. Visuel : NOT_TESTED / REVIEW_REQUIRED / REVIEWED_NOT_APPROVED / APPROVED avec inspection de chaque slide. Préserver 44 IDs, 33 blocs, 248 slides ; 499T/761P planifiés, pas ratio réel. Mesures PREP/cache, admin, pauses, QCM et temps de réinitialisation restent distinctes. Les décisions HPA/LB/Grafana, patch/version, QCM/20 minutes et exports restent ouvertes. C06 réel ne peut commencer avant C05b et gates.
