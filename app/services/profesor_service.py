from app.repositories.profesor_repository import ProfesorRepository
from app.models.profesor import Profesor
import re

class ProfesorService:
    """Servicio para la lógica de negocio de Profesor"""
    
    def __init__(self):
        self.repository = ProfesorRepository()
    
    def get_all_profesores(self):
        """Obtiene todos los profesores"""
        return self.repository.get_all()
    
    def get_profesor_by_id(self, profesor_id):
        """Obtiene un profesor por ID"""
        return self.repository.get_by_id(profesor_id)
    
    def create_profesor(self, data):
        """Crea un nuevo profesor con validación"""
        # Validaciones de campos requeridos
        if not data.get('nombre') or not data.get('nombre').strip():
            raise ValueError("El nombre es requerido")
        
        if not data.get('apellido') or not data.get('apellido').strip():
            raise ValueError("El apellido es requerido")
        
        if not data.get('dni') or not data.get('dni').strip():
            raise ValueError("El DNI es requerido")
        
        # Validar formato de DNI (8 dígitos)
        dni = data.get('dni').strip()
        if not self._is_valid_dni(dni):
            raise ValueError("El DNI debe tener 8 dígitos")
        
        # Verificar si el DNI ya existe
        if self.repository.exists_by_dni(dni):
            raise ValueError("Ya existe un profesor con este DNI")
        
        if not data.get('email') or not data.get('email').strip():
            raise ValueError("El email es requerido")
        
        # Validar formato de email
        email = data.get('email').strip()
        if not self._is_valid_email(email):
            raise ValueError("El formato del email no es válido")
        
        # Verificar si el email ya existe
        if self.repository.exists_by_email(email):
            raise ValueError("Ya existe un profesor con este email")
        
        # Crear objeto Profesor
        profesor = Profesor(
            nombre=data.get('nombre').strip(),
            apellido=data.get('apellido').strip(),
            dni=dni,
            email=email,
            telefono=data.get('telefono', '').strip() or None,
            especialidad=data.get('especialidad', '').strip() or None,
            titulo_academico=data.get('titulo_academico', '').strip() or None,
            fecha_registro=data.get('fecha_registro') or None,
            activo=int(data.get('activo', 1))
        )
        
        return self.repository.create(profesor)
    
    def update_profesor(self, profesor_id, data):
        """Actualiza un profesor existente con validación"""
        # Verificar que el profesor existe
        profesor_existente = self.repository.get_by_id(profesor_id)
        if not profesor_existente:
            raise ValueError("Profesor no encontrado")
        
        # Validaciones de campos requeridos
        if not data.get('nombre') or not data.get('nombre').strip():
            raise ValueError("El nombre es requerido")
        
        if not data.get('apellido') or not data.get('apellido').strip():
            raise ValueError("El apellido es requerido")
        
        if not data.get('dni') or not data.get('dni').strip():
            raise ValueError("El DNI es requerido")
        
        # Validar formato de DNI
        dni = data.get('dni').strip()
        if not self._is_valid_dni(dni):
            raise ValueError("El DNI debe tener 8 dígitos")
        
        # Verificar si el DNI ya existe (excluyendo el profesor actual)
        if self.repository.exists_by_dni(dni, exclude_id=profesor_id):
            raise ValueError("Ya existe otro profesor con este DNI")
        
        if not data.get('email') or not data.get('email').strip():
            raise ValueError("El email es requerido")
        
        # Validar formato de email
        email = data.get('email').strip()
        if not self._is_valid_email(email):
            raise ValueError("El formato del email no es válido")
        
        # Verificar si el email ya existe (excluyendo el profesor actual)
        if self.repository.exists_by_email(email, exclude_id=profesor_id):
            raise ValueError("Ya existe otro profesor con este email")
        
        # Crear objeto Profesor con datos actualizados
        profesor = Profesor(
            nombre=data.get('nombre').strip(),
            apellido=data.get('apellido').strip(),
            dni=dni,
            email=email,
            telefono=data.get('telefono', '').strip() or None,
            especialidad=data.get('especialidad', '').strip() or None,
            titulo_academico=data.get('titulo_academico', '').strip() or None,
            fecha_registro=data.get('fecha_registro') or None,
            activo=int(data.get('activo', 1))
        )
        
        return self.repository.update(profesor_id, profesor)
    
    def delete_profesor(self, profesor_id):
        """Elimina un profesor"""
        # Verificar que el profesor existe
        profesor = self.repository.get_by_id(profesor_id)
        if not profesor:
            raise ValueError("Profesor no encontrado")
        
        return self.repository.delete(profesor_id)
    
    def _is_valid_email(self, email):
        """Valida formato básico de email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def _is_valid_dni(self, dni):
        """Valida que el DNI tenga 8 dígitos"""
        return dni.isdigit() and len(dni) == 8