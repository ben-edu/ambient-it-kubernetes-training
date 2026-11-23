> **ARCHIVÉ / NON RETENU — 23/11/2026.** Cette démo Python a été refusée pour le premier sujet : trop de code et de concepts avant la première notion. **Ne pas la distribuer ni l'exécuter en classe.** Le scénario actuel est [une introduction familière sans code](../01_MONOLITHE_MICROSERVICES.md). Conserver ce fichier uniquement comme historique expérimental.

# Mini-démo guidée — Monolithique versus microservices

**Usage pédagogique J1-AM-02 09:15–09:40 (temps prévisionnel).** Source officielle : annexe Kubernetes Ambient IT (08/09/2026), J1-01. Support de l'exercice : [script du formateur](../01_MONOLITHE_MICROSERVICES.md).

Le fichier `demo.py` simule une application de réservation sous deux architectures. C'est une **activité accompagnée** : le formateur montre la commande et les stagiaires la reproduisent immédiatement, puis ils analysent ensemble les résultats. Aucun code Python à écrire.

## Prérequis

Machine Linux, `python3` préinstallé, script `demo.py` fourni dans le support pédagogique. Aucun accès Internet pendant le TP, ni dépendance Python externe, ni Docker ni Kubernetes. Le service écoute **uniquement sur localhost** (127.0.0.1, ports 18080, 18081, 18082).

Le dépôt privé du formateur n'est **pas accessible implicitement aux stagiaires** : leur fournir les fichiers via un support distribué/ZIP avant la session.

## Ensemble au terminal — ordres à reproduire

```bash
python3 demo.py start-monolith
python3 demo.py observe-monolith

python3 demo.py start-microservices
python3 demo.py observe-microservices

python3 demo.py stop-catalogue
python3 demo.py observe-microservices

python3 demo.py cleanup
```

**Résultat central** : après l'arrêt de Catalogue, son adresse ne répond plus ; le processus Réservations reste vivant (`/health` = HTTP 200) mais l'opération qui dépend du Catalogue renvoie HTTP 503. Ainsi, des processus séparés ne signifient pas absence de dépendances.

Les codes de statut sont expliqués au fur et à mesure ; l'objectif n'est **pas** de faire un cours HTTP complet. Les PID et le port affichés varient selon la machine.

### Dépannage
- `python3: command not found` : prérequis manquant ; à installer **avant** la classe ou proposer la démonstration par écran partagé.
- `Address already in use` : ports locaux 18080–18082 pris ; arrêter le processus préexistant ou utiliser une VM de secours. Pas de suppression de processus inconnus.
- Redémarrage de séance : `python3 demo.py cleanup` puis reprendre la première commande.
- Le script écrit seulement des PID/journaux dans le répertoire temporaire `ambient-microservices-<uid>` et lance trois processus Python locaux ; il ne modifie pas Docker/Kubernetes.

## Vérification

La première version de ce scénario a été testée dans un conteneur d'exécution isolé de l'assistant, **pas sur ENV-01**, et **sans mesurer les minutes**. Voir [journal du test local](../../../tests/DEMO_ARCHITECTURE_LOCAL_2026-11-23.md).

La preuve définitive pour la classe nécessitera un replay sur ENV-01, les contraintes des VM stagiaires et une répétition chronométrée.
