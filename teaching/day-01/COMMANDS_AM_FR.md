# Fiche participant — commandes du matin (C04a, DRAFT)
Suivre les TP dans leur ordre. Les commandes de mutation ne sont pas un script à copier en bloc. Utiliser uniquement la VM DaaS dédiée, après PREP et autorisation. Arrêter en cas de garde non conforme. Les noms exacts, ports et tags sont ceux des TP.
| Commande / option | Rôle |
|---|---|
| `docker ps` / `docker ps -a` | Conteneurs actifs / tous les conteneurs. |
| `docker image ls` | Images locales ; plusieurs tags peuvent désigner une même image. |
| `docker inspect cloudshop-monolith` | Métadonnées JSON ; `-f` ou `--format` sélectionne des champs précis, ne change pas l'objet. Ne pas partager les valeurs sensibles. |
| `docker logs --tail 10 cloudshop-monolith` | Dernières dix lignes du journal du conteneur. |
| `docker exec cloudshop-monolith id` / `docker exec cloudshop-monolith cat /app/VERSION` | Exécute une commande dans le conteneur existant ; `-it` alloue un terminal interactif pour `sh`, `exit` quitte ce shell. |
| `docker pull` | Récupère une image ; ne lance pas de conteneur. |
| `docker build --platform linux/amd64 -f Dockerfile -t image:tag .` | Plateforme, fichier de construction, nom/tag, contexte courant ; `--build-arg` fournit une valeur de construction. Exemple générique, reprendre les noms exacts du TP. |
| `docker run` | Crée et démarre ; `--name` nom, `-d` arrière-plan, `--pull=never` image locale obligatoire, `--label` métadonnée, `-p 127.0.0.1:18080:8080` port hôte local vers port conteneur, `-e` variable à l'exécution. |
| `docker stop` / `docker start` / `docker rename` | Arrêt, redémarrage du même conteneur, changement de nom ; vérifier cible et nom de sauvegarde avant mutation. |
| `docker network inspect` | Métadonnées réseau ; `--driver bridge` réseau bridge, `--network` rattachement, `--network-alias` alias DNS interne. |
| `curl --noproxy '*' --max-time 10 -sS -w '\n%{http_code}\n' URL` | Pas de proxy pour l'adresse locale, délai max, silencieux sauf erreur, affichage statut HTTP ; `-H` ajoute un en-tête, `-d` envoie un corps. Utiliser URL du TP. Ne pas confondre HTTP 503 et erreur transport ; ne pas utiliser `-f` pour observer un statut d'échec attendu. |
| `ssh -N -L ...` | Tunnel optionnel seulement si SSH validé ; `-N` pas de commande distante, `-L` redirection locale, `-p` port SSH. Fermer le tunnel après TP. |
| `curl --cacert ... --user ...` | CA locale de confiance et saisie interactive ; jamais `-k`, jamais mot de passe dans la commande ou capture. |
| `docker tag`, `docker push`, `docker pull` | Alias local, publication, récupération ; vérifier destination libre, comparer digests et IDs ; pull peut utiliser le cache. |
| `umask 077`, `DOCKER_CONFIG`, `trap` | Permissions restrictives par défaut, dossier client dédié, nettoyage à la sortie ; la PREP vérifie le credential helper effectif. |
| `docker login` / `docker logout` | Authentification interactive / retrait des identifiants ; contrôler logout avant de retirer le trap. |
Les tags class-* des builds apprenants ne remplacent jamais les quatre tags golden. Un fallback annoncé NON BUILD ne prouve pas une construction. Le navigateur Ubuntu DaaS utilise son propre loopback ; ne pas substituer l'adresse de l'hôte physique. Aucun secret dans les notes ou captures.
