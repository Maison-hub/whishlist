from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.db.user_service import UserService

user_controller = Blueprint('user_controller', __name__)

# Rechercher des utilisateurs par nom ou email
@user_controller.route('/users/search', methods=['GET'])
@jwt_required()
def search_users():
    query = request.args.get('q', '').strip()
    
    if not query or len(query) < 2:
        return jsonify({'msg': 'Query must be at least 2 characters'}), 400
    
    users = UserService.search_users(query)
    
    # Retirer les informations sensibles
    safe_users = [
        {
            'id': user['id'],
            'username': user['username'],
            'email': user['email'],
            'picture': user.get('picture')
        }
        for user in users
    ]
    
    return jsonify(safe_users), 200

# Obtenir le profil de l'utilisateur connecté
@user_controller.route('/users/me', methods=['GET'])
@jwt_required()
def get_current_user():
    user_id = int(get_jwt_identity())
    user = UserService.find_by_id(user_id)
    
    if not user:
        return jsonify({'msg': 'User not found'}), 404
    
    # Retirer le password_hash
    safe_user = {
        'id': user['id'],
        'username': user['username'],
        'email': user['email'],
        'created_at': user['created_at'],
        'picture': user.get('picture')
    }
    
    return jsonify(safe_user), 200

# Obtenir un utilisateur par ID
@user_controller.route('/users/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    user = UserService.find_by_id(user_id)
    
    if not user:
        return jsonify({'msg': 'User not found'}), 404
    
    # Retirer le password_hash
    safe_user = {
        'id': user['id'],
        'username': user['username'],
        'email': user['email'],
        'picture': user.get('picture')
    }
    
    return jsonify(safe_user), 200

# Mettre à jour le profil de l'utilisateur connecté
@user_controller.route('/users/me', methods=['PUT', 'PATCH'])
@jwt_required()
def update_current_user():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    username = data.get('username')
    email = data.get('email')
    picture = data.get('picture')
    
    if not username and not email and not picture:
        return jsonify({'msg': 'At least one field (username, email, picture) is required to update'}), 400
    
    updated_user = UserService.update(user_id, username, email, picture)
    
    if not updated_user:
        return jsonify({'msg': 'User not found'}), 404
    
    # Retirer le password_hash
    safe_user = {
        'id': updated_user['id'],
        'username': updated_user['username'],
        'email': updated_user['email'],
        'picture': updated_user.get('picture')
    }
    
    return jsonify(safe_user), 200