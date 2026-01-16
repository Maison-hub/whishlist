from app.db import execute_query, execute_single, execute_insert
import uuid

class ListService:
    """Lists data access layer"""
    
    TABLE = 'lists'
    
    @staticmethod
    def find_all_by_user(user_id):
        """Récupère toutes les listes d'un utilisateur"""
        sql = f"SELECT * FROM {ListService.TABLE} WHERE user_id = %s"
        return execute_query(sql, (user_id,), fetch=True) or []
    
    @staticmethod
    def find_by_id(list_id):
        """Récupère une liste spécifique"""
        sql = f"SELECT * FROM {ListService.TABLE} WHERE id = %s"
        return execute_single(sql, (list_id,))
    
    @staticmethod
    def create(name, user_id, picture=None):
        """Crée une nouvelle liste de souhaits"""
        list_id = str(uuid.uuid4())
        sql = f"INSERT INTO {ListService.TABLE} (id, name, user_id, picture) VALUES (%s, %s, %s, %s)"
        execute_query(sql, (list_id, name, user_id, picture))
        return ListService.find_by_id(list_id)

    # update
    @staticmethod
    def update_list(user_id, list_id, title, picture=None):
        """Met à jour le titre d'une liste"""
        sql = f"UPDATE {ListService.TABLE} SET name = %s, picture = %s WHERE id = %s AND user_id = %s"
        execute_query(sql, (title, picture, list_id, user_id))
        return ListService.find_by_id(list_id)

    @staticmethod
    def delete(list_id):
        """Supprime une liste"""
        sql = f"DELETE FROM {ListService.TABLE} WHERE id = %s"
        return execute_query(sql, (list_id,))