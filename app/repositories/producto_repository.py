from bson.objectid import ObjectId
from app import mongo_client
from app.models.producto import Producto

# El Repositorio es responsable ÚNICAMENTE de la comunicación con la BD (Tier 2).

class ProductoRepository:
    def __init__(self, app_config):
        # Se conecta a la base de datos y colección definidas en la configuración
        self.db = mongo_client.get_database(app_config['MONGODB_DATABASE'])
        self.collection = self.db[app_config['MONGODB_COLLECTION']]
        
    def _to_object_id(self, id_str):
        """Convierte un string ID a ObjectId para consultas de MongoDB."""
        try:
            return ObjectId(id_str)
        except:
            return None

    def get_all(self):
        """Recupera todos los productos de la colección."""
        productos_cursor = self.collection.find()
        # Mapeamos los documentos de MongoDB al objeto Modelo de Dominio (Producto)
        return [Producto.from_mongo_document(doc) for doc in productos_cursor]

    def get_by_id(self, producto_id):
        """Recupera un producto por su ID."""
        oid = self._to_object_id(producto_id)
        if not oid:
            return None
        doc = self.collection.find_one({'_id': oid})
        return Producto.from_mongo_document(doc)

    def add(self, producto):
        """Inserta un nuevo producto en la colección."""
        # El Repositorio recibe el Modelo, lo convierte a documento y lo guarda
        document = producto.to_mongo_document()
        result = self.collection.insert_one(document)
        # Asigna el ID generado por MongoDB al objeto Modelo
        producto.id = str(result.inserted_id)
        return producto

    def update(self, producto_id, producto_data):
        """Actualiza un producto existente."""
        oid = self._to_object_id(producto_id)
        if not oid:
            return False
            
        result = self.collection.update_one(
            {'_id': oid},
            {'$set': producto_data}
        )
        return result.modified_count > 0

    def delete(self, producto_id):
        """Elimina un producto por su ID."""
        oid = self._to_object_id(producto_id)
        if not oid:
            return False
            
        result = self.collection.delete_one({'_id': oid})
        return result.deleted_count > 0