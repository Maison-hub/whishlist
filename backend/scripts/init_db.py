import mysql.connector

db = mysql.connector.connect(
    host="db",
    user="root",
    password="root"
)

cursor = db.cursor()

cursor.execute("DROP DATABASE IF EXISTS wishlist;")

# Création de la base si elle n'existe pas
cursor.execute("CREATE DATABASE wishlist;")
cursor.execute("USE wishlist;")

# -------------------------
# Table users
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(150) NOT NULL UNIQUE,
    email VARCHAR(255),
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    picture VARCHAR(255)
);
""")

# -------------------------
# Table lists
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS lists (
    id CHAR(36) NOT NULL PRIMARY KEY,
    user_id INT NOT NULL,
    name VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
""")

# -------------------------
# Table items
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    list_id CHAR(36) NOT NULL,
    price VARCHAR(255),
    picture VARCHAR(255),
    description TEXT,
    is_done BOOLEAN DEFAULT FALSE,
    done_description TEXT,
    done_user_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (list_id) REFERENCES lists(id) ON DELETE CASCADE,
    FOREIGN KEY (done_user_id) REFERENCES users(id) ON DELETE SET NULL
);
""")

# -------------------------
# Table share
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS share (
    id INT AUTO_INCREMENT PRIMARY KEY,
    list_id CHAR(36) NOT NULL,
    user_id INT NOT NULL,
    shared_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (list_id) REFERENCES lists(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
""")

db.commit()
cursor.close()
db.close()

print("DB SUCCESS ✅")