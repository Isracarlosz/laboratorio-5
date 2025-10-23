from app import create_app

# Crear la aplicación Flask
app = create_app()

if __name__ == '__main__':
    # Flask se ejecuta en el puerto 5000 dentro del contenedor
    # El docker-compose lo mapea al puerto 5000 del host
    app.run(debug=True, host='0.0.0.0', port=5000)