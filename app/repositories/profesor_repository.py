import mysql.connector
from mysql.connector import Error
from app.config import Config
from app.models.profesor import Profesor

class ProfesorRepository:
    """Repositorio para operaciones de base de datos de Profesor"""
    
    def __init__(self):
        self.config = Config.DB_CONFIG
    
    def get_connection(self):
        """Obtiene una conexión a la base de datos"""
        try:
            connection = mysql.connector.connect(**self.config)
            return connection
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            raise
    
    def get_all(self):
        """Obtiene todos los profesores"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT profesor_id, nombre, apellido, dni, email, telefono, 
                       especialidad, titulo_academico, fecha_registro, activo
                FROM profesor 
                ORDER BY profesor_id DESC
            """
            cursor.execute(query)
            results = cursor.fetchall()
            return [Profesor.from_dict(row) for row in results]
        except Error as e:
            print(f"Error al obtener profesores: {e}")
            return []
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def get_by_id(self, profesor_id):
        """Obtiene un profesor por ID"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor(dictionary=True)
            query = """
                SELECT profesor_id, nombre, apellido, dni, email, telefono, 
                       especialidad, titulo_academico, fecha_registro, activo
                FROM profesor 
                WHERE profesor_id = %s
            """
            cursor.execute(query, (profesor_id,))
            result = cursor.fetchone()
            return Profesor.from_dict(result) if result else None
        except Error as e:
            print(f"Error al obtener profesor: {e}")
            return None
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def create(self, profesor):
        """Crea un nuevo profesor"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            query = """
                INSERT INTO profesor (nombre, apellido, dni, email, telefono, 
                                     especialidad, titulo_academico, fecha_registro, activo)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                profesor.nombre,
                profesor.apellido,
                profesor.dni,
                profesor.email,
                profesor.telefono,
                profesor.especialidad,
                profesor.titulo_academico,
                profesor.fecha_registro,
                profesor.activo
            )
            cursor.execute(query, values)
            connection.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error al crear profesor: {e}")
            if connection:
                connection.rollback()
            raise
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def update(self, profesor_id, profesor):
        """Actualiza un profesor existente"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            query = """
                UPDATE profesor 
                SET nombre = %s, apellido = %s, dni = %s, email = %s,
                    telefono = %s, especialidad = %s, titulo_academico = %s,
                    fecha_registro = %s, activo = %s
                WHERE profesor_id = %s
            """
            values = (
                profesor.nombre,
                profesor.apellido,
                profesor.dni,
                profesor.email,
                profesor.telefono,
                profesor.especialidad,
                profesor.titulo_academico,
                profesor.fecha_registro,
                profesor.activo,
                profesor_id
            )
            cursor.execute(query, values)
            connection.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Error al actualizar profesor: {e}")
            if connection:
                connection.rollback()
            raise
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def delete(self, profesor_id):
        """Elimina un profesor"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            cursor.execute("DELETE FROM profesor WHERE profesor_id = %s", (profesor_id,))
            connection.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Error al eliminar profesor: {e}")
            if connection:
                connection.rollback()
            raise
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def exists_by_dni(self, dni, exclude_id=None):
        """Verifica si existe un profesor con el DNI dado"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            if exclude_id:
                cursor.execute("SELECT COUNT(*) FROM profesor WHERE dni = %s AND profesor_id != %s", (dni, exclude_id))
            else:
                cursor.execute("SELECT COUNT(*) FROM profesor WHERE dni = %s", (dni,))
            count = cursor.fetchone()[0]
            return count > 0
        except Error as e:
            print(f"Error al verificar DNI: {e}")
            return False
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
    
    def exists_by_email(self, email, exclude_id=None):
        """Verifica si existe un profesor con el email dado"""
        connection = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            if exclude_id:
                cursor.execute("SELECT COUNT(*) FROM profesor WHERE email = %s AND profesor_id != %s", (email, exclude_id))
            else:
                cursor.execute("SELECT COUNT(*) FROM profesor WHERE email = %s", (email,))
            count = cursor.fetchone()[0]
            return count > 0
        except Error as e:
            print(f"Error al verificar email: {e}")
            return False
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()