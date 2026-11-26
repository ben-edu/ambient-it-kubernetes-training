# Ambient IT — réponse de Pascal : VM DaaS de référence + clonage

**Date : 2026-11-26.** Base de preuve : courriel de Pascal communiqué par le formateur dans la conversation. **Aucune ressource DaaS consultée ou modifiée par l'assistant.** Cette note est sans identifiants ni secrets.

## Offre réellement reçue [SOURCE]
- Pascal prend en charge la fourniture des VM.
- Accès **DaaS depuis navigateur Chrome, Edge ou Firefox** communiqué au formateur, pour configurer **une VM de référence**, puis **la cloner pour chaque participant**.
- Ressources proposées **par participant** : **6 vCPU, 16 Go RAM, 96 Go stockage**.
- Un identifiant de connexion DaaS, un mot de passe DaaS et un mot de passe root local ont été transmis dans le message : **NE JAMAIS LES COPIER DANS LE GIT, dans des captures, des journaux ou un partage d'écran.**
- [OPEN] OS de la VM DaaS, accès shell/SSH, droits administrateur, type de DaaS, méthode de clonage, renouvellement des secrets, accès réseau, snapshots, logins dédiés des étudiants et existence d'une VM formateur indépendante non indiqués par le courriel.

## Évaluation technique [PROPOSAL]
- **Accepter les ressources 6 vCPU/16 Go/96 Go par apprenant**, avec revalidation sous pile observabilité complète J3. Pour 4 apprenants : **24 vCPU alloués, 64 Go RAM, 384 Go**. Si une cinquième VM équivalente est fournie au formateur : **30 vCPU, 80 Go RAM, 480 Go**. Aucun CPU physique dédié garanti par une allocation en vCPU.
- Comparaison : laboratoire ENV-01 2 vCPU/7.8 GiB a créé un cluster k3d 1 server + 2 agents et validé plusieurs TP CloudShop (voir `tests/K3D_ENV01.md`). Observations les plus avancées du 26/11 : PostgreSQL Primary/Standby en streaming async sur deux nœuds logiques, Argo CD 7 Pods Ready ; hôte environ 2.3 GiB utilisé/5.5 GiB disponible et 12 Go disque utilisé sous charge modérée. **Ce n'est PAS un benchmark pour tous les ateliers simultanés**.
- **Recommander 4 VM stagiaires + 1 VM formateur distincte**, préparée à partir de la même base (ou une copie dédiée avec ressources supplémentaires si nécessaire). Le courriel garantit le clonage pour chaque participant, **pas explicitement la cinquième VM** : à demander.
- Proxmox en accès admin n'est plus nécessaire : la solution DaaS + clonage délégué remplit l'essentiel des objectifs, à condition que les VM restent indépendantes, sûres, réinitialisables et joignables.

## Image de référence — modèle d'or pédagogique [PROPOSAL]
1. Vérifier l'OS (préférence Debian 12 amd64), le terminal local et/ou SSH, les droits root/sudo, réseau DNS/HTTPS et capacité de pull d'images Docker; accès navigateur DaaS à tester par le formateur.
2. Installer/valider **Docker Engine**, `kubectl`, `k3d`, `git`, `curl`, éventuellement Helm et les fichiers de la formation. Le dépôt privé Git du formateur ne doit pas être copié avec ses clés, jetons ni credentials.
3. Tester dans la VM de référence `docker version`, `docker run --rm hello-world` et la compatibilité du noyau/réseau avec k3d. Si un cluster de test est créé, **le détruire proprement avant gel du template** ; garder les clusters à créer pendant le TP du J1.
4. Ne cloner **ni kubeconfig actif, ni clusters persistants, ni tokens/SSH privés, ni secrets Git, ni données de TP individuelles**.
5. Demander à Pascal **l'individualisation des clones** : hostname, machine-id, réseau/IP, clés SSH machine, comptes et mots de passe, puis vérifier qu'un VM n'accède pas aux données d'une autre. La méthode exacte dépend de l'OS/hyperviseur ; ne pas imposer une commande de reset dans une image non inspectée.
6. Créer un **snapshot/template propre et validé**, cloner en quatre exemplaires élèves et conserver une VM/clone distinct pour le formateur. Test de chaque accès avant 07/12, et plan de reset en cas de TP cassé.
7. Mesurer stockage libre, RAM après provisionnement et accès réseau ; garder une option de démonstration lourde sur l'environnement formateur si cumul des stacks J3 dépasse les ressources.

## Réponse à Pascal [PROPOSAL, NON ENVOYÉE]
Confirmer accord de principe sur 6 vCPU/16 Go/96 Go, demander OS Debian/Linux et compatibilité Docker/k3d, confirmer **4 VM stagiaires + une VM formateur**, réseau/SSH/snapshots, et fixer clonage **après configuration du socle mais avant création des clusters**. Proposer de tester l'accès DaaS dans le navigateur.

## Première inspection directe de la VM DaaS (26/11/2026)
- [OBSERVED — sortie de terminal fournie] La session navigateur DaaS ouvre un bureau/terminal **Ubuntu 24.04.5 LTS (noble)**, non Debian 12. Revoir toutes les commandes d'installation pour Ubuntu ; ne pas lancer le script spécifique Debian 12.
- [OBSERVED] `ip -br a` : loopback `127.0.0.1/8`, interface `ens18` **UP** avec une **adresse IPv4 privée du réseau 10.0.0.0/24**. L'adresse exacte et le nom de machine ne sont pas enregistrés ici. L'accès public SSH externe ou l'outil hyperviseur **ne sont pas démontrés**.
- [OBSERVED] L'étiquette générique du matériel émulé inclut i440FX/PIIX ; elle est compatible avec un chipset virtuel QEMU classique mais ne prouve pas Proxmox comme hyperviseur.
- [SOURCE] Pascal annonce **6 vCPU, 16 Go RAM, 96 Go disque par apprenant**, mais ces chiffres ne sont **pas encore mesurés** par `nproc`, `free`, `lsblk`, `df` dans cette VM.
- [OPEN] Quatre clones + VM formateur distincte ? Qui effectue le clonage, les identités hôtes, réseaux, mots de passe, comptes, sauvegardes ? Le portail DaaS fournit-il des sessions distinctes et éventuellement SSH/SFTP ? Ubuntu est-elle dotée de sudo/root ? Docker, kubectl, k3d, Git, Helm installés ? Accès HTTPS aux registres publics ?
- [DECISION] Faire **d'abord une lecture seule depuis le terminal actuel**, éviter toute installation ou préparation d'image avant clarification des mécanismes de clonage et de l'accès stagiaire.

### Première micro-étape lecture seule demandée au formateur
```bash
echo '--- VIRTUALISATION ---'
systemd-detect-virt || true
echo '--- CPU ---'
nproc
echo '--- MEMOIRE ---'
free -h
echo '--- DISQUE RACINE ---'
df -h /
echo '--- DISQUES ---'
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
```
Ne pas joindre les fichiers contenant machine-id, clés SSH, secrets DaaS ni le contenu de `/etc/shadow`. Les sorties de ces commandes sont en principe non sensibles ; examiner avant de publier des métadonnées supplémentaires.

### Préparation de l'appel à Pascal
Français : « Merci pour l'accès DaaS, j'ai pu ouvrir Ubuntu 24.04.5. Je voudrais valider notre fonctionnement : je prépare une VM modèle, vous la clonez ensuite pour les quatre stagiaires, et nous conservons une VM distincte pour mes démonstrations, c'est bien cela ? Quel est le mode d'accès de chaque participant (bureau DaaS et/ou SSH) ? Est-ce que vous gérez l'individualisation des VM (réseau, nom, identifiants) et les snapshots/restaurations ? À quel moment dois-je vous indiquer que l'image est prête ? ». Compléter après inspection de CPU/RAM/stockage/outillage.

## Inspection CPU/RAM/disque/virtualisation — sortie utilisateur (26/11/2026)
- [OBSERVED] `systemd-detect-virt` = **kvm** (n'identifie pas Proxmox de manière fiable).
- [OBSERVED] `nproc` = **6** processeurs logiques visibles dans l'invité.
- [OBSERVED] `free -h` : `Mem: 15Gi total, 1.2Gi used, 12Gi free, 14Gi available`; `Swap: 4.0Gi total, 0 used`. Les 15 GiB affichés correspondent approximativement à 16 Go décimaux, sans démontrer la mémoire physique garantie.
- [OBSERVED] `lsblk`: disque virtuel `sda` **96G**, partition principale `sda2` **96G**, ext4 sur `/`; Snap loop mounts Ubuntu Desktop également présents.
- [OBSERVED] `df -h /` : `/dev/sda2` **95G** FS, **14G used**, **78G available**, **15% used**.
- [ASSESSMENT] Les allocations observées sont conformes à l'offre Pascal **6 vCPU / 16 Go / 96 Go**. La RAM libre et le disque sont suffisants pour préparer Docker/k3d ; charge lourde J3, performance disque et réserve sous simultanéité non testées. Ni clonage ni accès réseau/SSH/droits admin ne sont encore vérifiés.
- [NEXT READ-ONLY] Inventorier les CLI et services présents, droits de sudo sans exposer le mot de passe, puis vérifier DNS/HTTPS/registry. Garder la première commande de diagnostic courte ; ne pas lancer `sudo apt` ni installer maintenant.

```bash
echo "=== OUTILS ==="
for c in docker k3d kubectl git curl helm ssh; do
  if command -v "$c" >/dev/null; then echo "$c: present"; else echo "$c: absent"; fi
done
echo "=== SERVICES ==="
systemctl is-active docker ssh 2>/dev/null || true
echo "=== SUDO NON INTERACTIF ==="
if sudo -n true 2>/dev/null; then
  echo "sudo: possible sans demande de mot de passe"
else
  echo "sudo: mot de passe nécessaire ou accès refusé"
fi
```
Cette dernière distinction ne suffit pas à conclure sur l'autorisation d'administration root ; **ne pas copier les credentials dans le chat**.

## Inventaire logiciel et services — 26/11/2026 [OBSERVED]
Le formateur a exécuté le contrôle lecture seule des exécutables et des unités systemd sur l'Ubuntu DaaS :
- `docker`, `k3d`, `kubectl`, `git`, `curl`, `helm` : **absents du PATH** (et pas de `docker` actif). Ne pas déclarer "certainement aucun paquet" sans inventaire système supplémentaire.
- `ssh` : **présent**, service `ssh` **active**. Ceci montre que SSH fonctionne dans l'invité, **pas** que le poste du formateur peut s'y connecter depuis l'extérieur : interface connue en 10.0.0.0/24 privée, accès externe à confirmer.
- `sudo -n true` : le script a imprimé **« mot de passe nécessaire ou accès refusé »**. Ce résultat **ne prouve pas que l'utilisateur n'a pas le droit sudo** ; `-n` interdit tout prompt. Pascal a communiqué séparément un mot de passe root local, mais **aucune authentification root réussie n'a été observée**.
- [NEXT READ-ONLY] Tester l'ouverture d'un shell root avec `su -` et **le mot de passe root local communiqué par Pascal**, **sans jamais transmettre le mot de passe dans ChatGPT**. Dans ce shell, lancer `id -un` et vérifier qu'il affiche `root`, puis `exit`. Si `su` échoue, ne pas deviner des mots de passe ; vérifier `sudo -l` avec le mot de passe du compte local si connu, sinon appeler Pascal.
- [DECISION] Aucune installation ni modification de VM avant confirmation du droit administratif. Cette VM est future **source de clones** : préparer un modèle sans clusters actifs, clés personnelles, credentials partagés ou données propres à un étudiant.

## Accès administrateur — `su -` refusé (déclaration du formateur, 26/11/2026)
- [USER STATED] Le mot de passe « root local » communiqué dans le message de Pascal ne permet pas de terminer `su -` dans la VM Ubuntu DaaS.
- [OPEN] La **sortie exacte de l'erreur** n'a pas encore été communiquée ; ne pas attribuer la panne à un mot de passe erroné de manière définitive.
- [HYPOTHESES] Compte root verrouillé par configuration Ubuntu/PAM, identifiant de mot de passe pour un autre utilisateur, secret devenu obsolète ou mapping clavier navigateur DaaS différent (AZERTY/QWERTY), restriction de la plateforme.
- [OBSERVED PREVIOUS] `sudo -n true` indiquait seulement que sudo non interactif n'a pas fonctionné ; ce n'était pas une preuve d'absence du droit sudo.
- [NEXT READ-ONLY] Depuis la session `ambient-user`, exécuter **`id -nG`** pour voir les groupes de l'utilisateur courant, sans mot de passe. Si `sudo` est présent, `sudo -l` peut demander le **mot de passe du compte ambient-user** (pas celui de root) ; ne pas essayer des mots de passe multiples. Récupérer le texte exact d'échec `su -` sans partager de secret.
- [CONTINGENCE] Si le compte n'est pas autorisé sudo ou si `sudo` échoue, demander à Pascal de confirmer l'utilisateur administrateur, le mode d'élévation prévu, l'activation éventuelle du mot de passe root et la configuration du clavier DaaS. **Ne pas contourner l'authentification ni réinitialiser le mot de passe root en autonomie.**

## Accès sudo confirmé — 26/11/2026
- [OBSERVED] `id -nG` de l'utilisateur DaaS : `ambient-user adm cdrom sudo dip plugdev users lpadmin` (membre du groupe `sudo`).
- [OBSERVED] `sudo su` a demandé le mot de passe **du compte courant ambient-user** puis a rendu un prompt `root@...#`. **Privilèges root fonctionnels confirmés**.
- [CORRECTION] Le précédent `su -` échoué n'indique aucune défaillance du compte courant ; `su -` et `sudo` n'utilisent pas le même chemin d'authentification. Le contrôle `sudo -n true` précédent empêchait explicitement le prompt du mot de passe : son échec n'était pas significatif pour les droits interactifs.
- [DECISION] Pour les commandes administratives, privilégier `sudo <commande>`; si un shell root est nécessaire, préférer `sudo -i` et le quitter par `exit`. Ne plus tenter de root password/reset ou demander une nouvelle autorisation à Pascal à ce titre.
- [NEXT] Revenir au shell standard si nécessaire avec `exit`; commencer la vérification **lecture seule** de DNS/HTTPS sur le système Ubuntu 24.04, puis les dépôts et installation outillage après résultat. Ne pas employer le script spécifique Debian 12.

## DNS Docker confirmé sur DaaS — 26/11/2026
- [OBSERVED] L'utilisateur a exécuté `getent ahostsv4 download.docker.com` depuis `ambient-user`.
- La résolution a retourné **quatre adresses IPv4** pour le nom `d2h67oheeuigaw.cloudfront.net` : `99.86.109.124`, `99.86.109.114`, `99.86.109.103`, `99.86.109.100` (STREAM/DGRAM/RAW). Résolution DNS IPv4 **PASS**.
- [LIMITATION] Une réponse DNS ne démontre **ni connectivité TCP vers le port 443, ni négociation TLS, ni téléchargement effectif**.
- [NEXT READ ONLY] Vérification HTTPS sans curl (absent) à l'aide de `wget` **s'il est présent** :
  ```bash
  if command -v wget >/dev/null 2>&1; then
    wget --spider -S -T 10 -t 1 https://download.docker.com/linux/ubuntu/dists/noble/InRelease
  else
    echo "wget absent — choisir une méthode HTTPS alternative avant installation"
  fi
  ```
  Ne pas installer de paquet ou modifier la configuration réseau à cette étape.
