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
