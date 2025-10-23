from flask import Blueprint, render_template, request, redirect, url_for, current_app
from app.services.producto_service import ProductoService
from app.models.producto import Producto

# Controlador: recibe la petición, llama al Servicio y retorna la Vista (Tier 1)

# Crea un Blueprint para el controlador
producto_bp = Blueprint('productos', __name__)

# Se inicializa el servicio al acceder a la aplicación
# Usamos un getter para asegurarnos de que el Servicio esté disponible después de la inicialización de la app
def get_producto_service():
    """Obtiene o inicializa el Servicio de Producto."""
    # Usamos current_app.config para pasar la configuración al servicio y repositorio
    return ProductoService(current_app.config)

# ----------------------------------------------------------------------
# READ (Listar)
# ----------------------------------------------------------------------
@producto_bp.route('/', methods=['GET'])
def index():
    """Muestra la lista de todos los productos."""
    service = get_producto_service()
    productos = service.obtener_todos()
    return render_template('index.html', productos=productos)

# ----------------------------------------------------------------------
# CREATE (Crear)
# ----------------------------------------------------------------------
@producto_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Muestra el formulario y maneja la creación de un nuevo producto."""
    service = get_producto_service()
    
    if request.method == 'POST':
        data = {
            'nombre': request.form.get('nombre'),
            'descripcion': request.form.get('descripcion'),
            'precio': request.form.get('precio'),
            'stock': request.form.get('stock')
        }
        
        # Llama a la lógica de negocio (Servicio)
        nuevo_producto = service.crear_producto(data)
        
        if nuevo_producto:
            # En un entorno real, se podría añadir un mensaje flash
            return redirect(url_for('productos.index'))
        else:
            error = "Error al crear el producto. Verifique los datos (ej. precio > 0)."
            return render_template('crear.html', error=error, data=data)

    return render_template('crear.html')

# ----------------------------------------------------------------------
# UPDATE (Editar)
# ----------------------------------------------------------------------
@producto_bp.route('/editar/<producto_id>', methods=['GET', 'POST'])
def editar(producto_id):
    """Muestra el formulario y maneja la edición de un producto existente."""
    service = get_producto_service()
    producto = service.obtener_por_id(producto_id)
    
    if not producto:
        return render_template('base.html', content="<h1 class='text-xl text-red-600'>Producto no encontrado.</h1>"), 404

    if request.method == 'POST':
        data = {
            'nombre': request.form.get('nombre'),
            'descripcion': request.form.get('descripcion'),
            'precio': request.form.get('precio'),
            'stock': request.form.get('stock')
        }

        # Llama a la lógica de negocio (Servicio)
        try:
            if service.actualizar_producto(producto_id, data):
                return redirect(url_for('productos.index'))
            else:
                error = "No se realizaron cambios o producto no encontrado."
        except ValueError as e:
            error = str(e)
        
        # Vuelve a cargar el producto con los datos actuales para mostrar el error
        producto = service.obtener_por_id(producto_id)
        return render_template('editar.html', producto=producto, error=error)
        
    return render_template('editar.html', producto=producto)

# ----------------------------------------------------------------------
# DELETE (Eliminar)
# ----------------------------------------------------------------------
@producto_bp.route('/eliminar/<producto_id>', methods=['POST'])
def eliminar(producto_id):
    """Maneja la eliminación de un producto."""
    service = get_producto_service()
    if service.eliminar_producto(producto_id):
        # Éxito
        pass
    else:
        # Error (ej. no encontrado)
        pass
        
    return redirect(url_for('productos.index'))