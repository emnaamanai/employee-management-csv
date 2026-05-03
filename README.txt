projet : Analyse et traitement des données CSV
Auteur: Emna Manai L1CS1
les fichiers:
projet_csv.py : script principal contenant tout le code
README.txt : Guide d’utilisation et liste de fonctionnalités
employes.csv : fichier de données initial,
report.txt:rapport statistique (créé automatiquement)
high_salary.csv:exportation des hauts salaires (créé automatiquement)
users.csv:fichier des utilisateurs (créé automatiquement)
audit.log:journal des connexions (créé automatiquement)
Comment lancer le programme:
1. Ouvrir projet_csv.py dans un éditeur Python(Thonny, VS Code, IDLE...)
2. Entrer le username et password (par défaut: admin / 1234)
3. Si les identifiants sont corrects, le programme se lance et vous pouvez gérer les employés
4. Si les identifiants sont incorrects 3 fois, le compte est verrouillé et le programme s'arrête
Fonctionnalités:
- charger() : charge le fichier employes.csv et affiche les statistiques (nombre d'employés, salaire min/max/moyen)
- creer(): ajouter un nouvel employé avec validation des données
- lire(id): rechercher et afficher un employé par son ID
- maj(id): modifier les informations d'un employé par son ID
- supp(id): supprimer un employé par son ID avec confirmation
- filtred(dep): afficher tous les employés d'un département donné
- filtres(mn,mx): afficher les employés dont le salaire est entre mn et mx
- trisal(): trier les employés par salaire (croissant ou décroissant)
- tridep(): trier les employés par département (croissant ou décroissant)
- expo(): exporter les employés avec salaire > 4000 dans high_salary.csv
- rap(): générer un rapport statistique par département dans report.txt
- auth(: authentification avec 3 tentatives maximum avant verrouillage
- valid():valider les données avant ajout (ID unique, salaire positif)
- doublons(): détecter et supprimer les employés en double