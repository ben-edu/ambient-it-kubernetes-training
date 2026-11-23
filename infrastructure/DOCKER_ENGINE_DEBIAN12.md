# ENV-01 — préparation Docker Engine (Debian 12) avant cours

**État : PREPARED — commande d'installation Docker non encore exécutée.** Date : 2026-11-23.

## Provenance
- [SOURCE] Documentation officielle Docker : https://docs.docker.com/engine/install/debian/ (consultée le 23/11/2026).
- [OBSERVED] Debian 12 amd64 ; ancien K3s désinstallé avec contrôles : exécutable absent, script absent, service inactive. Preuve : [PREFLIGHT ENV-01](../tests/PREFLIGHT_ENV01_2026-11-23.md).
- [USER STATED] VM d'essai sacrifiable, backup disponible.
- [DECISION] Utiliser **le dépôt APT officiel Docker** plutôt que le script d'installation rapide, pour rendre la préparation reproductible. **Préparation avant la formation**, pas un TP décompté dans les 21 h.

## Micro-étape suivante — préparer Debian
D'abord repérer les conflits potentiels (read-only, sans suppression) :
```bash
dpkg-query -W -f='${binary:Package} ${Status}\n' docker.io docker-compose docker-doc docker-buildx podman-docker containerd runc 2>/dev/null || true
```
Puis mise à jour des métadonnées APT et installation des utilitaires requis :
```bash
sudo apt update
sudo apt install -y ca-certificates curl
```
**Effets :** APT écrit son cache local et peut installer/mettre à jour ca-certificates/curl. Ne modifie pas Kubernetes ni ne crée de cluster. Retour arrière possible depuis le backup VM (non rejoué) ; l'installation de ces paquets ne nécessite normalement pas de restauration.

Ne pas supprimer de paquet conflictuel tant que la sortie `dpkg-query` n'a pas été analysée. Cette micro-étape n'installe pas Docker Engine.

## Extrait de résultat APT fourni par l'utilisateur (23/11/2026)
- [OBSERVED] Fin du `sudo apt install -y ca-certificates curl` ou du traitement associé : `Processing triggers for ca-certificates`, `Updating certificates in /etc/ssl/certs`, `done`, prompt shell revenu.
- [OBSERVED] Avertissement : `rehash: warning: skipping ca-certificates.crt, it does not contain exactly one certificate or CRL`. Ce fichier est un **bundle** de certificats ; le message de `rehash` ne signifie pas à lui seul que l'installation a échoué. Référence Debian : https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=920348.
- [OPEN] La sortie complète `apt update`, l'état d'installation exact de `curl` et `ca-certificates`, et la liste des anciens packages éventuellement conflictuels n'ont pas été fournis. **Ne pas déclarer un Docker Engine installé.**
- [NEXT] Contrôle concis des paquets APT conflictuels et de la présence de `curl`, puis ajouter le dépôt officiel Docker et installer Engine.

## Étapes ultérieures — planifiées, ne pas exécuter maintenant
1. Vérifier et résoudre les conflits de paquet (selon sortie réelle).
2. Ajouter la clé de signature et source APT officielle `download.docker.com/linux/debian` pour **bookworm/amd64**, en suivant exactement la documentation Docker.
3. Installer `docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin`.
4. Vérifier service et version, puis faire `sudo docker run hello-world` (preuve effective, réseau et temps).
5. Installer k3d depuis une source/version vérifiée, utiliser un kubeconfig distinct, créer 1 server + 2 agents, mesurer RAM/CPU/disque et minutes.

## Lien pédagogique
- Runbook du cours : [COURSE_RUNBOOK](../teaching/COURSE_RUNBOOK.md).
- Horaire canonique : [TIMETABLE](../teaching/TIMETABLE.json).
- La **première manipulation étudiant** doit être une commande Docker sur VM pré-équipée, **pas** l'installation du moteur.

## État observé le 23/11/2026 — contrôle des paquets
- [OBSERVED] Le formateur a exécuté `dpkg -l | grep -E '^ii.*(docker|containerd|runc|curl|ca-certificates)' || true`.
- Résultats : `ca-certificates 20250419~deb12u2`, `curl 7.88.1-10+deb12u15`, ainsi que les dépendances `libcurl3-gnutls`, `libcurl4` et `python3-pycurl`.
- Aucun `docker.io`, `docker-compose`, `docker-doc`, `docker-buildx`, `podman-docker`, `containerd` ou `runc` ne figure dans cet extrait (la liste des paquets conflictuels est à nouveau contrôlée explicitement par le script).
- **Prérequis ca-certificates et curl présents ; Docker Engine/k3d encore non installés.**

## Chemin normalisé de préparation [PREP] (novembre 2026)
**Script d'administration reproductible** : [`scripts/prepare_debian12_docker_k3d.sh`](scripts/prepare_debian12_docker_k3d.sh). Exécuter comme utilisateur normal de cette VM isolée ; le script utilise `sudo` aux seules étapes d'installation :

```bash
bash infrastructure/scripts/prepare_debian12_docker_k3d.sh docker
bash infrastructure/scripts/prepare_debian12_docker_k3d.sh cli
```

**Phase docker** : dépôt `download.docker.com/linux/debian` officiel via fichier `docker.sources` signé, installation `docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin`, lancement du démon et test effectif de l'image `hello-world` avec `sudo`.

**Phase cli** : installation officielle de **k3d v5.9.0** (version fixe) et `kubectl` depuis le canal **1.36.x** avec contrôle SHA-256 ; remplacement d'un éventuel ancien lien symbolique `kubectl -> k3s`. Ajoute le compte interactif au groupe `docker` si nécessaire ; cela accorde des privilèges équivalents à root **sur cette VM de lab** et ne prend effet qu'après reconnexion ou `newgrp docker`.

**Contrôle final (dans la session avec groupe docker actif) :**
```bash
docker ps --format 'table {{.Names}}\t{{.Status}}'
k3d version
kubectl version --client
```

**Important : le script ne crée aucun cluster.** C'est voulu : la création du cluster `k3d` est le TP officiel **J1-09** à faire pendant la séance, après l'introduction aux microservices et les manipulations Docker de J1. Les procédures de préparation sont hors des 21 heures.

**Statut : script créé dans GitHub mais exécution réelle non attestée.** Ne pas réclamer de PASS avant sortie utilisateur. En cas d'erreur APT/registry/network, stopper et diagnostiquer plutôt que basculer automatiquement vers un dépôt non officiel.

## PREP : résultats réels de l'installation manuelle (23/11/2026)
- [OBSERVED] `docker ps` exécuté avec succès sous le compte courant, liste vide (aucun conteneur actif).
- [OBSERVED] `docker version` : Docker Engine Community **29.10.0** côté Client **et** Server, containerd **2.4.2**, runc **1.5.3**.
- [OBSERVED] `k3d version` : **v5.9.0**, image K3s par défaut **v1.35.5-k3s1**. Cette mention ne correspond pas à un K3s natif réinstallé ni à un cluster existant.
- [OBSERVED] `kubectl version --client` : **v1.36.6**, Kustomize **v5.8.1** ; vérification SHA-256 a répondu **`/tmp/kubectl: OK`**.
- [OBSERVED] RAM **7.8 GiB totale**, **7.3 GiB available**, 441 MiB used au point de mesure.
- [DECISION] **Tools PREP prêt** pour simulation pédagogique et les TP de conteneurs. Le téléchargement/exécution de `hello-world`, les clusters, leurs versions serveur et leurs charges **n'ont PAS été testés** dans les sorties fournies. Le script présent dans Git a été préparé pour reproductibilité mais l'utilisateur a exécuté les commandes manuellement.
- Rapport de preuves : [PREP_DOCKER_K3D_TOOLING_ENV01_2026-11-23.md](../tests/PREP_DOCKER_K3D_TOOLING_ENV01_2026-11-23.md).
- **Next = CLASS** (09:00–09:15 : accueil/objectifs). Première exécution d'image placée dans le bloc TP Docker prévu par `teaching/TIMETABLE.json`.
