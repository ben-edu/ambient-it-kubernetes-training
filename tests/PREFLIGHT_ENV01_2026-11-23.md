# ENV-01 — Préflight en lecture seule — 2026-11-23

**Statut : OBSERVED / INVENTORY ONLY ; PAS UN TP RÉUSSI.**

## Provenance
- [OBSERVED] Sorties transmises par le formateur depuis la console de **son lab isolé** le 23/11/2026 à 13:34:00 +01:00.
- [USER STATED] VM jetable, aucune donnée importante, **backup réalisé**, restauration non exécutée ni chronométrée.
- Machine ID, Boot ID, identifiants personnels, hostname et adresses internes non consignés.

## Commandes exécutées par le formateur
```bash
date -Is
hostnamectl
nproc
free -h
df -h /
for cmd in docker k3d k3s kubectl; do
  printf '%s: ' "$cmd"
  command -v "$cmd" || echo "not installed"
done
systemctl is-active docker k3s || true
sudo k3s kubectl get nodes
```

## Résultats observés (expurgés)
| Vérification | Résultat |
|---|---|
| Datation | 2026-11-23T13:34:00+01:00 |
| Type | VM KVM / QEMU, x86-64 |
| OS | Debian GNU/Linux 12, noyau 6.1.0-52-amd64 |
| CPU | 2 vCPU |
| RAM | 7.8 GiB total ; 2.5 GiB used ; 5.3 GiB available ; 974 MiB swap inutilisé |
| Disque racine | 97G total, 5.7G utilisés, 87G disponibles, 7% |
| Docker | Binaire absent, service inactive |
| k3d | Binaire absent |
| K3s | /usr/local/bin/k3s, service active |
| kubectl | /usr/local/bin/kubectl |
| Cluster actuel | 1 nœud Ready, rôle control-plane, AGE 101d, v1.36.3+k3s1 |

## Interprétation
- La VM **n'est pas encore prête pour le TP k3d** (Docker et k3d absents).
- K3s présent fait partie d'un **lab remplaçable** selon l'utilisateur ; cette observation n'autorise aucune affirmation sur la réussite des TP officiels.
- Les ressources sont une **mesure au repos ponctuelle**, et pas une mesure de charge ni une taille recommandée pour 4 stagiaires.
- Aucune commande n'a été exécutée par l'assistant sur cette VM.

## Désinstallation K3s — résultat partiel de l'utilisateur (23/11/2026, après préflight)
- [OBSERVED] L'utilisateur a lancé le script K3s de désinstallation sur sa VM de lab, avec backup disponible selon sa déclaration.
- La **fin** de la sortie communiquée contient `rm -f /usr/local/bin/k3s`, puis `remove_uninstall` et `rm -f /usr/local/bin/k3s-uninstall.sh`; le prompt shell réapparaît.
- [OPEN] Sortie complète non transmise ; code retour exact non relevé, état systemd et absence effective du binaire K3s à **vérifier**. On ne déduit pas un succès total du seul extrait de fin.
- [OBSERVED] Ce n'est **pas** un TP pédagogique validé ; préparation du poste de travail seulement.
- [USER STATED] Backup existant, restitution non testée.
- **Micro-étape suivante : contrôle lecture seule** des fichiers et de l'unité, avant installation de Docker :
```bash
command -v k3s || echo "K3s executable absent"
if [ -e /usr/local/bin/k3s-uninstall.sh ]; then echo "Uninstall script still present"; else echo "Uninstall script absent"; fi
systemctl is-active k3s || true
```
Attendu si la désinstallation est terminée : exécutable absent, script absent, service `inactive`/`unknown`. Si le service est `active`, diagnostiquer avant Docker.


## Contrôle post-désinstallation — confirmation (2026-11-23)
- [OBSERVED] L'utilisateur a exécuté `command -v k3s || echo "K3s executable absent"` : **`K3s executable absent`**.
- [OBSERVED] `/usr/local/bin/k3s-uninstall.sh` vérifié absent : **`Uninstall script absent`**.
- [OBSERVED] `systemctl is-active k3s || true` : **`inactive`**.
- [RESULT] Désinstallation **confirmée pour ces trois contrôles observables**. Ceci ne prouve ni l'effacement exhaustif d'autres artefacts ni le succès d'un lab pédagogique.
- [NEXT] Installation officielle Docker Engine Debian 12 : contrôler les éventuels paquets conflictuels puis préparer APT, certificats et curl. Ne pas annoncer Docker installé avant un test effectif.

