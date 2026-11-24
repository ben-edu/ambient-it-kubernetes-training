# Correction réservée au formateur — J1-AM-02
[DRAFT] Questions orales, pas un TP autonome.
1. Monolithe : navigateur HTTP vers application, appel interne du Catalogue vers calcul Commandes. Microservices : navigateur HTTP vers Catalogue, puis HTTP vers Commandes et réponse dans le sens inverse.
2. Monolithe : redéployer l'unité. Microservices : remplacer Commandes si contrat et dépendances compatibles. CS-05 observé 1.0→1.1, Catalogue même instance 1.0, total 5000 centimes. Durée d'interruption inconnue.
3. Dans CloudShop : page et produits encore accessibles, POST commande 503 (CS-06), santé locale Catalogue 200 ; après reprise, commande 200. Arrêt unique monolithe : indisponibilité de toutes les fonctions attendue, preuve complémentaire CS-02 à recueillir. Ne pas déclarer une panne totale si une autre instance existe.
4. Petit projet/équipe, peu d'évolution indépendante : monolithe raisonnable. Besoin de déployer/scaler séparément : séparation potentiellement utile, à mettre en balance avec complexité opérationnelle. Pas de règle absolue.
Relances : « Où se trouve la frontière de déploiement ? », « Quel service dépend de quel autre ? », « Le contrat a-t-il changé ? ». Accepter formulation équivalente. Ne pas afficher cette fiche aux stagiaires avant réponse. Preuves [journal ENV-01](../../../tests/CLOUDSHOP_ENV01.md), non résultats de classe.
