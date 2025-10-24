from datetime import datetime, date

class Profesor:
    """Modelo de Profesor"""
    
    def __init__(self, profesor_id=None, nombre=None, apellido=None, dni=None, 
                 email=None, telefono=None, especialidad=None, titulo_academico=None,
                 fecha_registro=None, activo=1):
        self.profesor_id = profesor_id
        self.nombre = nombre
        self.apellido = apellido
        self.dni = dni
        self.email = email
        self.telefono = telefono
        self.especialidad = especialidad
        self.titulo_academico = titulo_academico
        self.fecha_registro = fecha_registro
        self.activo = activo
    
    @staticmethod
    def from_dict(data):
        """Crea una instancia de Profesor desde un diccionario"""
        if not data:
            return None
        return Profesor(
            profesor_id=data.get('profesor_id'),
            nombre=data.get('nombre'),
            apellido=data.get('apellido'),
            dni=data.get('dni'),
            email=data.get('email'),
            telefono=data.get('telefono'),
            especialidad=data.get('especialidad'),
            titulo_academico=data.get('titulo_academico'),
            fecha_registro=data.get('fecha_registro'),
            activo=data.get('activo', 1)
        )
    
    def to_dict(self):
        """Convierte el objeto Profesor a diccionario"""
        fecha_str = None
        if self.fecha_registro:
            if isinstance(self.fecha_registro, (datetime, date)):
                fecha_str = self.fecha_registro.strftime('%Y-%m-%d')
            else:
                fecha_str = str(self.fecha_registro)
        
        return {
            'profesor_id': self.profesor_id,
            'nombre': self.nombre,
            'apellido': self.apellido,
            'dni': self.dni,
            'email': self.email,
            'telefono': self.telefono,
            'especialidad': self.especialidad,
            'titulo_academico': self.titulo_academico,
            'fecha_registro': fecha_str,
            'activo': self.activo
        }
    
    def get_nombre_completo(self):
        """Retorna el nombre completo del profesor"""
        return f"{self.nombre} {self.apellido}"
    
    def __repr__(self):
        return f"<Profesor {self.nombre} {self.apellido}>"