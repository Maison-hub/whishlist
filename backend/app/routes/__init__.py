from app.routes import auth_controller, wish_controller, list_controller, items_controller, share_controller, user_controller
from flask import Blueprint

# Health check blueprint
health_bp = Blueprint('health', __name__)

@health_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return {'status': 'ok', 'message': 'Server is running'}, 200


# API blueprint (main API routes)
api_bp = Blueprint('api', __name__)

api_bp.register_blueprint(auth_controller.auth_bp)
api_bp.register_blueprint(wish_controller.wish_bp)
api_bp.register_blueprint(list_controller.list_controller)
api_bp.register_blueprint(items_controller.items_controller)
api_bp.register_blueprint(share_controller.share_controller)
api_bp.register_blueprint(user_controller.user_controller)
