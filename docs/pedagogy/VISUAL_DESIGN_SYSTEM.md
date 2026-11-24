# Design system pédagogique — v0.1

[DECISION 2026-11-24] Visuels utiles obligatoires sur les trois jours, théorie ET TP. Palette/gabarits proposés, à valider. Inspecter Ambient_IT_Template_2025.pptx avant production ; ne pas republier l'original sans droit.

## Langage visuel
- 16:9, lisibilité écran partagé, une idée dominante, titre-message, texte court ; 70/30 visuel/texte indicatif sur slides conceptuelles, pas quota. Schémas vectoriels éditables, pictogrammes simples, illustrations concrètes et captures réelles annotées. Pas d'images purement décoratives.
- Palette proposée : Catalogue bleu #487FB5, Commandes vert pétrole #238C81, Paiements violet #8965B2, Notifications ocre #C18A42, infrastructure gris #64748B, incident rouge #DC5252. Nom et forme complètent la couleur ; contraste suffisant. Distinguer les frontières unité de déploiement, conteneur, Pod, Node et cluster.
- Pictogrammes : utilisateur/personne, client/écran, catalogue/sac, commandes/panier, image/paquet, conteneur/boîte, Pod/groupe de boîtes, Node/serveur, Service/réseau, volume/disque, base/cylindre, logs/document, métriques/courbe, traces/chemin, GitOps/branche, incident/triangle. Flèches orientées et étiquetées selon le flux réel.
- Même Catalogue de l'architecture à Docker, Kubernetes, mises à jour et observabilité. Révélation progressive si utile ; alternative statique PDF. Ne pas présenter maquette/simulation comme capture réelle. Bibliothèque teaching/assets : SVG éditables, exports PNG, provenance/licence/version, texte alternatif ; logos officiels et images externes avec droits vérifiés.

## Storyboard / TP
Chaque slide : ID, ID officiel, objectif, message, composition/visuel, source, progression, renvoi au script oral français intégral synchronisé (pas une phrase isolée), gestes, question et réponse attendue, transition, lien TP et preuve si résultat testé. Réutiliser le langage visuel dans les guides.
TP : objectif, diagramme état initial, prédiction, commande exacte copiable/cible/effet, diagramme état attendu, preuve réelle annotée, analyse et diagnostic/reset. Corrigé séparé ; distinguer attendu, simulation et constaté.

## Gate visuel
Avant production en série : faire accepter au formateur un échantillon (concept, architecture, commande/TP, résultat) adapté au modèle officiel. Après production : rendre toutes les slides en images et inspecter chacune (contraste, taille, alignement, débordements, exactitude flèches/labels, cohérence), PDF statique, synchronisation du script, guides TP et captures. Corriger puis recontrôler. Aucune approbation présumée. Aucun asset ou slide final créé à cette étape.
