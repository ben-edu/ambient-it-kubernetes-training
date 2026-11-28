# Les douze facteurs et l'extraction de CloudShop
[DRAFT] Lecture : https://12factor.net/. Les regroupements du cours sont pédagogiques.
I Codebase — Git et versions ; II Dependencies — dépendances déclarées et isolées ; III Config — réglages séparés ; IV Backing services — ressources connectables ; V Build/release/run — distinguer construction, version et exécution ; VI Processes — pas d'état durable local ; VII Port binding — service à l'écoute ; VIII Concurrency — ajouter des processus si adapté ; IX Disposability — démarrer et arrêter proprement ; X Dev/prod parity — réduire les écarts ; XI Logs — événements en flux ; XII Admin processes — tâches ponctuelles.
Questions : changer une bannière sans reconstruire ? où conserver des données durables ? un port d'écoute est-il nécessairement public ? comment extraire Commandes sans changer le résultat utilisateur ? que se passe-t-il si Commandes s'arrête ? 
Schémas S09 à S15 dans le support du jour 1. Pas de commande dans cette séquence. Les TP Docker suivent.
Le TP PostgreSQL du jour 3 est distinct de CloudShop ; aucune commande de la boutique n'y est enregistrée. Scale manuel et adaptation automatique de la consigne sont distincts.
