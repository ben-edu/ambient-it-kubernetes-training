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

## Prochaine micro-action
Désinstallation de **K3s uniquement sur ENV-01** après accord déjà exprimé par l'utilisateur de réaffecter ce lab et déclaration de backup. Commande prévue :
```bash
test -x /usr/local/bin/k3s-uninstall.sh && sudo /usr/local/bin/k3s-uninstall.sh
```
L'opération arrête K3s et supprime datastore, Pods et données PV locales. Retour arrière : backup complet déclaré, procédure de restauration encore non mesurée. **NOT EXECUTED**. Après retour utilisateur, constater, diagnostiquer, consigner puis seulement installer Docker.
