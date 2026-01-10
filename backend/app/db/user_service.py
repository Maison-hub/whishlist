"""
Repository pattern for users table
Example of how to structure database operations cleanly
"""
from app.db import execute_query, execute_single, execute_insert
from werkzeug.security import generate_password_hash

class UserService:
    """User data access layer"""
    
    TABLE = 'users'
    
    @staticmethod
    def find_all():
        """Get all users"""
        sql = f"SELECT * FROM {UserService.TABLE}"
        return execute_query(sql, fetch=True) or []
    
    @staticmethod
    def find_by_id(user_id):
        """Get user by ID"""
        sql = f"SELECT * FROM {UserService.TABLE} WHERE id = %s"
        return execute_single(sql, (user_id,))
    
    @staticmethod
    def find_by_username(username):
        """Get user by username"""
        sql = f"SELECT * FROM {UserService.TABLE} WHERE username = %s"
        return execute_single(sql, (username,))

    @staticmethod
    def find_by_email(email):
        """Get user by email"""
        sql = f"SELECT * FROM {UserService.TABLE} WHERE email = %s"
        return execute_single(sql, (email,))
    
    @staticmethod
    def create(name, email, password):
        """Create a new user"""
        # hash the password 
        password_hash = generate_password_hash(password)
        sql = f"INSERT INTO {UserService.TABLE} (username, email, password_hash) VALUES (%s, %s, %s)"
        user_id = execute_insert(sql, (name, email, password_hash))
        return UserService.find_by_id(user_id)
    
    @staticmethod
    def update(user_id, name=None, email=None):
        """Update a user"""
        updates = []
        params = []
        
        if name is not None:
            updates.append("name = %s")
            params.append(name)
        if email is not None:
            updates.append("email = %s")
            params.append(email)
        
        if not updates:
            return UserService.find_by_id(user_id)
        
        params.append(user_id)
        sql = f"UPDATE {UserService.TABLE} SET {', '.join(updates)} WHERE id = %s"
        execute_query(sql, tuple(params))
        return UserService.find_by_id(user_id)
    
    @staticmethod
    def delete(user_id):
        """Delete a user"""
        sql = f"DELETE FROM {UserService.TABLE} WHERE id = %s"
        return execute_query(sql, (user_id,))
    
    @staticmethod
    def search_users(query):
        """Search users by username or email"""
        sql = f"""
            SELECT id, username, email, created_at, picture 
            FROM {UserService.TABLE} 
            WHERE username LIKE %s OR email LIKE %s
            ORDER BY username
        """
        search_pattern = f"%{query}%"
        return execute_query(sql, (search_pattern, search_pattern), fetch=True) or []
