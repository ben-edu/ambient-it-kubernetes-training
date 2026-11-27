# J1-PM-01 — actifs visuels

[DRAFT v0.3 — 27/11/2026] S35–S39 redessinées à partir de la direction artistique approuvée : illustrations originales, pictogrammes natifs, topologie cohérente à deux machines S35/S37, 3→2→3 instances et convergence conditionnelle. S39 CLASS = `docker ps` uniquement ; l'apprenant repère IMAGE/STATUS/NAMES. Script FR, guide FA, TP, correction et PREP synchronisés et relus. Source active unique [build-v03.py](build-v03.py), commit a85e831f6e84b706f6500adfe3cef3dd4d7f0c89, blob 99b60871ad1cbdec4794ddd61a727c78905377fb identique au générateur exécuté localement (python-pptx 1.0.2). Exports de travail livrés dans le chat : PPTX 5 slides 16:9 entièrement natifs (aucune image raster), PDF 5 pages issu du PPTX, HTML/SVG autonomes générés par la même source ; binaires non stockés dans Git, reproductibles depuis le générateur. Rendu LibreOffice de chaque page inspecté, retour à la ligne S36 et taille des instances corrigés puis nouveau rendu vérifié. Les SVG et preview.html v0.2 historiques dans ce dossier ne sont plus les sources actives. Modèle officiel SRC-03 non appliqué, vérification PowerPoint Windows, acceptation finale, répétition et chronométrage ouverts ; aucun PASS pédagogique ou technique nouveau. 230/1260 min conçues en brouillon, aucun changement VM. Prochaine unité J1-PM-02 S40, création cluster k3d ; privilégier commandes CLASS courtes via fichier de configuration documenté, sans masquer les notions essentielles. Snapshot Pascal toujours en attente.

## Régénération des exports (poste de conception, pas VM stagiaire)

```bash
python -m pip install python-pptx==1.0.2
python build-v03.py ./v03
```
PPTX, SVG et aperçu HTML produits dans `v03/`. Pour le PDF de revue, exporter le PPTX avec PowerPoint ou LibreOffice ; vérifier le rendu et les polices. Ne pas utiliser les anciens S35.svg–S39.svg et preview.html racine dans le pack courant. Les visuels sont des schémas originaux et non des captures ; le pictogramme de roue est une représentation pédagogique, pas le fichier de logo officiel. Les sources pédagogiques se trouvent dans [orchestration](../../day-01/orchestration/STORYBOARD.md).
