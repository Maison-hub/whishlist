# 🎄 Bienvenu dans le readme du projet Wishlist

Bienvenue dans le projet Wishlist ! Ce projet a pour but de permettre aux utilisateurs de créer et de gérer des listes de souhaits pour diverses occasions, telles que les anniversaires, les fêtes ou les événements spéciaux.


--
# Installation de l'environnement et lancer l'application

- Pré-requis (docker)
- Commandes pour installer docker : 
    1) Mettre à jour votre système : 
        ```bash
        sudo apt upgrade
        ```
    2) Installer les paquets pré-requis : 
        ```bash
        sudo apt-get install  curl apt-transport-https ca-certificates software-properties-common
        ```
    3) Ajouter les dêpots Docker : 
        ```bash
        curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo apt-key add -
        sudo add-apt-repository "deb [arch=amd64] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable"
        sudo apt update
        ```
    4) Installer Docker : 
        ```bash
        sudo apt install docker-ce
        ```
    5) Vérifier le status du Docker : 
        ```bash
        sudo systemctl status docker
        ```
    6) Tester que Docker fonctionne : 
        ```bash
        sudo docker run hello-world
        ```


## 🗄️ Initialiser et remplir la base de données

Avant tout, assure-toi que tes conteneurs tournent grâce à Docker.  
C’est Docker qui héberge la base de données et c’est **dans le conteneur backend** que tu exécuteras les scripts.

Lance l’environnement :

```bash
docker compose up -d
```

### 🧰 Où sont les scripts ?

Les scripts utiles sont dans :
```bash
backend/scripts/
│── init_db.py   # crée les tables
└── seed_db.py   # remplit avec des données de test
```

### 1️⃣ Initialiser/Réinitialiser la base : construire les fondations 🧱

Pour créer toutes les tables (users, lists, items, share…), exécute :

```bash
docker compose exec backend python scripts/init_db.py
```

### 2️⃣ Seed la base : ajouter des données à la base 🏘️
Une base vide, ça manque de vie.
Exécute-le comme ceci :
```bash
docker compose exec backend python scripts/seed_db.py
``` 
En quelques instants → la base est pleine et prête pour les tests.

### 3️⃣ Accès au site, PhpMyAdmin et Back

Rends-toi sur ton navigateur et tape les adresses suivantes afin d'accéder aux différents services : 

- Accès au site : http://localhost:5173/ 
- Accès à PhpMyAdmin : http://localhost:8080/ (id = root et mdp = root)
- Accès au Back : http://localhost:5001/

# Documentation du modèle de données



# Description du fonctionnement

### 1️⃣ Principales fonctionnalités disponibles

- La création d'une (ou plusieurs) liste(s) 
- Ajouter des items dans les listes avec une image, un prix, une description, et un nom 
- Partager la liste à d'autres utilisateurs afin qu'ils puissent voir le contenu

### 2️⃣ Schéma général du code



### 3️⃣ Choix technique

On a utiliser docker pour pouvoir avoir 2 conteners différents le baack et le front

### 4️⃣ Pistes d'améliorations éventuelles

- Gestion des images (ne pas utiliser des liens)
- Système de messagerie en temps réel (websocket)
- Proposition d'item à ajouter dans une liste avec l'IA
- Réglages plus fins des droits sur les listes

