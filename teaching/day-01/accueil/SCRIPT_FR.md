# J1-AM-01 — script oral intégral du formateur
[PROPOSAL / DRAFT] Français simple, à lire à voix haute en répétition. Les indications entre crochets ne sont pas prononcées. Les réponses conditionnelles servent uniquement si la situation se présente. Ne pas lire le texte des diapositives mot à mot. Durée totale prévue 15 min ; aucune durée réelle mesurée.

## J1-AM-01-S01 — 09:00–09:03
### 09:00–09:00:45 — accueil et contrôle audio
[Afficher la première slide, caméra si possible, regarder le groupe.]
« Bonjour à toutes et à tous ! Bienvenue à cette formation Kubernetes. Avant de commencer, est-ce que vous m'entendez bien ? Est-ce que vous voyez mon écran ? Vous pouvez me répondre dans le chat ou à l'oral. »
[Attendre quelques réponses, repérer les personnes qui ne répondent pas. Si un problème : « Merci de me le signaler dans le chat. Nous allons vérifier rapidement. Si nécessaire, nous continuerons avec le support écrit pendant que l'accès est rétabli. »]
### 09:00:45–09:01:30 — présentation
« Je suis votre formateur pour ces trois jours. Mon domaine, c'est l'administration des systèmes et le DevOps. Ce qui m'intéresse particulièrement, c'est de comprendre comment une application fonctionne, comment on la déploie et comment on réagit quand quelque chose ne marche plus. C'est cette approche que nous allons utiliser ensemble. »
### 09:01:30–09:03 — le fil rouge
[Montrer successivement Application, Conteneurs, Kubernetes.]
« Pendant ces trois jours, nous allons travailler sur une petite boutique en ligne fictive qui s'appelle CloudShop. Elle permet de consulter des produits et de simuler une commande. Nous allons garder cette même application pour voir comment elle évolue. D'abord, nous allons comprendre son architecture. Ensuite, nous allons utiliser des conteneurs pour la faire fonctionner. Enfin, nous allons voir comment Kubernetes peut nous aider à gérer son déploiement. Nous n'allons pas apprendre un langage de programmation : le code de l'application sera déjà disponible. Notre objectif, c'est de comprendre et de manipuler l'environnement qui permet à cette application de fonctionner. »
[Pause courte, pointer les trois étapes.]
« Avant de rentrer dans les détails, j'aimerais connaître un peu votre expérience. »

## J1-AM-01-S02 — 09:03–09:08
### 09:03–09:03:30 — consigne
[Afficher S02. Inviter à répondre dans l'ordre d'affichage, ou dans le chat si micro indisponible.]
« Je vous propose un petit tour de table. Présentez-vous brièvement : quel est votre métier ou votre activité, et dans quel contexte utilisez-vous ces outils ? Avez-vous déjà utilisé Linux, Docker ou Kubernetes ? Et qu'est-ce que vous aimeriez savoir faire à la fin de cette formation ? Environ quarante-cinq secondes chacun. Il n'y a pas de bonne ou de mauvaise réponse. »
### 09:03:30–09:06:30 — interventions des présents (maximum quatre)
« Je vous laisse la parole. »
[Écouter 45 secondes par personne ; si trois présents, consacrer les 45 s restantes à reformuler une attente ou une question d'accès réelle. Noter seulement niveau, objectif, éventuel blocage. Après chaque prise de parole : « Merci. » Si réponse vague : « Avez-vous déjà lancé un conteneur, par exemple ? » Si une personne dépasse : « Merci, je note votre question. Nous pourrons y revenir pendant le TP correspondant. Je laisse la parole à la personne suivante. » Si personne ne répond : « Vous pouvez aussi écrire quelques mots dans le chat. »]
### 09:06:30–09:07:30 — synthèse conditionnelle
« Merci pour vos présentations. Cela me permet de mieux adapter les explications et le rythme. »
[Reformuler une ou deux attentes réellement entendues, jamais inventées. Selon le groupe : « Si vous découvrez Docker, nous reprendrons les bases avant de passer à Kubernetes. » / « Si vous connaissez déjà Docker, je vous proposerai de bien vérifier les résultats et d'expliquer ce que vous observez. » / « Je note aussi les sujets qui dépassent le programme. Nous pourrons en parler si le temps le permet. »]
### 09:07:30–09:08 — transition
« Nous avons trois jours et un programme à suivre. Nous allons avancer progressivement, avec des explications et surtout des manipulations. Voyons maintenant ce que nous allons faire ce matin. »

## J1-AM-01-S03 — 09:08–09:15
### 09:08–09:10 — objectifs du matin
[Afficher S03, pointer les trois objectifs.]
« Ce matin, nous allons commencer par comprendre la différence entre une application monolithique et une application composée de microservices. Pour cela, nous utiliserons CloudShop. Vous verrez que deux applications peuvent proposer les mêmes fonctions à l'utilisateur, tout en étant organisées différemment à l'intérieur. Ensuite, nous parlerons de bonnes pratiques pour construire des applications adaptées aux environnements cloud, notamment les douze facteurs. Nous les verrons avec des exemples simples. Puis nous passerons à Docker : nous allons récupérer une image, démarrer un conteneur, observer son fonctionnement et construire nos propres images. Nous verrons aussi ce qu'est un registre d'images. Cet après-midi, nous allons créer un cluster Kubernetes de laboratoire, déployer et exposer CloudShop, puis augmenter le nombre d'instances. Demain, nous travaillerons sur les Pods, la configuration, les services, les mises à jour et GitOps. Le troisième jour, nous verrons le stockage, une base de données répliquée, les logs, les métriques, les traces et le diagnostic. Nous étudierons aussi les conditions de mise à l'échelle automatique et de disponibilité : nous ne construirons pas une véritable production hautement disponible. Aucun paiement réel, aucune certification CKA ou CKAD pendant cette session. »
[Pause ; ne pas développer les définitions maintenant.]
### 09:10–09:12 — méthode
[Pointer le cycle Comprendre → Manipuler → Vérifier → Expliquer.]
« Nous travaillerons de neuf heures à douze heures trente, puis de treize heures trente à dix-sept heures. Les émargements arrivent par mail à neuf heures et treize heures. Le dernier jour, un questionnaire permettra de vérifier les acquis, et vous donnerez votre avis avant la fin. Nous préciserons les pauses ensemble sans modifier les horaires du cours. À chaque étape, nous allons suivre la même méthode. D'abord, je vous explique ce que nous voulons faire et pourquoi. Ensuite, je vous montre une manipulation, puis vous allez la réaliser dans votre environnement. Après chaque commande importante, nous allons regarder le résultat. Un message qui ne contient pas d'erreur ne suffit pas toujours : il faut vérifier que le résultat correspond bien à notre objectif. Enfin, nous allons expliquer ce que nous avons observé. »
« Par exemple, si une application ne répond plus, je ne veux pas que nous recommencions immédiatement toute l'installation. Nous allons d'abord chercher ce qui ne fonctionne pas. Les erreurs font partie des travaux pratiques. Vous pouvez me poser des questions pendant les explications ou les exercices. Si vous êtes bloqués, dites-moi à quelle étape et quel message vous voyez, sans partager de mot de passe ni de clé privée. »
### 09:12–09:13:30 — repérage des accès
« Avant de commencer la partie technique, j'aimerais vérifier que tout le monde sait comment accéder à son environnement de travaux pratiques. Si vous avez reçu vos informations d'accès et que vous pouvez ouvrir votre environnement, écrivez OK dans le chat. Si vous rencontrez un problème, écrivez ACCÈS. Ne partagez pas vos identifiants. Nous allons traiter les difficultés sans bloquer inutilement le groupe. Si un problème d'accès persiste, nous contacterons l'équipe Ambient IT. »
[Attendre et compter les réponses ; noter OK / ACCÈS / inconnu. Ne pas demander d'installation, ni déclarer un accès validé si non essayé. Si blocage : « Merci, j'ai noté le problème. Nous pouvons commencer les schémas ensemble. Nous traiterons l'accès avant les manipulations. »]
### 09:13:30–09:14:30 — contrôle de compréhension
« Petite question avant de continuer : si nous lançons un programme et qu'aucune erreur ne s'affiche, est-ce que cela suffit pour dire que l'application fonctionne ? »
[Attendre 5–10 s.]
Réponse attendue : non, il faut vérifier un résultat concret.
« Exactement. Par exemple, nous devons vérifier que l'utilisateur peut réellement accéder à l'application ou réaliser l'action attendue. C'est ce que nous allons faire pendant les exercices. »
[Si silence : « Imaginez une boutique qui s'ouvre mais qui ne permet plus de commander. Est-ce qu'elle fonctionne complètement ? Non. Nous devons vérifier la fonction que nous attendons. »]
### 09:14:30–09:15 — transition
« Très bien. Pour commencer, oublions les conteneurs et Kubernetes pendant quelques minutes. Imaginons simplement notre boutique CloudShop : un client consulte un produit, puis il veut passer une commande. Comment organiser ces deux fonctions dans une application ? Je vais vous montrer deux possibilités. »
[Passer à J1-AM-02 ; aucun terminal. Fin de la séquence.]

## Répétition
Lire les paroles, simuler les réponses de trois puis quatre personnes, mesurer chaque sous-bloc, garder le créneau 15 min ou documenter l'ajustement. En cas de retard, réduire les répétitions de l'introduction, jamais inventer des réponses ou masquer un blocage d'accès. La validation de maîtrise dépend de la répétition et de l'approbation du formateur.

[C04a] Ne jamais promettre un TP HPA ou une visualisation Grafana multi-signaux réussis : modalités et preuves à résoudre avant validation finale (voir audit C04a). Utiliser un échange privé pour les besoins d'aménagement, sans données médicales. La démonstration effective des accès et les délais de parole sont à mesurer.
