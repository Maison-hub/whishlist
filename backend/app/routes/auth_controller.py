from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.db.user_service import UserRepository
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
        return jsonify({"msg": "username and password required"}), 400

    existing = UserRepository.find_by_username(username)
    if existing:
        return jsonify({"msg": "username already exists"}), 409

    user_id = UserRepository.create(username, email, password)
    access_token = create_access_token(identity=str(user_id['id']))
    return jsonify({
        "id": user_id,
        "username": username,
        "email": email,
        "access_token": access_token
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({"msg": "username and password required"}), 400

    user = UserRepository.find_by_username(username)
    if not user or not check_password_hash(user.get('password_hash'), password):
        return jsonify({"msg": "bad credentials"}), 401

    access_token = create_access_token(identity=str(user['id']))
    return jsonify({"access_token": access_token, "user": {"id": user['id'], "username": user['username'], "email": user.get('email')}}), 200

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    uid = get_jwt_identity()
    user = UserRepository.find_by_id(uid)
    if not user:
        return jsonify({"msg": "not found"}), 404
    return jsonify(sanitize_user(user)), 200
