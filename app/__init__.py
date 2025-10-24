from flask import Flask, redirect, url_for
from app.config import Config

def create_app():
    """Factory para crear la aplicación Flask"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Registrar blueprints
    from app.controllers.profesor_controller import profesor_bp
    app.register_blueprint(profesor_bp)
    
    # Ruta raíz
    @app.route('/')
    def index():
        return redirect(url_for('profesor.listar'))
    
    return app