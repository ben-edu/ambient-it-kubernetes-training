# Corrigé privé — S39
[DRAFT] Attendu d'après le scénario J1-AM-05/06 : cloudshop-commandes utilise cloudshop-commandes:class-1.1, statut Up ; une instance active, écart 3−1=2. Monolithe et Catalogue ne sont pas des instances du service indépendant Commandes ; sauvegardes arrêtées exclues par docker ps. Le registre PREP C02 porte normalement le label training.cloudshop=true ; même labellisé, il n'entre jamais dans le compte des instances métier Commandes. Observer le résultat réel, ne pas déduire le compte d'un label global. Ne pas imposer ID, durée Up ou résultat de répétition non observé.
[OBSERVED historique] K3D-00 ENV-01 : une instance Commandes v1.0, Catalogue, monolithe et registre actifs ; ne pas présenter cette version historique comme sortie attendue du TP v1.1.
[Attendu] tâches : choisir des nœuds adéquats, créer les instances, maintenir la consigne, assurer un accès stable ; une réponse pertinente suffit. Si réel > cible, différence négative signifie réduire ; si 3 instances non conformes à la version souhaitée, compter les conformes séparément. État Running ne prouve pas disponibilité fonctionnelle.
### Diagnostic ciblé
Si Permission denied, vérifier id -nG et getent group docker ; sur VM dédiée seulement, solution validée précédemment : 
```bash
sg docker -c 'docker ps'
```
Si liste vide : docker ps -a, lecture seule. Vérifier session/contexte local sans afficher de secrets. Si matin incomplet, noter l'écart et appliquer le plan B (sortie historique datée et correction collective, pas de PASS apprenant).
### Évaluation
4 points : nom, version, nombre/écart calculé sur réel, responsabilité orchestration. Une réponse explicite : trois nodes k3d ≠ trois VM. Durée réelle, difficultés, statut TP et maîtrise orale à renseigner lors de répétition. Aucun rollback nécessaire pour cette activité read-only.
