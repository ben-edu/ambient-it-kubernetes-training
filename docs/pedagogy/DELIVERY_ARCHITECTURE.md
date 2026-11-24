# Architecture de livraison — décision du 24/11/2026
[DECISION] Le formateur approuve les formats, le cockpit HTML hors ligne, la génération cohérente et les trois packs distincts proposés. Les six ressources et les gates existants restent obligatoires. Ce document définit le produit cible ; aucun pack final ni cockpit fonctionnel n'est déclaré livré.

## Distribution cible
- Pack Formateur : index.html (cockpit privé), trois PPTX (un par jour, modèle SRC-03 après inspection), script oral FR HTML/PDF, guide FA HTML/PDF, corrigés FR HTML/PDF, QCM et correction, planning, accès aux ressources lab.
- Pack Apprenant : index.html distinct, support PDF, cahier TP FR HTML/PDF, fiche commandes PDF, QCM sans correction. Aucun script oral privé, guide FA ou corrigé.
- Pack Laboratoire : CloudShop, Dockerfiles, scripts shell, manifestes YAML, GitOps, observabilité, README, versions.lock, images ou instructions de distribution vérifiées et procédure reset. Séparer commandes PREP et CLASS, secrets fictifs générés localement, jamais de credentials réels.
- Chaque pack autonome en ZIP ; ZIP complet destiné au formateur seulement. Livrer sources et versions dans GitHub privé ; ne jamais partager le ZIP complet aux stagiaires.

## Cockpit hors ligne
Navigation jour/demi-journée/bloc/slide, aperçu, script FR synchronisé par identifiant (navigation manuelle initiale ; pas de promesse de pilotage automatique PowerPoint), guide FA RTL, commandes copiables, correction, liens lab, recherche locale, repères temporels. Version HTML/CSS/JS sans CDN ni serveur requis, chemins relatifs et ressources embarquées ; fonctionnement depuis file:// à vérifier sur le poste Windows du formateur. Pas de stockage distant, pas de dépendance à une connexion Internet pour lire les supports ; les TP réseau peuvent nécessiter Internet/VM. Deux écrans recommandés ; ne partager que la fenêtre de présentation, pas le cockpit. Solution un écran : partage de fenêtre et notes privées hors partage. Pas d'authentification simulée pour protéger un fichier local : séparation physique des packs.

## Source et construction
Identifiants stables de TIMETABLE, slides, preuves et exercices. Markdown/SVG et manifestes structurés comme sources canoniques dans Git, export HTML/PDF/PPTX à partir des sources ou rapprochement vérifié lorsque le modèle impose une édition manuelle. Les choix précis du générateur restent [OPEN] ; ne pas promettre une synchronisation automatique non implémentée. Manifest de livraison version/commit, inventaire, dépendances, empreintes et instructions. Éviter duplication éditoriale. Ne pas inclure le modèle original sans droits.

## Gates additionnels
Vérifier navigation et recherche hors ligne, copier commandes (avec repli sélection manuelle si clipboard bloqué), RTL/polices PDF, liens internes, ouverture PPTX/PDF, cohérence IDs/temps, rendu visuel, absence de corrigés/secrets dans pack apprenant et absence de chemins privés, décompression ZIP propre. Test sur poste cible avant clôture. Tous ces tests sont [OPEN]. Aucun nouveau développement du cockpit ne doit retarder les contenus essentiels et les mesures VM avant le 30/11. Développer un échantillon de navigation lorsque les premiers blocs sont rédigés, après priorité pédagogique.
