from app import create_app
from app.config import Config

# Crear la aplicación
app = create_app()

if __name__ == '__main__':
    # Ejecutar la aplicación
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )