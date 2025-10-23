import os

class Config:
    """
    Clase de configuración de la aplicación Flask.
    Gestiona la clave secreta y los parámetros de conexión a MongoDB.
    """
    # --- Configuración del Nivel de Aplicación (Tier 1) ---
    SECRET_KEY = os.getenv('SECRET_KEY', 'una-clave-secreta-muy-fuerte')
    
    # --- Configuración del Nivel de Datos (Tier 2) - MongoDB ---
    
    # MONGODB_HOST: 'mongodb' para Docker, 'localhost' por defecto para desarrollo local
    MONGODB_HOST = os.getenv('MONGODB_HOST', 'localhost')
    
    # MONGODB_PORT: 27017 es el puerto estándar de MongoDB
    MONGODB_PORT = int(os.getenv('MONGODB_PORT', 27017))
    
    # MONGODB_DATABASE: El nombre de la base de datos que creaste en Compass
    MONGODB_DATABASE = os.getenv('MONGODB_DATABASE', 'crud_db')
    
    # MONGODB_COLLECTION: La colección donde se almacenan los datos de productos
    MONGODB_COLLECTION = os.getenv('MONGODB_COLLECTION', 'productos')
    
    # URL de conexión completa para MongoClient
    MONGO_URI = f"mongodb://{MONGODB_HOST}:{MONGODB_PORT}/{MONGODB_DATABASE}"
