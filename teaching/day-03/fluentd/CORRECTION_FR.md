# Correction privée — J3-PM-01
[DRAFT] Attendus, non constatés dans le parcours actuel.
S207 : DS sur chaque node éligible, receiver Deployment1 et Service interne TCP24224 ; déploiement J2 déjà effectué, pas deuxième pile. S208 : stdout/CRI, tail, source_path avec UID, pos_file emptyDir, forward, stdout, scope cloudshop seul. S209 : buffer mémoire limité et drop_oldest_chunk, rotation et perte possibles ; aucun TLS/auth ni stockage durable.
| Phase | Critères |
|---|---|
| Plan | J2/DB/anciens fichiers et 5 couples conformes, source CRI, quatre Pods logging, UID exacts relevés, 1–2 cibles et marqueurs distincts, pas baseline remplacée |
| Config | CM égale manifeste J2, DS3, receiver1, ClusterIP24224 ; lecture seulement |
| Emit | confirmation et attempt.json avant GET, chaque HTTP_SOURCE 404, emitted.json uniquement si toutes réponses |
| Collect | une ligne source par marqueur, UTC normalisé, 7 champs exacts et durée valide ; CRI stdout F et UID source_path + contenu/temps identiques, copies comptées dans fenêtre, result.json |
| Qualifier | deux nodes distincts prouvés DISTRIBUTED_LOGS_MATCH ; un LOCAL_LOG_ONLY_PARTIAL ; zéro NO_MATCH_IN_WINDOW. Erreur API/état STOP. Ni loss prouvée, ni exactement-une-fois, ni temps transport, ni trace |
| Final | J2/DB et stockage conformes, identités Fluentd/source inchangées ; J3_PM01_RETAINED avec verdict enregistré, ne signifie pas nouvelle preuve ou réussite distribuée si partial |
## Diagnostic
Garde KO : STOP, lire UID et état, préserver données. Si CRI absent, vérifier pod/node/path/mount et droits avec formateur, aucun changement aveugle. HTTP inattendu ou timeout : garder attempt et sortie, pas second GET. Si preuve absente : vérifier fenêtre/rotation/horodatage/format, source et receiver, logs collectors limités et redaction si besoin, config/buffer/connexion ; aucune relance de l'émission. Si délai insuffisant, noter PARTIEL/NON OBSERVÉ et utiliser preuve historique ADV04a clairement séparée (scope cloudshop-gitops, deux agents, deux événements 404 réellement reçus, pas test actuel). Pas de nettoyage. 

[C04d] LSESSION réelle créée et conservée, aucun nouveau baseline. HostPath root readOnly et globs ≠ isolation ; fiche réseau C04c applicable. NO_MATCH_IN_WINDOW n'établit pas perte. Verdict PARTIAL distinct de structure conforme ; poursuite avec accord, jamais nouveau PASS. Structure KO bloque chaîne suivante.
