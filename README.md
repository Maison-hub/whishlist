# 🎄 Bienvenue dans le readme du projet Wishlist

Bienvenue dans le projet Wishlist ! Ce projet a pour but de permettre aux utilisateurs de créer et de gérer des listes de souhaits pour diverses occasions, telles que les anniversaires, les fêtes ou les événements spéciaux.

# 🎥 Démo

https://github.com/user-attachments/assets/3a46052d-5180-4223-bdc0-52e271fa4699

# Installation de l'environnement et lancer l'application

- Pré-requis (docker)

Lancer l’environnement :

```bash
docker compose up -d
```

## 🗄️ Initialiser et remplir la base de données

Avant tout, assurez-vous que vos conteneurs tournent grâce à Docker.  
C’est Docker qui héberge la base de données et c’est **dans le conteneur backend** que les scripts seront éxécutés.


### 🧰 Où sont les scripts ?

Les scripts utiles sont dans :
```bash
backend/scripts/
│── init_db.py   # Crée les tables
└── seed_db.py   # Remplit avec des données de test
```

### 1️⃣ Initialiser/Réinitialiser la base : construire les fondations 🧱

Pour créer toutes les tables (users, lists, items, share…), ou pour refresh la base exécute :

```bash
docker compose exec backend python scripts/init_db.py
```

### 2️⃣ Seed la base : ajouter des données à la base 🏘️
Une base vide, ça manque de vie.
Exécutez-le comme ceci :
```bash
docker compose exec backend python scripts/seed_db.py
``` 
En quelques instants → la base est pleine et prête pour les tests.

### 3️⃣ Accès au site, PhpMyAdmin et Back

Allez sur un navigateur et tapez les adresses suivantes afin d'accéder aux différents services : 

- Accès au site : http://localhost:5173/ 
- Accès à PhpMyAdmin : http://localhost:8080/ (id = root et mdp = root)
- Accès au Back : http://localhost:5001/

# Documentation du modèle de données

## 1️⃣ Diagramme Entité / Relation (E/R)

![Diagramme E/R](Diagramme_E-R.png)

**Relations clés :**
- Un **User** peut posséder aucune ou plusieurs **List** (0,n)
- Une **List** est associée à un et un seul **User** (1,1)
- Une **List** peut contenir aucun ou plusieurs **Item** (0,n)
- Un **Item** est associé à une et une seule **List** (1,1)
- Une **List** peut être partagée par un **User** via **Share** (n,n)
- Un **User** peut partager aucune ou plusieurs **List** via **Share** (n,n)

---

## 2️⃣ Schéma relationnel normalisé (3NF)

![Schéma relationnel](Schema_Relationnel.png)

Le schéma respecte la **troisième forme normale (3NF)** :
- Pas de redondance inutile
- Dépendances fonctionnelles correctes
- Données atomiques


# Description du fonctionnement

### 1️⃣ Principales fonctionnalités disponibles

- La création d'une (ou plusieurs) liste(s) 
- Ajouter des items dans les listes avec une image, un prix, une description, et un nom 
- Partager la liste à d'autres utilisateurs afin qu'ils puissent voir le contenu

### 2️⃣ Schéma général du code

Le projet est organisé en **frontend** et **backend** séparés, chacun dans son conteneur Docker.
- **Frontend** : interface utilisateur développée avec Vue.js
- **Backend** : API Flask exposant les fonctionnalités et gérant la base de données

Cette séparation permet de **mieux isoler les services**, faciliter le développement et le déploiement, et rendre le projet **scalable**.

---

### 3️⃣ Choix technique

- **Docker** :  
  Nous avons choisi Docker pour isoler le frontend, le backend et la base de données.  
  Avantages :
    - Facilité de déploiement sur n’importe quelle machine
    - Isolation des environnements et dépendances

- **CI/CD et bonnes pratiques Git** :
    - Toutes les fonctionnalités sont développées via des **pull requests** propres et révisées
    - **Pipelines CI** automatisent les tests et la vérification du code à chaque push
    - Cela assure un code **stable**, **propre**, et facilite la collaboration


### 4️⃣ Pistes d'améliorations éventuelles

- Gestion des images (ne pas utiliser des liens)
- Système de messagerie en temps réel (websocket)
- Proposition d'item à ajouter dans une liste avec l'IA
- Réglages plus fins des droits sur les listes
- Amélioration du formatage de la sortie PDF

