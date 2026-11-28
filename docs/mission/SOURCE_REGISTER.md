# Registre des sources et hiérarchie des preuves

**IMPORTANT** : la référence officielle est le document transmis par Ambient IT. Ce dépôt ne stocke pas les originaux contractuels ni les emails complets ; il en consigne les exigences utiles avec provenance pour limiter les données personnelles.

| ID | Source | Datation | Utilisation | Référence d'accès |
|---|---|---|---|---|
| SRC-01 | `Annexe-1-Fiche-descriptive-formation-kubernetes.pdf` — **Formation Kubernetes**, 5 pages, mention « Mis à jour le 08/09/2026 » | pièce jointe courriel Matthias 30/10/2026 | **Programme technique contractuel** : objectifs, public, prérequis, jours 1–3, pédagogie 60/40, QCM | [Email Matthias + pièces](https://mail.google.com/mail/u/0/#all/1a18c7c5c8757f2d) |
| SRC-02 | `Guide à destination de nos formateurs.docx.pdf` — 8 pages, « Mise à jour le 20/05/2025 » | pièce jointe du même mail | Consignes pratiques : prérequis 7 jours avant, participation, TP, qualité, supports, Digiforma | même email |
| SRC-03 | `Ambient_IT_Template_2025.pptx` | pièce jointe du même mail | Modèle de présentation pour supports, séquençage et accueil des apprenants | même email |
| SRC-04 | Mail Matthias « Récapitulatif formateur » | 30/10/2026 | TJM 500€ HT, orientation 40% théorie/60% pratique, suggestion ~35–40 diapositives/jour | [fil candidat/Matthias](https://mail.google.com/mail/u/0/#all/1a17f31d14e967bb) |
| SRC-05 | Mail Aurélia + DocuSign | 20/11/2026 | Contrat + bon de commande à signer ; question « VM ou infrastructure entière ? » | [fil Aurélia](https://mail.google.com/mail/u/0/#all/1a1f9266a5d95a0a) |
| SRC-06 | Contrat / bon de commande reçu via DocuSign, **14 pages (2 BDC + 12 contrat/annexes)** | 20/11/2026 | 3j/21h, 09:00–12:30 / 13:30–17:00, 1500 € HT, délai 60j après réception facture, obligations | **Conservé hors dépôt** ; obtenir de l'utilisateur si révision indispensable |
| SRC-07 | Réponse Matthias après questions du formateur | 23/11/2026, 10:04 | 4 participants max actuellement ; questionnaires relancés ; VM disponibles ; restrictions réseau pas attendues ; **programme interentreprises à suivre** | Chaîne Aurélia / Matthias, sans recopier les données personnelles |
| SRC-08 | Relevé terminal de l'utilisateur sur VM lab K3s | 23/11/2026 | état K3s, OS, CPU, RAM, disque, pods, StorageClass | `docs/architecture/INVENTORY_BASELINE.md` ; sortie fournie par utilisateur |
| SRC-09 | Précision utilisateur : autre VM Argo CD et séparation de production | 23/11/2026 | isolation du laboratoire et actifs à inventorier | `docs/architecture/INVENTORY_BASELINE.md` |

## Savoir distinguer les sources
- **SRC-01 = exigence technique officielle.** Les annexes Kubernetes Avancé, Docker et Prometheus/Grafana décrivent d'**autres formations**, non cette session.
- **SRC-02/SRC-03 = modalités/formats** ; prudence si une consigne pédagogique du guide diffère de la pièce signée.
- **SRC-07 = état opérationnel connu** ; nombre final, profils, réseau et VMs allouées peuvent changer.
- **Les exemples de labs et ressources sont des propositions internes**, jamais des éléments prétendument écrits dans le programme.

## Vérifications documentaires ouvertes
1. Contrat DocuSign effectivement signé ? **Non vérifié**.
2. Annexe 1 formellement rattachée à l'enveloppe signée = version du 08/09/2026 ? **Non vérifié**.
3. Résultats Digiforma des questionnaires de positionnement ? **En attente au 23/11**.
4. VM Ambient IT allouées et accès/ressources/temps de snapshot ? **Pas confirmés**.

## Documentation technique externe (ne remplace pas SRC-01)
- K3s requirements : https://docs.k3s.io/installation/requirements
- k3d : https://k3d.io/stable/
- Private registry imagePullSecrets : https://kubernetes.io/docs/tasks/configure-pod-container/pull-image-private-registry/
- Kubernetes main docs : https://kubernetes.io/docs/

## Vérification directe des originaux — 28/11/2026 (C04a)
SRC-01 5 pages (08/09/2026), SHA256 `bdf05521af0a6d3b173413670596f5c09a80a628c8993a504e40ecf2a81f2954` ; SRC-02 8 pages (20/05/2025), SHA256 `024410f126e3d466420842f5fe1fb67bf30c84c86d3b605b348e492285131bd9` ; SRC-03 PPTX 61 slides, 9906000 × 6858000 EMU (13:9), SHA256 `04e97234c83d6e65bfc7fb82c40d070f6414307d28ab7c3c035ac564dbdd634c`. Pièces du mail SRC-01 téléchargées, PDF extraits, premières 8 slides du modèle rendues et examinées. Originaux et données personnelles non republiés. Mail Aurélia 27/11 : propre template autorisé, quatre premières slides du modèle en exemple ; slides pour relecture semaine du 30/11 ; QCM personnalisé ≥5 questions avec réponses, envoi automatique dernier jour à 16h, satisfaction avant fin ; émargements 9h/13h ; réponse prérequis au mail organisation environ 6 jours avant, incident >5 min contacter organisme. Trois inscrits confirmés, capacité 4, relance positionnement ; effectif final non garanti. Aucun mail envoyé. Voir audit C04a.

## C04e — guide actualisé et QCM d'origine, 28/11/2026
[SOURCE] Pièces du message Aurélia du 27/11 [email](https://mail.google.com/mail/u/0/#all/1a21c07232ba8429) récupérées et textes relus : SRC-02b `Guide à destination de nos formateurs - Juillet 2025.pdf`, 9 pages, mise à jour 01/07/2025, SHA256 501c6b0a308c572130d0617576edd71d11bc127c335334c4de34b9ca0db55aec. Cette version plus récente précise p.2 : à 16h envoi des deux questionnaires, réserver 20 minutes en fin de formation, QCM puis satisfaction, questionnaire intervenant en parallèle. P.3 prérequis recommandés ≥7 jours ; audit inter+ si 3 participants de même entreprise (non établi) ; p.4 minimum recommandé 30–50 slides/jour, pas maximum ; ne pas parler >30min en continu, prévoir bonus et TP cohérents ; p.6–7 mode dégradé et pauses classe mixte 10h30/15h (horaires déjeuner contrat priment). SRC-10 QCM original `evaluation_qcm-de-validation-des-acquis-kubernetes (5).pdf`, 1 page SHA256 50f5230427a603ad8d87f3438cbfb9896697083e0320af3fd2b7c404ec6a2c7f, 5 questions conteneur/VM, rôle K8s, Pod, CLI, create. Ne pas republier originaux. Mail 27/11 relu : 3 inscrits confirmés, max4 ; recherche ciblée de nouveaux messages après 27/11 n'a pas établi snapshot/restauration. Aucun mail envoyé. Nouveau guide prévaut pour conduite pédagogique ; garder contrat/annexe officiels. Voir C04e arbitrages.
