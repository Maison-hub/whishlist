from flask import Blueprint

# Health check blueprint
health_bp = Blueprint('health', __name__)

@health_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return {'status': 'ok', 'message': 'Server is running'}, 200


# API blueprint (main API routes)
api_bp = Blueprint('api', __name__)

# Import route modules
from app.routes import users, auth


# Register sub-blueprints under /api
api_bp.register_blueprint(users.users_bp)
api_bp.register_blueprint(auth.auth_bp)
