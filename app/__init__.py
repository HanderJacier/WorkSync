"""
Khởi tạo Flask Application
"""
from flask import Flask
from config.settings import *


def create_app(config_name='development'):
    """Factory function để tạo Flask app"""
    app = Flask(__name__)
    
    # Load config
    if config_name == 'development':
        app.config['DEBUG'] = True
        app.config['TESTING'] = False
    elif config_name == 'testing':
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
    else:
        app.config['DEBUG'] = False
        app.config['TESTING'] = False
    
    app.config['SECRET_KEY'] = SECRET_KEY
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
    
    # Home route
    @app.route('/')
    def home():
        return {
            "message": "Welcome to WorkSync - Staff Shift Planner",
            "version": "1.0.0",
            "endpoints": {
                "manager": "/api/manager",
                "staff": "/api/staff",
                "health": "/health"
            }
        }
    
    @app.route('/health')
    def health_check():
        return {"status": "healthy", "service": "WorkSync"}
    
    return app
