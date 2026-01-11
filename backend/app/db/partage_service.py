from app.db import execute_query, execute_single, execute_insert

class PartageService:
    
    TABLE = 'partage'

    @staticmethod
    def invite_user(list_id, guest_id, permission = "view"):
        """Invite un utilisateur à voir une liste"""
        sql = "INSERT INTO list_shares (list_id, guest_id, permission) VALUES (%s, %s, %s)"
        return execute_query(sql, (list_id, guest_id, permission))

    @staticmethod
    def get_shared_lists(user_id):
        """Récupère toutes les listes auxquelles l'utilisateur a été invité"""
        sql = """
            SELECT l.* FROM lists l
            JOIN list_shares s ON l.id = s.list_id
            WHERE s.guest_id = %s
        """
        return execute_query(sql, (user_id,))

    @staticmethod
    def revoke_invitation(list_id, guest_id):
        """Supprime l'accès d'un invité à une liste"""
        sql = "DELETE FROM list_shares WHERE list_id = %s AND guest_id = %s"
        return execute_query(sql, (list_id, guest_id))