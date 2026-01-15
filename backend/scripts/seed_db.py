import mysql.connector
from mysql.connector import Error
import uuid
from werkzeug.security import generate_password_hash

DB_HOST = "db"
DB_USER = "root"
DB_PASSWORD = "root"
DB_NAME = "wishlist"


def seed_database():

    try:
        db = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        cursor = db.cursor()

        # -----------------------------
        # USERS
        # -----------------------------
        users = [
            ("julio", "julio@example.com", generate_password_hash("abc"), "https://images.unsplash.com/photo-1497206365907-f5e630693df0?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8YW5pbWFsc3xlbnwwfDJ8MHx8fDA%3D"),
            ("antoine", "antoine@example.com", generate_password_hash("abc"), "https://images.unsplash.com/photo-1525382455947-f319bc05fb35?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8YW5pbWFsc3xlbnwwfDJ8MHx8fDA%3D"),
            ("joris", "joris@example.com", generate_password_hash("abc"), "https://images.unsplash.com/photo-1634311762173-3b84e4c87ac6?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mjh8fGFuaW1hbHN8ZW58MHwyfDB8fHww"),
            ("marc", "marc@example.com", generate_password_hash("abc"), "https://images.unsplash.com/photo-1670597757040-9702393f81dc?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NDR8fGFuaW1hbHN8ZW58MHwyfDB8fHww")
        ]

        cursor.executemany(
            "INSERT INTO users (username, email, password_hash, picture) VALUES (%s, %s, %s, %s)",
            users
        )
        db.commit()

        cursor.execute("SELECT id, username FROM users")
        user_rows = cursor.fetchall()
        user_map = {u[1]: u[0] for u in user_rows}

        # -----------------------------
        # LISTS
        # -----------------------------
        lists = []
        lists_uuid_map = {}
        list_pictures = "https://images.unsplash.com/photo-1529180979161-06b8b6d6f2be?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MTV8fGZhbWlsbHl8ZW58MHx8MHx8fDA%3D"

        for username in user_map:
            list_id = str(uuid.uuid4())
            lists_uuid_map[user_map[username]] = list_id
            lists.append((list_id, user_map[username], f"Liste de {username}", list_pictures))

        cursor.executemany(
            "INSERT INTO lists (id, user_id, name, picture) VALUES (%s, %s, %s, %s)",
            lists
        )
        db.commit()

        # -----------------------------
        # ITEMS
        # -----------------------------

        items_by_user = {
            "julio": [
                {"name": "iPhone 17 Pro", "price": 1329, "picture": "https://proxymedia.woopic.com/api/v1/images/1618%2Fedithor%2Fterminaux%2FiPhone_17_Pro_Cosmic_Orange_PDP_Image_Position_1__WWEN_68c2cfbe4d08056e6ad9381d.jpg"},
                {"name": "Switch 2", "price": 419, "picture": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQyqWEuzr4sw5NAN1gqZdjgDuU5VyKG6nIFhw&s"},
                {"name": "MacBook Air M4", "price": 1349, "picture": "https://merchandising-assets.bestbuy.ca/bltc8653f66842bff7f/blt472f4f2192e2033a/67c8e132c4605af62f440e0f/computing-20250305-feature-fg-mac-book-air-m4-carousel-xs.png?width=150p&quality=80&auto=webp"},
                {"name": "Casque Sony XM5", "price": 279, "picture": "https://media.ldlc.com/r1600/ld/products/00/06/00/23/LD0006002386.jpg"},
                {"name": "Apple Watch Série 11", "price": 459, "picture": "https://media.ldlc.com/r1600/ld/products/00/06/27/58/LD0006275829_0006275845.jpg"},
                {"name": "GoPro Hero 13", "price": 299, "picture": "https://m.media-amazon.com/images/I/615eTO83jLL.jpg"},
            ],
            "antoine": [
                {"name": "Machine espresso Delonghi", "price": 299, "picture": "https://m.media-amazon.com/images/I/51+RciUs53L.jpg"},
                {"name": "Moulin à café Timemore C3", "price": 89, "picture": "https://m.media-amazon.com/images/I/81xXG8J8aBL.jpg"},
                {"name": "Café Colombie spécialité 1kg", "price": 59, "picture": "https://cdn-managed.sensaterra.com/Pictures/a88297f4-38a0-40ab-5450-08dd5fe31246/regular?itemCount=2"},
                {"name": "Balance barista numérique", "price": 26, "picture": "https://www.cafebarista.fr/image/cache/catalog/scale2/digitalna-vaha-scale2-4-500x500.jpg"},
                {"name": "Bouilloire gooseneck électrique", "price": 229, "picture": "https://www.cafebarista.fr/image/cache/catalog/fellow/fellow-stagg-ekg-stoneblue-500x500.jpg"},
                {"name": "Tasses double paroi (x2)", "price": 11, "picture": "https://www.waterconcept.fr/11824-thickbox_default/tasses-cafe-cappuccino-verre-double-paroi-filter-logic-cfl-660b.jpg"},
            ],
            "joris": [
                {"name": "Whisky Yamazaki 12 ans", "price": 159, "picture": "https://whiskylodge.com/375-medium_default/yamazaki-12-ans-.jpg"},
                {"name": "Champagne Dom Pérignon", "price": 229, "picture": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTZRwqP_1RihDvv5hWpYYKIRcsmSrUl0cJGDQ&s"},
                {"name": "Rhum Diplomatico Reserva", "price": 45, "picture": "https://whiskyparis.com/cdn/shop/files/rm0480-diplomatico-reserva-exclusiva-1.jpg?v=1725373796"},
                {"name": "Vodka Belvedere", "price": 42, "picture": "https://drugstore48.fr/wp-content/uploads/2024/11/belvedere-vodka-original.jpeg"},
                {"name": "Bière IPA (pack 6)", "price": 6, "picture": "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:ANd9GcTxV1eD1C-DYM2VBFeFk9QjKUBQx7aEmsEnJsKHdWA2OdMQkgRAOdPlpi6GKEmn5dRLrTIFIyPxZwh1X4lqiylV41UhR-2UfnW0bS6psino_35xoUQzB1sNp-_jdJDUjBpsWkSL_G8&usqp=CAc"},
                {"name": "Vin rouge Saint‑Émilion", "price": 45, "picture": "https://www.lalandemoreau.com/2266/saint-emilion-aoc-2020-personnalise.jpg"},
            ],
            "marc": [
                {"name": "Tapis de sport C1", "price": 149, "picture": "https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcTr5C_1DERTlXn_3rnzPlA_5XndBZx3HuSAjSPg2Gfsf2dsOlF55SCNvSo6EwrccuGN2OjENYa8lk5rauC5fMQ0umEX3GY7cQHnZOTq1jj6pn3KSHkmbd3njjzD8mnQaoWXlvJb6Q&usqp=CAc"},
                {"name": "Haltères ajustables", "price": 199, "picture": "https://encrypted-tbn0.gstatic.com/shopping?q=tbn:ANd9GcRDTGxBYC1hh117b9exjpUyqUajs7SOBk1eEnB-Srx2p202qZ4stTYDW3s-w62wTLmh_4bqc2Hq8ps1tm87SOD-q1Oi1D-AjrMgbC4OD1K_ubTzc1kxvo0jqR21MzFQmTey32UCHg&usqp=CAc"},
                {"name": "Chaussures running Nike", "price": 149, "picture": "https://encrypted-tbn0.gstatic.com/shopping?q=tbn:ANd9GcS3Dg8lRgLgEPtwz7T9ws6uuezU4bdrc5sex7dZy5jP3zSbUA4vNao1eiaEiAQMkZ-_eVy0ICyoHmQKHwkWQ2xRfcqPfYqHTAtCm-1AE9cQ1S0EyGZ2dm5BwsdcJgdPG8G4_8fV0pq4&usqp=CAc"},
                {"name": "Rouleau de massage", "price": 19, "picture": "https://www.fitnessboutique.fr/cdn/shop/files/sve2515_principale_f.jpg?v=1734612974&width=1000"},
                {"name": "Corde à sauter pro", "price": 29, "picture": "https://www.payanconception.fr/179-tm_thickbox_default/corde-ajustable-professionnelle.jpg"},
                {"name": "Montre sport Garmin", "price": 149, "picture": "https://m.media-amazon.com/images/I/61eTqEILa9L._AC_UF1000,1000_QL80_.jpg"},
            ]
        }

        item_entries = []

        for username, items in items_by_user.items():
            list_id = lists_uuid_map[user_map[username]]
            for item in items:
                item_entries.append((
                    item["name"],
                    list_id,
                    f"{item['name']} — idée pour {username.capitalize()}",
                    item["price"],
                    item["picture"]
                ))

        cursor.executemany(
            "INSERT INTO items (name, list_id, description, price, picture) VALUES (%s, %s, %s, %s, %s)",
            item_entries
        )
        db.commit()

        # -----------------------------
        # SHARES
        # -----------------------------
        share_entries = []
        all_user_ids = list(user_map.values())

        for username, owner_id in user_map.items():
            list_id = lists_uuid_map[owner_id]
            for uid in all_user_ids:
                if uid != owner_id:
                    share_entries.append((list_id, uid))

        cursor.executemany(
            "INSERT INTO share (list_id, user_id) VALUES (%s, %s)",
            share_entries
        )
        db.commit()

        print("SEED SUCCESS ✅")

    except Error as e:
        print(f"Erreur : {e}")

    finally:
        if db.is_connected():
            cursor.close()
            db.close()


if __name__ == "__main__":
    seed_database()