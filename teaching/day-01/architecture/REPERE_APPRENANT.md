# Monolithe et microservices — J1-AM-02
[DRAFT] CloudShop : Catalogue présente les produits ; Commandes valide une quantité et calcule un total simulé. Clavier 25 € × 2.

Observez les deux [schémas](../../assets/j1-am-02/S05.svg) et [microservices](../../assets/j1-am-02/S06.svg).
- Monolithe : les modules sont regroupés dans une unité de déploiement.
- Microservices : les responsabilités sont réparties entre services déployables séparément, avec un contrat de communication.
- Un conteneur n'est pas un microservice ; une architecture ne garantit pas à elle seule la disponibilité.

Questions à discuter avant les TP :
1. Où circule la demande de commande dans chaque architecture ?
2. Que faut-il redéployer si le message de confirmation change ?
3. Si Commandes s'arrête dans la deuxième architecture, que peut encore faire le client ?
4. Dans quel contexte préféreriez-vous commencer avec un monolithe ? Pourquoi ?

Aucun terminal pour cette séquence. Les manipulations Docker de vérification arrivent dans J1-AM-04/05. 
