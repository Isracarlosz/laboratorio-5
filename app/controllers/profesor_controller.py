from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.profesor_service import ProfesorService

# Crear Blueprint para profesores
profesor_bp = Blueprint('profesor', __name__, url_prefix='/profesores')

# Instanciar servicio
profesor_service = ProfesorService()

@profesor_bp.route('/')
@profesor_bp.route('/listar')
def listar():
    """Listar todos los profesores"""
    try:
        profesores = profesor_service.get_all_profesores()
        return render_template('profesor/listar.html', profesores=profesores)
    except Exception as e:
        flash(f'Error al cargar los profesores: {str(e)}', 'danger')
        return render_template('profesor/listar.html', profesores=[])

@profesor_bp.route('/agregar', methods=['GET', 'POST'])
def agregar():
    """Agregar un nuevo profesor"""
    if request.method == 'POST':
        try:
            data = {
                'nombre': request.form.get('nombre'),
                'apellido': request.form.get('apellido'),
                'dni': request.form.get('dni'),
                'email': request.form.get('email'),
                'telefono': request.form.get('telefono'),
                'especialidad': request.form.get('especialidad'),
                'titulo_academico': request.form.get('titulo_academico'),
                'fecha_registro': request.form.get('fecha_registro'),
                'activo': request.form.get('activo', '1')
            }
            
            profesor_id = profesor_service.create_profesor(data)
            flash(f'Profesor creado exitosamente con ID: {profesor_id}', 'success')
            return redirect(url_for('profesor.listar'))
        
        except ValueError as e:
            flash(str(e), 'warning')
        except Exception as e:
            flash(f'Error al crear el profesor: {str(e)}', 'danger')
    
    return render_template('profesor/agregar.html')

@profesor_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    """Editar un profesor existente"""
    if request.method == 'POST':
        try:
            data = {
                'nombre': request.form.get('nombre'),
                'apellido': request.form.get('apellido'),
                'dni': request.form.get('dni'),
                'email': request.form.get('email'),
                'telefono': request.form.get('telefono'),
                'especialidad': request.form.get('especialidad'),
                'titulo_academico': request.form.get('titulo_academico'),
                'fecha_registro': request.form.get('fecha_registro'),
                'activo': request.form.get('activo', '1')
            }
            
            success = profesor_service.update_profesor(id, data)
            if success:
                flash('Profesor actualizado exitosamente', 'success')
                return redirect(url_for('profesor.listar'))
            else:
                flash('No se pudo actualizar el profesor', 'warning')
        
        except ValueError as e:
            flash(str(e), 'warning')
        except Exception as e:
            flash(f'Error al actualizar el profesor: {str(e)}', 'danger')
    
    try:
        profesor = profesor_service.get_profesor_by_id(id)
        if not profesor:
            flash('Profesor no encontrado', 'warning')
            return redirect(url_for('profesor.listar'))
        return render_template('profesor/editar.html', profesor=profesor)
    except Exception as e:
        flash(f'Error al cargar el profesor: {str(e)}', 'danger')
        return redirect(url_for('profesor.listar'))

@profesor_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    """Eliminar un profesor"""
    try:
        success = profesor_service.delete_profesor(id)
        if success:
            flash('Profesor eliminado exitosamente', 'success')
        else:
            flash('No se pudo eliminar el profesor', 'warning')
    except ValueError as e:
        flash(str(e), 'warning')
    except Exception as e:
        flash(f'Error al eliminar el profesor: {str(e)}', 'danger')
    
    return redirect(url_for('profesor.listar'))