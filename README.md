# 📦 CRUD MVC con Flask y MongoDB (Arquitectura 2-Tier con Docker)

Este proyecto implementa una aplicación CRUD (Crear, Leer, Actualizar, Eliminar) utilizando el framework Flask y la base de datos NoSQL MongoDB. La arquitectura sigue el patrón **Modelo-Repositorio-Servicio-Controlador-Vista** y está separada en **Dos Niveles Físicos (2-Tier)** utilizando Docker Compose:

1.  **Tier 1 (Aplicación Unificada):** Contenedor Flask (Frontend + Backend).
2.  **Tier 2 (Datos):** Contenedor MongoDB.

## ⚙️ Estructura del Proyecto
flask_crud_mvc/ 
    ├── app/    
        ├── controllers/ 
        ├── models/ 
        ├── repositories/  
        ├── services/ 
        └── templates/ 
    ├── docker-compose.yml 
    ├── Dockerfile 
    ├── requirements.txt
    └── run.py

## 🚀 Requisitos Previos

Para ejecutar el proyecto, solo necesitas tener instalado:

1.  **Docker**
2.  **Docker Compose**

## 🏁 Pasos para la Ejecución Correcta

El uso de Docker Compose simplifica la ejecución a un solo comando.

1.  **Clonar el Repositorio (si aplica) y Acceder a la Carpeta:**

    ```bash
    git clone [URL_DEL_REPOSITORIO]
    cd flask_crud_mvc
    ```

2.  **Construir y Ejecutar los Contenedores:**

    Ejecuta este comando desde el directorio raíz del proyecto (`flask_crud_mvc/`). Docker Compose construirá la imagen de Flask, creará la red interna y levantará tanto el servicio de la aplicación como el de MongoDB.

    ```bash
    docker compose up --build
    ```

3.  **Acceder a la Aplicación:**

    Una vez que los servicios estén activos, la aplicación estará disponible en:
    
    🌐 **http://localhost:5000**

4.  **Detener los Contenedores:**

    Presiona `Ctrl+C` en la terminal donde se está ejecutando `docker compose up`. Luego, para limpiar los contenedores y la red, ejecuta:

    ```bash
    docker compose down
    ```

## 🔩 Notas de Configuración

* La aplicación Flask se conecta a MongoDB a través del nombre del servicio: `mongodb`.
* Las variables de entorno de la base de datos están configuradas en `app/config.py` y en `docker-compose.yml`.
* El contenedor de MongoDB inicializará la base de datos con algunos datos de ejemplo al iniciar."# prueba-flask" 
"# laboratorio-5" 
# laboratorio-5
# laboratorio-5
