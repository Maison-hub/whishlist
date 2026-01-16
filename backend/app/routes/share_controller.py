from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.db.share_service import ShareService
from app.db.list_service import ListService

share_controller = Blueprint('share_controller', __name__)

def verify_list_ownership(list_id):
    """Vérifie que l'utilisateur est propriétaire de la liste"""
    user_id = int(get_jwt_identity())
    list_item = ListService.find_by_id(list_id)
    
    if not list_item:
        return False
    
    if list_item['user_id'] != user_id:
        return False
    
    return True

# Partager une liste avec un ou plusieurs utilisateurs
@share_controller.route('/lists/<string:list_id>/share', methods=['POST'])
@jwt_required()
def share_list(list_id):
    # Seul le propriétaire peut partager la liste
    if not verify_list_ownership(list_id):
        return jsonify({'msg': 'Unauthorized: only the owner can share this list'}), 403
    
    data = request.get_json()
    user_ids = data.get('user_ids') or [data.get('user_id')]  # Support user_id ou user_ids
    
    if not user_ids or not any(user_ids):
        return jsonify({'msg': 'user_id or user_ids is required'}), 400
    
    # Vérifier que l'utilisateur ne partage pas avec lui-même
    current_user = int(get_jwt_identity())
    
    results = []
    errors = []
    
    for user_id in user_ids:
        if not user_id:
            continue
            
        if current_user == int(user_id):
            errors.append({'user_id': user_id, 'error': 'Cannot share list with yourself'})
            continue
        
        result = ShareService.add_share(list_id, user_id)
        
        if result is None:
            errors.append({'user_id': user_id, 'error': 'List already shared with this user'})
        else:
            results.append(result)
    
    response = {'shared': results}
    if errors:
        response['errors'] = errors
    
    return jsonify(response), 201

# Retirer le partage d'une liste
@share_controller.route('/lists/<string:list_id>/share/<int:user_id>', methods=['DELETE'])
@jwt_required()
def unshare_list(list_id, user_id):
    # Seul le propriétaire peut retirer un partage
    if not verify_list_ownership(list_id):
        return jsonify({'msg': 'Unauthorized: only the owner can unshare this list'}), 403
    
    ShareService.remove_share(list_id, user_id)
    return jsonify({'msg': 'Share removed successfully'}), 200

# Obtenir tous les utilisateurs avec qui la liste est partagée
@share_controller.route('/lists/<string:list_id>/shared-with', methods=['GET'])
@jwt_required()
def get_shared_users(list_id):
    # Seul le propriétaire peut voir avec qui la liste est partagée
    if not verify_list_ownership(list_id):
        return jsonify({'msg': 'Unauthorized: only the owner can view shared users'}), 403
    
    users = ShareService.get_shared_users(list_id)
    return jsonify(users), 200

# Obtenir toutes les listes partagées avec l'utilisateur connecté
@share_controller.route('/shared-with-me', methods=['GET'])
@jwt_required()
def get_shared_with_me():
    user_id = int(get_jwt_identity())
    lists = ShareService.get_shared_lists_for_user(user_id)
    return jsonify(lists), 200
