from flask import Flask
from config import config

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config.get(config_name, config['default']))
    
    # Initialize database connection pool
    from app.db import init_db
    try:
        init_db()
        print("✓ Database connection pool initialized")
    except Exception as e:
        print(f"⚠ Database connection failed: {e}")
    
    # Register blueprints
    from app.routes import health_bp, api_bp
    app.register_blueprint(health_bp)
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
