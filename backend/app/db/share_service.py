from app.db import execute_query, execute_insert

class ShareService:
    TABLE = 'share'
    
    @staticmethod
    def add_share(list_id, user_id):
        """Partager une liste avec un utilisateur"""
        # Vérifier si le partage existe déjà
        sql_check = f"SELECT * FROM {ShareService.TABLE} WHERE list_id = %s AND user_id = %s"
        existing = execute_query(sql_check, (list_id, user_id), fetch=True)
        
        if existing:
            return None  # Partage déjà existant
        
        sql = f"INSERT INTO {ShareService.TABLE} (list_id, user_id) VALUES (%s, %s)"
        share_id = execute_insert(sql, (list_id, user_id))
        return {'id': share_id, 'list_id': list_id, 'user_id': user_id}
    
    @staticmethod
    def remove_share(list_id, user_id):
        """Retirer le partage d'une liste pour un utilisateur"""
        sql = f"DELETE FROM {ShareService.TABLE} WHERE list_id = %s AND user_id = %s"
        return execute_query(sql, (list_id, user_id))
    
    @staticmethod
    def get_shared_users(list_id):
        """Récupérer tous les utilisateurs avec qui la liste est partagée"""
        sql = f"""
            SELECT u.id, u.username, u.email, s.shared_at 
            FROM {ShareService.TABLE} s
            JOIN users u ON s.user_id = u.id
            WHERE s.list_id = %s
        """
        return execute_query(sql, (list_id,), fetch=True) or []
    
    @staticmethod
    def is_list_shared_with_user(list_id, user_id):
        """Vérifier si une liste est partagée avec un utilisateur"""
        sql = f"SELECT * FROM {ShareService.TABLE} WHERE list_id = %s AND user_id = %s"
        result = execute_query(sql, (list_id, user_id), fetch=True)
        return bool(result)
    
    @staticmethod
    def get_shared_lists_for_user(user_id):
        """Récupérer toutes les listes partagées avec un utilisateur"""
        sql = f"""
            SELECT l.id, l.name, l.created_at, l.user_id, l.picture, u.username as owner_username
            FROM {ShareService.TABLE} s
            JOIN lists l ON s.list_id = l.id
            JOIN users u ON l.user_id = u.id
            WHERE s.user_id = %s
        """
        return execute_query(sql, (user_id,), fetch=True) or []
