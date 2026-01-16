import mysql.connector
import os

db = mysql.connector.connect(
    host="db",
    user="root",
    password="root"
)

cursor = db.cursor()

cursor.execute("DROP DATABASE IF EXISTS wishlist;")

script_dir = os.path.dirname(os.path.abspath(__file__))
sql_file_path = os.path.join(script_dir, './init/init.sql')

try:
    with open(sql_file_path, 'r') as sql_file:
        sql_script = sql_file.read()
    
    for statement in sql_script.split(';'):
        statement = statement.strip()
        if statement:
            cursor.execute(statement)
    
    db.commit()
    print("DB SUCCESS ✅")
except FileNotFoundError:
    print(f"❌ Fichier SQL non trouvé : {sql_file_path}")
except Exception as e:
    print(f"❌ Erreur : {e}")
finally:
    cursor.close()
    db.close()