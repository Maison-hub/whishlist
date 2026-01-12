from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.db.list_service import ListService
from app.db.share_service import ShareService
from app.db.user_service import UserService

list_controller = Blueprint('list_controller', __name__)


@list_controller.route('/lists', methods=['GET'])
@jwt_required()
def get_lists():
    user_id = int(get_jwt_identity())
    response = {
        'owned_lists': ListService.find_all_by_user(user_id),
        'shared_lists': ShareService.get_shared_lists_for_user(user_id)
    }
    return jsonify(response), 200

@list_controller.route('/lists/<string:list_id>', methods=['GET'])
@jwt_required()
def get_list(list_id):
    user_id = int(get_jwt_identity())
    lst = ListService.find_by_id(list_id)
    if not lst:
        return jsonify({'msg': 'List not found'}), 404
    
    is_owner = lst['user_id'] == user_id

    if lst['user_id'] != user_id and not ShareService.is_list_shared_with_user(list_id, user_id):
        return jsonify({'msg': 'Unauthorized access to this list'}), 403

    # Ajouter les infos du propriétaire
    owner = UserService.find_by_id(lst['user_id'])
    lst['isOwner'] = is_owner
    lst['owner'] = {
        'id': owner['id'],
        'username': owner['username'],
        'email': owner['email'],
        'picture': owner.get('picture')
    } if owner else None
    
    # Optionnel: Ajouter la liste des utilisateurs avec qui c'est partagé
    lst['shared_with'] = ShareService.get_shared_users(list_id)

    return jsonify(lst), 200

@list_controller.route('/lists', methods=['POST'])
@jwt_required()
def create_list():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    name = data.get('name')

    if not name:
        return jsonify({'msg': 'Name is required'}), 400

    new_list = ListService.create(name, user_id)
    return jsonify(new_list), 201

@list_controller.route('/lists/<string:list_id>', methods=['PUT'])
@jwt_required()
def update_list(list_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    name = data.get('name')
    if not name:
        return jsonify({'msg': 'Name is required'}), 400
    updated_list = ListService.update_list(user_id, list_id, name)
    return jsonify(updated_list), 200

# Delete a list
@list_controller.route('/lists/<string:list_id>', methods=['DELETE'])
@jwt_required()
def delete_list(list_id):
    ListService.delete(list_id)
    return jsonify({'msg': 'List deleted'}), 200

# @list_controller.route('/lists/<int:list_id>/items', methods=['POST'])
# @jwt_required()
# def add_item_to_list(list_id):
#     user_id = get_jwt_identity()
#     data = request.get_json()
#     item_name = data.get('item_name')

#     if not item_name:
#         return jsonify({'msg': 'Item name is required'}), 400

#     item = ListService.add_item_to_list(user_id, list_id, item_name)
#     return jsonify(item), 201
