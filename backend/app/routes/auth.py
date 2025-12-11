from flask import Blueprint, jsonify, request

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login endpoint"""
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'error': 'Missing username or password'}), 400
    
    # Mock authentication (in production, verify against database)
    if data['username'] == 'admin' and data['password'] == 'password':
        return jsonify({
            'message': 'Login successful',
            'token': 'mock-jwt-token-here',
            'user': {'id': 1, 'username': 'admin'}
        }), 200
    
    return jsonify({'error': 'Invalid credentials'}), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout endpoint"""
    return jsonify({'message': 'Logout successful'}), 200

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    if not data or not data.get('username') or not data.get('password') or not data.get('email'):
        return jsonify({'error': 'Missing required fields (username, password, email)'}), 400
    
    # Mock registration (in production, save to database)
    return jsonify({
        'message': 'Registration successful',
        'user': {
            'id': 2,
            'username': data['username'],
            'email': data['email']
        }
    }), 201
