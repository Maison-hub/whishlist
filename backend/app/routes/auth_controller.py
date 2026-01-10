from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, set_access_cookies, set_refresh_cookies, unset_jwt_cookies
from app.db.user_service import UserService
from werkzeug.security import check_password_hash

auth_bp = Blueprint('auth', __name__, url_prefix='/auth') 

def sanitize_user(user: dict, exclude: list | None = None) -> dict:
    """Return a copy of user dict without keys in exclude (default: password_hash)."""
    if not user:
        return {}
    exclude_set = set(exclude or ['password_hash'])
    return {k: v for k, v in user.items() if k not in exclude_set}

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    if not username or not password:
        return jsonify({"msg": "Nom d'utilisateur et mot de passe requis"}), 400

    existing = UserService.find_by_username(username)
    if existing:
        return jsonify({"msg": "Un utilisateur utilise dejà ce nom"}), 409

    user = UserService.create(username, email, password)

    return jsonify({
        "msg": "user created",
        "user": {
            "id": user['id'],
            "username": username,
            "email": email
        }
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({"msg": "Nom d'utilisateur et mot de passe requis"}), 400

    user = UserService.find_by_username(username)
    if not user or not check_password_hash(user.get('password_hash'), password):
        return jsonify({"msg": "Mauvais identifiants"}), 401

    access_token = create_access_token(identity=str(user['id']))
    refresh_token = create_refresh_token(identity=str(user['id']))
    response = jsonify({
        "msg": "login successful",
        "user": {
            "id": user['id'],
            "username": user['username'],
            "email": user.get('email')
        }
    })
    set_access_cookies(response, access_token)
    set_refresh_cookies(response, refresh_token)

    return response, 200

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    uid = get_jwt_identity()
    new_access_token = create_access_token(identity=str(uid))
    response = jsonify({"msg": "Token refreshed"})
    set_access_cookies(response, new_access_token)
    return response, 200

@auth_bp.route('/logout', methods=['POST'])
def logout():
    response = jsonify({"msg": "Déconnecté avec succès"})
    unset_jwt_cookies(response)
    return response

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    uid = get_jwt_identity()
    user = UserService.find_by_id(uid)
    if not user:
        return jsonify({"msg": "not found"}), 404
    return jsonify(
        { "user":   sanitize_user(user)}
    ), 200
