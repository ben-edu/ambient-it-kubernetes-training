# Télécharger et vérifier C03
[PREPARED] ZIP de répétition technique, pas pack final. Télécharger depuis le dépôt privé sur le poste formateur, **seulement** CloudShop-Lab-C03.zip, install_c03.py et SHA256SUMS ; ne pas partager le dépôt. 
SHA256 ZIP : b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa
SHA256 installateur : 6eaff1cbe2a8885ec0b6654688a7bd965924ae63d6f92e18202ef27661355005
Sur Linux, dans le dossier contenant ces trois fichiers : 
```bash
sha256sum -c SHA256SUMS
python3 install_c03.py verify CloudShop-Lab-C03.zip b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa
```
Sur Windows PowerShell, vérifier les deux hashes avec Get-FileHash -Algorithm SHA256 et comparer au fichier de référence avant de lancer `py -3 install_c03.py verify CloudShop-Lab-C03.zip b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa` si Python disponible. 
Sur VM ENV03 **uniquement après snapshot/restauration confirmé et autorisation**, transférer ZIP et script via canal DaaS approuvé, hors cloudshop-lab ; pas de clone, token ou clé privée. Session non root groupe Docker, pas de KUBECONFIG hérité :
```bash
python3 install_c03.py plan CloudShop-Lab-C03.zip b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa
```
Attendu PACK_VERIFIED 119, INITIAL_PACK_MATCH=27, CACHE_IMAGES_MATCH=19. En cas d'écart STOP. Si plan conforme et autorisation explicite, commande suivante (NE PAS EXÉCUTER aujourd'hui) :
```bash
python3 install_c03.py install CloudShop-Lab-C03.zip b90edf1cca1dd764aeb34c37b0b3ffcd4e049ea493996451f28965f81ead41fa
```
Saisir INSTALLER C03 après validation. Attendu C03_FILES_INSTALLED 130, original conservé à côté. Aucun package, cluster, image ou registre modifié. Puis préparer registry par VM selon README du lab, et suivre TP ; pas de mise à jour cache/lock. Avant mutation future, snapshot fournisseur et preuve de retour ; backup local n'est pas snapshot. Ne pas relancer après erreur.
