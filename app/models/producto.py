# El modelo define la estructura de datos que se maneja internamente.
# No es responsable de la persistencia (eso es trabajo del Repositorio).

class Producto:
    """
    Representa una entidad Producto en la aplicación.
    Utiliza un mapeo directo de los datos de MongoDB.
    """
    def __init__(self, nombre, descripcion, precio, stock, id=None):
        # El ID de MongoDB es '_id' pero lo mapeamos a 'id' para la lógica de negocio
        self.id = str(id) if id else None
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock

    @classmethod
    def from_mongo_document(cls, doc):
        """Crea una instancia de Producto a partir de un documento de MongoDB."""
        if not doc:
            return None
        # Convertimos ObjectId('_id') a str para usarlo en la app
        return cls(
            id=doc.get('_id'),
            nombre=doc.get('nombre'),
            descripcion=doc.get('descripcion'),
            precio=doc.get('precio'),
            stock=doc.get('stock')
        )

    def to_mongo_document(self):
        """Convierte la instancia de Producto a un documento para MongoDB."""
        doc = {
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'precio': self.precio,
            'stock': self.stock
        }
        # El _id se maneja automáticamente por MongoDB
        return doc