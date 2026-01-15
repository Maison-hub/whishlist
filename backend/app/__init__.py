from datetime import timedelta
from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from werkzeug.exceptions import HTTPException
from config import config
from flask_cors import CORS
import os

jwt = JWTManager()

def _register_error_handlers(app):
    @app.errorhandler(HTTPException)
    def handle_http_exception(e):
        # Renvoie toujours du JSON pour les erreurs HTTP (404, 400, 401, ...)
        payload = {
            "error": {
                "code": e.code,
                "name": e.name,
                "description": e.description
            }
        }
        return jsonify(payload), e.code

    @app.errorhandler(Exception)
    def handle_exception(e):
        # Exceptions non gérées → 500 (ne pas divulguer de détails sensibles en prod)
        app.logger.exception(e)
        payload = {
            "error": {
                "code": 500,
                "name": "Internal Server Error",
                "description": str(e) if app.config.get("DEBUG", False) else "Internal server error"
            }
        }
        return jsonify(payload), 500


def create_app(config_name='development'):
    """Application factory"""
    template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
    app = Flask(__name__, template_folder=template_dir)
    CORS(app,
        origins=["http://localhost:5173","127.0.0.1:5173"],
        supports_credentials=True,
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"]
    )
    
    # Load configuration
    app.config.from_object(config.get(config_name, config['default']))

    # JWT configuration
    app.config["JWT_TOKEN_LOCATION"] = ["cookies"]
    app.config["JWT_ACCESS_COOKIE_NAME"] = "access_token_cookie"
    app.config["JWT_REFRESH_COOKIE_NAME"] = "refresh_token_cookie"
    app.config["JWT_COOKIE_SECURE"] = False  # True si HTTPS
    app.config["JWT_COOKIE_HTTPONLY"] = True
    app.config["JWT_COOKIE_SAMESITE"] = "Lax"
    app.config["JWT_COOKIE_CSRF_PROTECT"] = False  # Désactiver CSRF car on utilise JWT
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
    app.config["JWT_REFRESH_TOKEN_EXPIRES"] = timedelta(days=30)

    jwt.init_app(app)

    # Initialize database connection pool
    from app.db import init_db
    try:
        init_db()
        print("✓ Database connection pool initialized")
    except Exception as e:
        print(f"⚠ Database connection failed: {e}")
    
    # Register blueprints
    from app.routes import health_bp, api_bp
    from app.routes.auth_controller import auth_bp
    from app.routes.stats_controller import stats_bp
    # from app.routes.list_controller import list_controller

    app.register_blueprint(health_bp)
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(stats_bp)
    # app.register_blueprint(list_controller, url_prefix='/api')
    
    _register_error_handlers(app)

    return app
