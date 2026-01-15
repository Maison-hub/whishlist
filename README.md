# 🎄 Bienvenu dans le readme du projet Wishlist

Bienvenue dans le projet Wishlist ! Ce projet a pour but de permettre aux utilisateurs de créer et de gérer des listes de souhaits pour diverses occasions, telles que les anniversaires, les fêtes ou les événements spéciaux.


--
# Contribuer

## Cloner le dépôt
Pour cloner le dépôt sur ta machine locale, utilise la commande suivante :

```bash
git clone git@gibson.telecomnancy.univ-lorraine.fr:projets/2526/web-fisa/grp3.git
```

## Récap pour contribuer avec git

### 1️⃣ Créer sa branche : ton île privée de code 🧘

Chaque fois que tu veux bosser sur une nouvelle fonctionnalité ou corriger un bug, tu ne touches pas directement 
à la branche principale (main ou master) ici c'est `main` et `test`. 
Tu crées ta propre branche, un peu comme une île privée où tu peux construire ce que tu veux sans déranger le reste du monde.
```bash
# D'abord, assure-toi d'être sur la branche principale
git checkout main

# Mets à jour ta branche principale avec la dernière version du dépôt
git pull origin main
# ça permet de s'assurer que tu partes de la version la plus récente du code

# Crée ta branche et passe dessus (remplace nom-de-ta-branche par un truc clair)
git checkout -b nom-de-ta-branche
# le -b vient de "branch", ça crée une nouvelle branche et te place dessus directement
# c'est un racourcis car sinon il faudrait faire deux commandes :
# git branch nom-de-ta-branche
# git checkout nom-de-ta-branche
# 😎
```
> 💡 Astuce : choisis un nom de branche clair, par exemple feature/login ou bugfix/navbar. Comme ça tout le monde sait ce que tu fais sans regarder ton code.

### 2️⃣ Ajouter et committer : ton journal de bord

Quand tu as fait des changements sur ton île, tu dois les enregistrer dans Git. C’est un peu comme écrire dans ton journal de bord : « Aujourd’hui j’ai ajouté un super bouton qui clignote ».

```bash
# Vérifie ce qui a changé
git status

# Ajoute tes fichiers modifiés pour le prochain commit
git add .

# Ou tu peux ajouter fichier par fichier :
# git add chemin/vers/fichier

# Crée un commit avec un message clair
git commit -m "Ajout du bouton magique sur la navbar"
```
> 💡 Astuce : le message du commit doit être clair et compréhensible. Pas « truc bidon », mais plutôt « correction de l’alignement du footer ».

### 3️⃣ Envoyer sa branche sur GitLab : la téléportation de ton île

Maintenant que ton code est prêt sur ton île locale, il faut le téléporter sur GitLab pour que tes coéquipiers puissent le voir.

```bash
git push origin nom-de-ta-branche
```
Si c’est la première fois que tu pousses cette branche, Git va créer la branche sur GitLab automatiquement.

### 4️⃣ Faire une PR (Merge Request sur GitLab) : la demande d’invasion pacifique

Faire une PR c'est comme dire: Hey regardez ce que j'ai construit c'est super non ? On peut l'ajouter à l'île principale maintenant ?
Sur GitLab, on appelle ça une Merge Request (MR) et sur GitHub une Pull Request (PR) mais c'est exactement la même chose.

Etapes:
1. Va sur la page du dépôt sur GitLab.
2. Clique sur Merge Requests → New Merge Request.
3. Choisis ta branche (source) et la branche principale (main ou test) comme cible.
4. Mets un titre clair et une petite description sympa.
5. Clique sur Create Merge Request.
6. Tes collègues peuvent maintenant relire ton code, faire des commentaires, et finalement fusionner.

### 5️⃣ Bonus : mettre à jour ta branche si le main avance trop vite
Si quelqu’un d’autre a déjà fusionné du code pendant que tu travaillais :
```bash
# Récupère les derniers changements
git fetch origin

# Rebase ta branche sur la dernière version de main
git rebase origin/main
```
C’est comme remettre ton île à jour avec les nouvelles constructions des autres avant de fusionner.
Et prie pour ne pas avoir de conflits ! 🙏

# 🗄️ Initialiser et remplir la base de données

Avant tout, assure-toi que tes conteneurs tournent grâce à Docker.  
C’est Docker qui héberge la base de données et c’est **dans le conteneur backend** que tu exécuteras les scripts.

Lance l’environnement :

```bash
docker compose up -d
```

## 🧰 Où sont les scripts ?

Les scripts utiles sont dans :
```bash
backend/scripts/
│── init_db.py   # crée les tables
└── seed_db.py   # remplit avec des données de test
```

##  1️⃣ Initialiser/Réinitialiser la base : construire les fondations 🧱

Pour créer toutes les tables (users, lists, items, share…), exécute :

```bash
docker compose exec backend python scripts/init_db.py
```

## 2️⃣ Seed la base : ajouter des données à la base 🏘️
Une base vide, ça manque de vie.
Exécute-le comme ceci :
```bash
docker compose exec backend python scripts/seed_db.py
``` 
En quelques instants → la base est pleine et prête pour les tests.

## 3️⃣ Accès au site, PhpMyAdmin et Back

Rends-toi sur ton navigateur et tape les adresses suivantes afin d'accéder aux différents services : 

- Accès au site : http://localhost:5173/ 
- Accès à PhpMyAdmin : http://localhost:8080/ (id = root et mdp = root)
- Accès au Back : http://localhost:5001/