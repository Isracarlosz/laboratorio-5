from flask import Flask
from pymongo import MongoClient
import os

# Cliente de MongoDB, inicializado más tarde
mongo_client = None

def create_app():
    global mongo_client
    
    app = Flask(__name__)
    
    # 1. Cargar Configuración
    app.config.from_object('app.config.Config')
    
    # 2. Inicializar Conexión a MongoDB (Tier 2)
    try:
        # Se conecta al servicio 'mongodb'
        mongo_client = MongoClient(app.config['MONGO_URI'])
        # Intenta un comando para verificar la conexión
        mongo_client.admin.command('ping') 
        print(f"Conexión exitosa a MongoDB en {app.config['MONGODB_HOST']}:{app.config['MONGODB_PORT']}")
    except Exception as e:
        print(f"ERROR: No se pudo conectar a MongoDB. Asegúrate de que el contenedor 'mongodb' esté corriendo. Detalles: {e}")
        # En una aplicación real, se debería manejar mejor el error
        
    # 3. Registrar Blueprints (Controladores)
    # Se usa importación local para evitar problemas de dependencia circular
    from app.controllers.producto_controller import producto_bp
    app.register_blueprint(producto_bp)
    
    return app