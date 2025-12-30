from app.db import execute_query, execute_single, execute_insert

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
    def create(name, user_id):
        """Crée une nouvelle liste de souhaits"""
        sql = f"INSERT INTO {ListService.TABLE} (name, user_id) VALUES (%s, %s)"
        list_id = execute_insert(sql, (name, user_id))
        return ListService.find_by_id(list_id)

    @staticmethod
    def delete(list_id):
        """Supprime une liste"""
        sql = f"DELETE FROM {ListService.TABLE} WHERE id = %s"
        return execute_query(sql, (list_id,))