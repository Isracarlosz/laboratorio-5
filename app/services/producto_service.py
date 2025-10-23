from app.repositories.producto_repository import ProductoRepository
from app.models.producto import Producto

# El Servicio contiene la LÓGICA DE NEGOCIO, orquestando Repositorios.

class ProductoService:
    def __init__(self, app_config):
        # Inyecta el Repositorio para acceder a los datos
        self.repository = ProductoRepository(app_config)

    def obtener_todos(self):
        """Obtiene la lista de productos."""
        # Se podría añadir lógica de negocio aquí, como filtrado o pre-procesamiento
        return self.repository.get_all()

    def obtener_por_id(self, producto_id):
        """Obtiene un producto específico."""
        return self.repository.get_by_id(producto_id)

    def crear_producto(self, data):
        """Crea un nuevo producto, aplicando validaciones de negocio."""
        # Lógica de negocio: Por ejemplo, asegurar que el precio sea positivo
        try:
            precio = float(data.get('precio'))
            stock = int(data.get('stock'))
            nombre = data.get('nombre')
            
            if precio <= 0:
                raise ValueError("El precio debe ser mayor a cero.")
            
            nuevo_producto = Producto(
                nombre=nombre,
                descripcion=data.get('descripcion'),
                precio=precio,
                stock=stock
            )
            return self.repository.add(nuevo_producto)
        except Exception as e:
            # En un entorno real, manejar los errores con más detalle
            print(f"Error en el servicio al crear producto: {e}")
            return None

    def actualizar_producto(self, producto_id, data):
        """Actualiza un producto existente, aplicando validaciones."""
        if 'precio' in data:
            try:
                data['precio'] = float(data['precio'])
                if data['precio'] <= 0:
                    raise ValueError("El precio debe ser mayor a cero.")
            except:
                raise ValueError("Precio inválido.")
        
        if 'stock' in data:
            try:
                data['stock'] = int(data['stock'])
                if data['stock'] < 0:
                    raise ValueError("El stock no puede ser negativo.")
            except:
                raise ValueError("Stock inválido.")
                
        # Solo actualiza los campos proporcionados y validados
        data_to_update = {k: v for k, v in data.items() if v is not None and k in ['nombre', 'descripcion', 'precio', 'stock']}
        
        return self.repository.update(producto_id, data_to_update)

    def eliminar_producto(self, producto_id):
        """Elimina un producto."""
        return self.repository.delete(producto_id)