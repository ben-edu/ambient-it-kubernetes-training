# ENV-01 — PREP Docker/k3d/kubectl — observations du 23/11/2026

**État : [OBSERVED] prérequis logiciels disponibles, installation de cluster NON TESTÉE.**
Les sorties ci-dessous proviennent de commandes exécutées par le formateur sur sa VM d'essai, pas par l'assistant.

## Provenance des étapes de préparation
- Debian 12 / amd64 / 2 vCPU / 7.8 GiB RAM ; K3s natif précédemment supprimé et contrôlé ; backup de VM déclaré disponible.
- Commandes directes transmises et exécutées manuellement pour installer Docker depuis le dépôt officiel, puis k3d et kubectl. **Le script de préparation versionné dans Git n'a PAS été exécuté tel quel**.
- `k3d v5.9.0` installé sous `/usr/local/bin/k3d`; la commande `k3d version` répond aussi `k3s version v1.35.5-k3s1 (default)`, qui désigne **l'image/logiciel K3s par défaut employé dans un futur cluster k3d, pas un K3s natif encore installé**.
- `kubectl` installé depuis le canal stable 1.36, téléchargement validé par sortie `/tmp/kubectl: OK` du `sha256sum --check`.
- `kubectl version --client` : **v1.36.6**, Kustomize v5.8.1.
- `docker version` a répondu avec Client et **Server Docker Engine Community 29.10.0**, API 1.57, `containerd v2.4.2`, `runc 1.5.3`. Cela prouve l'accès du client au daemon depuis le compte courant, pas le fonctionnement d'un conteneur réel.
- `docker ps` : en-têtes affichés et **aucun conteneur en cours au relevé** ; pas d'erreur d'accès au socket Docker.
- `free -h` : **7.8 GiB total / 441 MiB used / 7.3 GiB available / 974 MiB swap unused**. Mesure ponctuelle sans charge des TP.

## Interprétation et limites
- **PREP des outils** : succès constaté pour accessibilité des commandes Docker/k3d/kubectl et daemon Docker.
- **Non prouvé** : `docker run hello-world` ou pull d'image ; démarrage de conteneur ; création/santé d'un cluster ; communication kubectl ↔ API ; nombre de nodes, usage mémoire sous charge.
- **Compatibilité attendue** : kubectl 1.36 et K3s par défaut 1.35 sont séparés d'une version mineure ; selon https://kubernetes.io/releases/version-skew-policy/, le client kubectl peut être à ±1 version mineure de kube-apiserver. Le futur cluster n'est pas encore créé, donc pas de test de connectivité.
- Aucune donnée de durée d'installation fournie. Ne pas inventer un chronométrage, ne pas compter cette préparation avant classe dans les 21 heures.
- Aucun `EXECUTED_PASS` pour les exercices J1-01 à J3-12.

## Transition vers le déroulé de classe
- [DECISION] La VM est **prête en outillage pour commencer la simulation pédagogique** avec Docker ; la première commande de conteneur sera explicitement une activité `CLASS/TP` après son introduction, non une tâche d'administration.
- Commencer avec le **script oral d'accueil J1-AM-01 à 09:00–09:15**, puis exercice d'architecture **J1-AM-02**, avant les TP Docker. Voir `../teaching/COURSE_RUNBOOK.md`.
- La création du cluster multi-node `k3d` reste le TP officiel J1-09 dans la séquence de l'après-midi ; `k3d version` ne vaut pas `kubectl get nodes`.

## Évidence des sorties, résumée sans identifiants
```text
k3d version v5.9.0
k3s version v1.35.5-k3s1 (default)
/tmp/kubectl: OK
Client Version: v1.36.6
Docker Client/Server: 29.10.0
Docker ps: table empty, exit to shell normal
Mem: 7.8Gi total / 441Mi used / 7.3Gi available
```
