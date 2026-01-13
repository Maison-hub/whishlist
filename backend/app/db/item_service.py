from app.db import execute_query, execute_single, execute_insert

class ItemService:
    TABLE = 'items'
    
    @staticmethod
    def find_by_list(list_id):
        """Récupérer tout les items d'une liste"""
        sql = f"SELECT * FROM {ItemService.TABLE} WHERE list_id = %s"
        return execute_query(sql, (list_id,), fetch=True) or []

    @staticmethod
    def add(list_id, name, price=None, picture=None, description=None, is_done=False):
        """Ajoute un item à une liste (seul name est obligatoire)"""
        fields = ['list_id', 'name']
        values = [list_id, name]
        
        if price is not None:
            fields.append('price')
            values.append(price)
        if picture is not None:
            fields.append('picture')
            values.append(picture)
        if description is not None:
            fields.append('description')
            values.append(description)
        if is_done is not None:
            fields.append('is_done')
            values.append(is_done)
        
        placeholders = ', '.join(['%s'] * len(values))
        sql = f"INSERT INTO {ItemService.TABLE} ({', '.join(fields)}) VALUES ({placeholders})"
        item_id = execute_insert(sql, tuple(values))
        sql_select = f"SELECT * FROM {ItemService.TABLE} WHERE id = %s"
        return execute_single(sql_select, (item_id,))

    @staticmethod
    def update(item_id, name=None, price=None, picture=None, description=None, is_done=None, done_description=None, done_user_id=None):
        """Modifie un item (nom, prix, image, description ou statut)"""
        updates = []
        params = []
        if name:
            updates.append("name = %s")
            params.append(name)
        if price is not None:
            updates.append("price = %s")
            params.append(price)
        if picture:
            updates.append("picture = %s")
            params.append(picture)
        if description is not None:
            updates.append("description = %s")
            params.append(description)
        if is_done is not None:
            updates.append("is_done = %s")
            params.append(is_done)
        if done_description is not None:
            updates.append("done_description = %s")
            params.append(done_description)
        if done_user_id is not None:
            updates.append("done_user_id = %s")
            params.append(done_user_id)
        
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
    def find_by_id(item_id):
        """Récupérer un item par son ID"""
        sql = f"SELECT * FROM {ItemService.TABLE} WHERE id = %s"
        return execute_single(sql, (item_id,))
    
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