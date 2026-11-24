# PREP — LAB-01 (hors classe)
[DRAFT] VM de chaque stagiaire isolée, Docker opérationnel, shell Bash, curl, iproute2 (ss), droits Docker autorisés (équivalents à privilèges élevés sur daemon rootful), accès SSH si distant, ports 18080 et client 28080 libres. Pas de Docker sur production. Vérifier effectivement les quatre accès et la VM formateur avant la classe ; ces accès ne sont pas encore prouvés. Préparer les images cloudshop-monolith:1.0, cloudshop-catalogue:1.0, cloudshop-commandes:1.0 et :1.1, code préparé pour les TP suivants. Ne pas divulguer le dépôt privé ou credentials. 

## Distribution
[OBSERVED ENV-01] Pull public python:3.12-slim-bookworm 11.568s ; digest observé python@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df. Pull applicatif via registre local authentifié testé avec cache uniquement (CS-07d). Adresse 127.0.0.1:15000 est locale à chaque VM ; ne pas supposer un registre partagé.
[PROPOSAL] Pour LAB-01 faire le pull public réel, puis exécuter l'image monolithe préchargée. Pour préparer une archive depuis un hôte de lab validé : 
```bash
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}} {{.Architecture}}'
docker save -o cloudshop-monolith-1.0.tar cloudshop-monolith:1.0
sha256sum cloudshop-monolith-1.0.tar > cloudshop-monolith-1.0.tar.sha256
```
Transférer archive et empreinte par voie autorisée ; sur VM isolée, vérifier l'absence de tag conflictuel avant load :
```bash
sha256sum -c cloudshop-monolith-1.0.tar.sha256
docker load -i cloudshop-monolith-1.0.tar
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}} {{.Architecture}}'
```
ID attendu du prototype corrigé : sha256:7d02baff8247b8712e083210a929cdf4d19acfdf4cf130caea61b48fefbb18a3, amd64 ; ne pas confondre empreinte archive, image ID et digest manifeste. Les save/load sur VM neuve, distribution réelle et délais sont [OPEN], pas exécutés ici. Précharger également python:3.12-slim-bookworm si réseau indisponible ; signaler la substitution et ne pas simuler pull. Préparer les sources des trois Dockerfiles pour TP suivant ; aucune réinstallation Docker en classe.
 
## Prévol
```bash
docker version
docker image inspect cloudshop-monolith:1.0 --format '{{.Id}} {{.Config.User}}'
docker ps -a --filter 'name=^/cloudshop-monolith$'
ss -lntH 'sport = :18080'
```
Si nom ou port occupé, arrêter et examiner avec formateur, pas de suppression arbitraire. Sur VM stagiaire neuve, aucun conteneur de ce nom attendu. Vérifier que la sortie inspect correspond à l'artefact approuvé. Le TP ne doit pas être copié dans ENV-01 actuel (monolithe déjà présent). Si tunnel SSH utilisé, fournir aux stagiaires leur utilisateur/hôte/port réel et tester depuis le poste navigateur. Pas de nouveau port public.
 
## Répétition ciblée
Collecter CS-02 manquant : docker exec id, cat VERSION, inspect avant/après, stop et sortie curl 000/exit, start et health/commande 200, même ID ; mesurer temps de commandes et disponibilité séparément. Rester sur VM dédiée, ne pas relancer un test uniquement pour remplir une valeur secondaire. Laisser monolithe actif pour J1-AM-05. Aucun PASS ni dimensionnement supplémentaire à la rédaction.
