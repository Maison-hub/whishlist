from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.db.item_service import ItemService
from app.db.list_service import ListService
from app.db.share_service import ShareService

items_controller = Blueprint('items_controller', __name__)

def verify_list_ownership(list_id):
    """Vérifie que l'utilisateur est propriétaire de la liste"""
    user_id = int(get_jwt_identity())
    list_item = ListService.find_by_id(list_id)
    
    if not list_item:
        return False
    
    if list_item['user_id'] != user_id:
        return False
    
    return True

def verify_list_access(list_id):
    """Vérifie que l'utilisateur a accès à la liste (propriétaire OU partagée avec lui)"""
    user_id = int(get_jwt_identity())
    list_item = ListService.find_by_id(list_id)
    
    if not list_item:
        return False
    
    # Propriétaire
    if list_item['user_id'] == user_id:
        return True
    
    # Liste partagée avec l'utilisateur
    if ShareService.is_list_shared_with_user(list_id, user_id):
        return True
    
    return False

# Get all items in a list
@items_controller.route('lists/<string:list_id>/items', methods=['GET'])
@jwt_required()
def get_list_items(list_id):
    # Accessible si propriétaire OU si partagé avec l'utilisateur
    if not verify_list_access(list_id):
        return jsonify({'msg': 'Unauthorized access to this list'}), 403

    items = ItemService.find_by_list(list_id)

    return jsonify(items), 200

# Create a list item
@items_controller.route('lists/<string:list_id>/items', methods=['POST'])
@jwt_required()
def create_list_item(list_id):
    # Seul le propriétaire peut ajouter des items
    if not verify_list_ownership(list_id):
        return jsonify({'msg': 'Unauthorized: only the owner can add items'}), 403
    
    data = request.get_json()
    
    name = data.get('name')
    price = data.get('price')
    picture = data.get('picture')
    description = data.get('description')

    if not name:
        return jsonify({'msg': 'name is required'}), 400

    new_item = ItemService.add(list_id, name, price, picture, description)
    return jsonify(new_item), 201

# Update a list item
@items_controller.route('lists/<string:list_id>/items/<string:id>', methods=['PUT', 'PATCH'])
@jwt_required()
def update_list_item(list_id, id):
    user_id = int(get_jwt_identity())
    is_owner = verify_list_ownership(list_id)
    has_access = verify_list_access(list_id)
    
    if not has_access:
        return jsonify({'msg': 'Unauthorized access to this list'}), 403

    data = request.get_json()
    
    # Le propriétaire peut tout modifier
    if is_owner:
        name = data.get('name')
        price = data.get('price')
        picture = data.get('picture')
        description = data.get('description')
        is_done = data.get('is_done')
        done_description = data.get('done_description')
        done_user_id = data.get('done_user_id')
        
        updated_item = ItemService.update(id, name, price, picture, description, is_done, done_description, done_user_id)
    else:
        # Les utilisateurs avec partage peuvent seulement marquer comme done
        is_done = data.get('is_done')
        done_description = data.get('done_description')
        
        # Si l'item est marqué comme done, on enregistre qui l'a fait
        done_user_id = user_id if is_done else None
        
        updated_item = ItemService.update(id, is_done=is_done, done_description=done_description, done_user_id=done_user_id)
    
    return jsonify(updated_item), 200

# Delete a list item
@items_controller.route('lists/<string:list_id>/items/<string:id>', methods=['DELETE'])
@jwt_required()
def delete_list_item(list_id, id):
    if not verify_list_ownership(list_id):
        return jsonify({'msg': 'Unauthorized access to this list'}), 403
    ItemService.delete(id)
    return jsonify({'msg': 'Item deleted'}), 200