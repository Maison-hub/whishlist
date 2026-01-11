from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, set_access_cookies, set_refresh_cookies, unset_jwt_cookies
from app.db.user_service import UserService
from werkzeug.security import check_password_hash
import random

auth_bp = Blueprint('auth', __name__, url_prefix='/auth') 

# Predefined avatar URLs
AVATAR_URLS = [
    "https://images.unsplash.com/photo-1497206365907-f5e630693df0?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8YW5pbWFsc3xlbnwwfDJ8MHx8fDA%3D",
    "https://images.unsplash.com/photo-1525382455947-f319bc05fb35?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8YW5pbWFsc3xlbnwwfDJ8MHx8fDA%3D",
    "https://images.unsplash.com/photo-1634311762173-3b84e4c87ac6?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mjh8fGFuaW1hbHN8ZW58MHwyfDB8fHww",
    "https://images.unsplash.com/photo-1670597757040-9702393f81dc?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NDR8fGFuaW1hbHN8ZW58MHwyfDB8fHww",
    "https://images.unsplash.com/photo-1625831973280-d0015fb62bb9?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NDd8fGFuaW1hbHN8ZW58MHwyfDB8fHww",
    "https://plus.unsplash.com/premium_photo-1723709060226-94c6d0a9b5d7?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8OXx8ZnVubnklMjBhbmltYWxzfGVufDB8MnwwfHx8MA%3D%3D",
    "https://images.unsplash.com/photo-1688388631041-b760c3012dd4?q=80&w=1480&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
    "https://images.unsplash.com/photo-1729487770405-903d037ea2c3?q=80&w=1480&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
    "https://images.unsplash.com/photo-1766765395761-3e200b47fa3a?q=80&w=1480&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
    "https://images.unsplash.com/photo-1621439996231-e79f704e2ee9?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MTkyfHxhbmltYWxzfGVufDB8MnwwfHx8MA%3D%3D"
]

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

    avatar_url = random.choice(AVATAR_URLS) + username

    user = UserService.create(username, email, password, picture=avatar_url)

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
