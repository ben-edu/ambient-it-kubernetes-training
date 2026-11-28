# Corrigé privé — registres
[DRAFT] OBSERVED ENV-01 ≠ EXPECTED stagiaire.
A : CS-07c TLS curl vérifié avec CA, 401 UNAUTHORIZED sans compte, 200 {} avec compte. Un certificat accepté ne prouve pas les droits d'accès ; authentification distincte. Docker login réussi avec CLI dédiée, logout observé ; avertissement credentials non chiffrés. Docker traite le loopback spécialement ; login seul ne prouve pas une vérification TLS stricte. Si erreur TLS : date, SAN, CA, port ; pas de -k. Si 401 après login : vérifier compte sans révéler mot de passe.
B : même image ID source/qualifiée, digest de manifeste push/pull identique attendu ; pas nécessairement identique à l'ID local ni à l'empreinte d'une archive. CS-07d monolithe 7d02baff8247b8712e083210a929cdf4d19acfdf4cf130caea61b48fefbb18a3, push 3.785s, pull 2.216s avec cache ; ancien test a retiré uniquement tag distant local, TP ne le fait pas. Chemin lab01/* non testé. Si tag distant occupé, arrêter, nouveau nom réservé par formateur. 
C : CS-07e Catalogue 6 couches Mounted et 2 Pushed, Commandes 1.0 6 Mounted et 3 Pushed, 1.1 7 Already present et 2 Pushed ; ces comptages varient avec ordre et cache. Chaque image 185 MB disk / 45.3 MB content (affichage arrondi), volume registry 45.33 MB à CS-09a, pas équivalent à somme de 4 tags. RootFS diffIDs != digests compressés. docker system df comprend images/caches/volumes/conteneurs du moteur. 
D correction possible :
```bash
docker ps --filter label=training.cloudshop=true
docker inspect -f '{{.Name}} {{.Image}} {{.State.Status}}' cloudshop-monolith cloudshop-catalogue cloudshop-commandes
curl -sS --max-time 5 http://127.0.0.1:18081/info
curl -sS --max-time 5 -H 'Content-Type: application/json' -d '{"product_id":"P01","quantity":2}' -w '\nHTTP %{http_code}\n' http://127.0.0.1:18081/api/orders
docker logs --tail 10 cloudshop-catalogue
```
Attendu : monolithe 1.0, Catalogue 1.0 message Formation Kubernetes, Commandes 1.1, 5000 cents 200, nouveau message ; le registre actif peut figurer dans ps. Preuves CS-05/06, non rejouées intégralement sur réseau replay ; états élèves à constater. Pas de port hôte Commandes car seul Catalogue l'appelle via réseau interne. 
E : orchestration : décrire état désiré, planifier, maintenir replicas et réconcilier état réel ; aucune promesse que Kubernetes corrige toute panne ou répare la logique métier. L'absence de temps mesuré, distribution VM neuves et sizing cluster reste ouverte.
[C02] Attendu target-monolith/target-commandes : REGISTRY_TARGET_FREE seulement après lecture authentifiée 404 NAME_UNKNOWN/MANIFEST_UNKNOWN et absence tag local. Commandes source cloudshop-commandes:class-1.1, cible lab01/cloudshop-commandes:class-1.1. Vérifier digest/ID, logout, retained. Le registre de classe, ses nouveaux chemins et ses preuves restent PREPARED ; ne pas substituer résultats ENV-01.
