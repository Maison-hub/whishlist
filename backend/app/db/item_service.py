from app.db import execute_query, execute_single, execute_insert

class ItemService:
    TABLE = 'items'
    
    @staticmethod
    def find_by_list(list_id):
        """Récupérer tout les items d'une liste"""
        sql = f"SELECT * FROM {ItemService.TABLE} WHERE list_id = %s"
        return execute_query(sql, (list_id,), fetch=True) or []

    @staticmethod
    def add(name, price, list_id, picture):
        """Ajoute un item à une liste"""
        sql = f"INSERT INTO {ItemService.TABLE} (name, price, list_id, picture) VALUES (%s, %s, %s, %s)"
        item_id = execute_insert(sql, (name, price, list_id, picture))
        sql_select = f"SELECT * FROM {ItemService.TABLE} WHERE id = %s"
        return execute_single(sql_select, (item_id,))

    @staticmethod
    def update(item_id, name=None, price=None, picture=None):
        """Modifie un item (nom, prix ou image)"""
        updates = []
        params = []
        if name:
            updates.append("name = %s")
            params.append(name)
        if price is not None:
            updates.append("price = %s")
            params.append(price)
        if picture:
            updates.append("name = %s")
            params.append(picture)
        
        if not updates: 
            return
        
        params.append(item_id)
        sql = f"UPDATE {ItemService.TABLE} SET {', '.join(updates)} WHERE id = %s"
        execute_query(sql, tuple(params))

    @staticmethod
    def delete(item_id):
        """Supprime un item de la liste"""
        sql = f"DELETE FROM {ItemService.TABLE} WHERE id = %s"
        return execute_query(sql, (item_id,))
    
    @staticmethod
    def get_items_as_owner(list_id):
        """Le propriétaire voit ses cadeaux mais ne sait pas s'ils sont pris"""
        sql = f"""
            SELECT id, list_id, price, picture, 0 as is_booked 
            FROM items 
            WHERE list_id = %s
        """
        return execute_query(sql, (list_id,))
    
    @staticmethod
    def get_items_as_guest(list_id):
        """Les invités voient qui a pris le cadeau"""
        sql = f"""
            SELECT id, list_id, price, picture, is_booked, booked_by_user_id 
            FROM items 
            WHERE list_id = %s
        """
        return execute_query(sql, (list_id,))
    
    @staticmethod
    def toggle_book_item(item_id, user_id):
        """Un invité coche ou décoche un cadeau"""
        sql = "UPDATE items SET is_booked = 1, booked_by_user_id = %s WHERE id = %s"
        return execute_query(sql, (user_id, item_id))