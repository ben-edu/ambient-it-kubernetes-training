# Script oral FR — J2-PM-03 (S140–S147)
[DRAFT] 40 minutes prévues ; 20 théorie, 20 pratique. Images v1.0/v1.1 réutilisées. VM dédiée isolée, aucun changement de CloudShop original. Les schémas sont conceptuels, pas des captures ni des mesures.

## S140 — 15:10–15:15
[0–1 min : rappeler le retour précédent à 1.0 ; pointer la première colonne.]
« Nous avons appris à changer la version d'un Deployment puis à revenir à un template antérieur. Nous allons maintenant découvrir deux autres stratégies de publication. Le but reste le même : proposer une nouvelle version en maîtrisant les risques. Mais le mécanisme est différent. »
[1–3 min : suivre les trois colonnes.]
« Avec RollingUpdate, un seul Deployment organise progressivement le remplacement de ses Pods. Les anciens et les nouveaux ReplicaSets peuvent coexister pendant la transition. Avec blue/green, on maintient deux ensembles de Pods qui appartiennent à deux Deployments distincts. L'un reçoit les requêtes, l'autre est préparé et testé. Quand nous sommes prêts, nous changeons la destination du trafic. Avec canary, les deux versions restent accessibles pendant une période d'observation. On essaie d'exposer une partie limitée des requêtes à la nouvelle version, pour vérifier son comportement avant généralisation. Notre exercice Kubernetes utilisera des labels ; il ne possède pas un moteur de pondération. »
[3–4 min : question, attendre réponse.]
« Si je veux garder les anciennes instances disponibles et éviter de les remplacer immédiatement, quelle stratégie correspond le mieux à ce besoin ? » [Blue/green.] « Si je veux observer une nouvelle version sans diriger tout le trafic vers elle ? » [Canary.]
[4–5 min : transition.]
« Aucun choix n'est toujours meilleur. Blue/green demande de la capacité pour deux ensembles ; canary demande de mesurer et d'isoler les risques ; rolling update dépend aussi de la compatibilité des versions et de la capacité disponible. Pour comprendre la bascule, reprenons notre notion de Service et de selector. »

## S141 — 15:15–15:20
[0–2 min : montrer les groupes et la flèche vers green.]
« Imaginez deux Deployments. Nous appelons le premier blue, avec la version 1.0, et le second green, avec la version 1.1. Ces noms de couleurs désignent des groupes de publication, pas des versions Kubernetes. Ils partagent un label qui identifie notre exercice mais chacun possède son propre label de couleur. Le selector de chaque Deployment contient les deux labels ; il ne doit pas recouvrir le selector de l'autre Deployment. »
« Le Service choisit au départ seulement les Pods blue. Green peut être prêt sans recevoir le trafic de ce Service. Avant de basculer, nous vérifions son état et nous exécutons une requête directe sur sa nouvelle instance. Une sonde Ready ne suffit pas à vérifier le contrat métier. »
[2–4 min : suivre la flèche Service→green.]
« Pour changer de destination, nous modifions le selector du Service : blue devient green, le label commun reste. Le Service conserve son nom et sa ClusterIP. Le contrôleur met à jour les EndpointSlices ; le dataplane doit ensuite prendre en compte le changement. Les connexions existantes et la propagation peuvent retarder le résultat. Ce n'est pas une garantie de bascule instantanée ou sans erreur. Nous vérifierons les destinations prêtes puis les réponses réelles. Les anciens Pods blue restent disponibles pour un retour, mais sont hors de la sélection du Service. »
[4–5 min : question.]
« Faut-il reconstruire l'image, modifier le Deployment blue ou supprimer ses Pods pour basculer ? » [Non, modifier uniquement le selector du Service.] « Si nous voulons revenir en arrière, quelle propriété faut-il rétablir ? » [Le selector blue.] « Et si nous voulons faire coexister les deux versions pour observer les résultats ? »

## S142 — 15:20–15:25
[0–2 min : pointer les deux branches.]
« Le canary n'a pas exactement le même objectif que le blue/green. Nous ne dirigeons plus toutes les nouvelles connexions vers green. Pour notre démonstration, le Service conserve le label commun et retire la condition de couleur. Les deux Deployments restent indépendants. Le Service peut donc sélectionner les deux Pods blue et le Pod green. »
[2–4 min : compter les Pods, distinguer endpoints et demandes.]
« Nous avons deux destinations blue et une green. Green représente un tiers des endpoints prêts. Mais attention : Kubernetes Service ne possède pas un paramètre qui signifie ici 33 pour cent des requêtes. Les connexions, leur durée, les mécanismes de distribution et le client ont un effet. Même avec des connexions courtes, nos trente requêtes ne sont pas un échantillon de production. Il est possible de voir une distribution différente de deux tiers/un tiers, voire de ne voir qu'une version. Nous noterons exactement ce que nous voyons, même si cela ne correspond pas à notre prédiction. »
« Pour garantir une règle de routage pondérée, un système de routage approprié et une validation de cette règle sont nécessaires. Ce n'est pas ce que nous installons ici. Nous ne prétendons pas faire une stratégie de canary complète de production, avec seuils de promotion et analyse automatisée. »
[4–5 min : demander prédiction.]
« Si j'observe 20 réponses blue et 10 green, est-ce une preuve d'une pondération configurée à 33 pour cent ? » [Non, une observation sur 30.] « Et si green ne répond jamais mais son endpoint existe ? » [Constater la limite, examiner la distribution et ne pas annoncer un canary observé sur deux versions.] « Voyons maintenant comment faire cette manipulation sans toucher à notre boutique principale. »

## S143 — 15:25–15:30
[0–2 min : pointer le chemin du haut puis celui du bas.]
« Regardez les deux chemins. En haut, notre application reste comme après le rollback : Catalogue 1.0 appelle le Service commandes, qui sélectionne trois Pods Commandes 1.0. Nous n'allons changer ni ce Service ni ces Deployments. En bas, nous créons un chemin temporaire nommé release-commandes. Il utilise exactement les images de Commandes déjà préparées, mais avec des labels distincts, sans le label app=commandes. Ainsi les trois Pods du TP ne correspondent pas aux selectors de la base. »
« Notre client de test est un processus Python lancé par kubectl exec dans le Pod Catalogue. Il ne passe pas par le serveur HTTP Catalogue : il appelle directement le Service temporaire, sur la route /internal/orders, en fournissant un produit normalisé P01 à 2500 centimes et une quantité deux. Nous utilisons cette API parce que le service Commandes attend ce format. Les commandes sont simulées, rien n'est persisté. Nous observons le vrai Service et le vrai backend de test, pas une bascule du site ou une mesure des utilisateurs réels. »
[2–4 min : rappeler limites et ressources.]
« Deux blue et un green représentent trois Pods supplémentaires dans la même VM. Ce choix réduit le coût du TP ; il ne signifie pas que green a une capacité équivalente à blue. Les labels sont une séparation logique, pas une isolation réseau. Nous ne publions aucun port et nous n'installons rien en production. Fluentd reste en place, mais ses chemins sont limités aux noms catalogue et commandes, et ne collectent pas nos Pods release-*. Nous n'allons pas modifier sa configuration maintenant. »
[4–5 min : préparer déroulé.]
« Notre parcours sera simple : créer, tester blue, prétester green et basculer, sélectionner les deux groupes, mesurer, revenir vers blue, retirer uniquement les objets créés. À chaque étape, vérification avant de continuer. »

## S144 — 15:30–15:35
[0–2 min : Terminal B, dossier releases ; participants créent session et lancent garde.]
« Ouvrez la fiche TP. Nous réutilisons le kubeconfig dédié. Créez un répertoire privé avec mktemp dans votre HOME ; la variable SESSION conserve son chemin. Lancez bash release.sh start "$SESSION". Le garde vérifie notre VM, CloudShop après rollback, les deux images déjà importées dans les trois nœuds, le tunnel fermé, puis l'absence des noms et du label temporaires. Il enregistre un snapshot de départ dans la session. Si une vérification échoue, arrêtez-vous et gardez la sortie. »
[2–3 min : lire manifeste, prédire.]
« Lisez release.yaml. Où se trouve le label commun ? Où est la couleur ? Pourquoi les deux selectors des Deployments sont-ils différents ? Regardez aussi le Service : quelle version doit recevoir les requêtes au départ ? » [Blue.] « Les images ont imagePullPolicy Never. Nous n'allons pas télécharger d'image. »
[3–5 min : création après accord, noter UID, attendre et record.]
« Avec mon accord, lancez kubectl create -f release.yaml. Les trois objets sont nouveaux ; si la création est partielle, ne relancez pas. Relevez les UID avec la commande de la fiche. Attendez la convergence des deux Deployments. Si le temps dépasse le créneau, nous noterons le temps réel ; ne supprimons pas une étape de sécurité. Lancez ensuite bash release.sh record "$SESSION". Il vérifie les deux groupes, le Service et ses endpoints blue, enregistre les UID et la ClusterIP, puis effectue huit commandes directes. »
[Observer ENDPOINTS et SAMPLES.]
« Relevez les noms et IP des deux endpoints blue, et les versions et instances effectivement reçues. Nous attendons uniquement 1.0 dans ces huit réponses, mais pas obligatoirement les deux instances. Green est prêt, hors sélection. »

## S145 — 15:35–15:40
[0–1 min : prédire avant commande.]
« Maintenant nous voulons basculer vers green. Quelle propriété de quel objet doit changer ? » [Selector du Service release-commandes uniquement.] « Combien de destinations attendons-nous après convergence ? » [Une.] « Et que doit-il arriver aux deux Pods blue ? » [Ils restent prêts, mais hors sélection.]
[1–3 min : lancer après accord.]
« Tapez bash release.sh green "$SESSION". Le script contrôle d'abord l'état blue et les UID. Il effectue une commande simulée directement sur le Pod green via son loopback, et vérifie HTTP200, le montant, la version, le message et l'instance. Regardez GREEN_PRETEST. Si cette vérification échoue, aucun patch ne doit partir. Ensuite il relit les objets et affiche le JSON Patch. Les opérations test vérifient l'UID du Service, sa resourceVersion et le selector attendu ; l'opération replace change uniquement /spec/selector. Si un test échoue, le patch est refusé. »
[3–5 min : lire endpoints et échantillons.]
« Le script attend que les EndpointSlices prêts correspondent au Pod green, puis envoie huit requêtes sur le Service. Comparez l'UID, la ClusterIP, les IP et la version des réponses. L'adresse du Service ne change pas ; la destination change. Si une requête atteint encore blue après le contrôle API ou échoue, cela apparaît dans les résultats. Ne réessayez pas pour effacer une erreur. »
« Si les huit réponses sont valides et green, nous avons observé la bascule pour ces requêtes, pas prouvé un service sans coupure. Nous allons ensuite sélectionner les deux couleurs. »

## S146 — 15:40–15:45
[0–1 min : montrer branches, demander prédiction.]
« Pour faire notre démonstration canary, nous retirons la condition de couleur du selector du Service, sans toucher aux selectors des Deployments. Nous gardons le label commun. Combien d'endpoints prêts devons-nous obtenir ? » [Trois.] « Quelle proportion de Pods correspond à green ? » [Un tiers.] « Est-ce la proportion garantie des demandes ? » [Non.]
[1–3 min : commande et observations.]
« Lancez bash release.sh canary "$SESSION", après contrôle et accord. Le script vérifie le Service green actuel puis affiche le patch du selector commun. Il attend les trois endpoints avec leurs vrais UID/IP, et envoie trente requêtes séquentielles, une connexion courte par requête, pause de 0,2 seconde après chaque réponse, sans retry. Notez le statut HTTP, la version, l'instance, le temps et l'erreur éventuelle. »
[3–5 min : lire compte par version.]
« SAMPLES contient les nombres effectivement observés. Si nous avons vu les deux versions avec des réponses correctes, nous avons une preuve limitée de coexistence dans cette fenêtre. Calculez la proportion observée de réponses green parmi les réponses valides, mais gardez aussi le nombre total et les erreurs. Si CANARY_PARTIAL apparaît, une seule version a été observée ; même si le code de sortie est zéro, le résultat de distribution est partiel. Si le script échoue, gardez les sorties et appelez-moi. Ne modifiez pas le nombre de Pods pour obtenir un ratio plus joli. »
« Nous avons terminé l'observation. Il reste à revenir à blue et retirer notre couloir temporaire. »

## S147 — 15:45–15:50
[0–2 min : retour blue après contrôle et accord.]
« Tapez bash release.sh blue "$SESSION". Ce mode attend le selector commun, puis remet la condition blue. Il doit retrouver les deux endpoints blue et vérifier huit réponses 1.0. Nous n'avons jamais modifié le Service commandes de notre application. Comparez l'UID et la ClusterIP du Service de test, puis les réponses. »
[2–4 min : cleanup nominal uniquement si les objets ont été identifiés et les étapes conformes.]
« Si le retour est confirmé, et seulement avec mon accord, lancez bash release.sh cleanup "$SESSION". Le script vérifie de nouveau le Service et les Deployments du TP et vous demande la phrase SUPPRIMER RELEASE TP. Il supprime uniquement release-commandes, release-green et release-blue, avec leurs dépendants. Les vérifications avant suppression sont successives : notre VM doit rester exclusive, sans autre acteur qui modifie les objets. S'il s'arrête, n'enchaînez pas d'autres suppressions. »
[Montrer le relevé final.]
« Il vérifie ensuite l'absence des ressources temporaires ciblées et compare le snapshot CloudShop de départ avec celui d'arrivée. La garde de configuration et le test métier initial doivent réussir : un Catalogue, trois Commandes 1.0, les deux Services, P01 quantité deux, cinquante euros et message original. Si un UID ou une IP de la base a changé, nous notons la dérive au lieu de déclarer la comparaison réussie. Gardez votre dossier SESSION et vos sorties. »
[4–5 min : transition.]
« Blue/green change la destination sélectionnée, canary ouvre plusieurs groupes, rolling update remplace des Pods. Nous avons travaillé à partir de commandes explicites. Dans la suite, nous étudierons une autre manière de gérer l'état souhaité : GitOps avec Argo CD. Nous conserverons le cluster et Fluentd, et nous vérifierons l'état avant toute nouvelle installation. Si le TP n'est pas terminé, nous ne supposons pas que la base est prête. »

[C04c — S144/S147] STOP si mktemp échoue. En fin de TP, conserver le chemin de session release dans une note et RELEASE_SESSION avant que GitOps n'utilise SESSION. « Notre ratio est celui de trente requêtes ; il ne configure pas un poids. Même si la commande se termine sans erreur, un résultat CANARY_PARTIAL reste une preuve incomplète. » Ne pas compter les Pods d'essai comme trafic utilisateur réel.
