import math
import re
from flask import Flask, render_template, request, redirect, url_for, flash, abort
import db

app = Flask(__name__)
app.secret_key = 'clave_secreta_practica_inf133'

EMAIL_REGEX = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$')

@app.route('/')
def index():
    return redirect(url_for('listar_carreras'))

# ==================== RUTAS DE CARRERAS ====================

@app.route('/carreras', methods=['GET'])
def listar_carreras():
    carreras = db.listar_carreras_con_conteo()
    return render_template('carreras/lista.html', carreras=carreras)

@app.route('/carreras/nueva', methods=['GET', 'POST'])
def crear_carrera():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        datos = {'nombre': nombre, 'descripcion': descripcion}

        errores = []
        if not nombre:
            errores.append('El nombre de la carrera es obligatorio.')
        elif len(nombre) > 100:
            errores.append('El nombre no puede superar los 100 caracteres.')
        elif db.existe_carrera_nombre(nombre):
            errores.append('Ya existe una carrera con ese nombre.')

        if len(descripcion) > 255:
            errores.append('La descripción no puede superar los 255 caracteres.')

        if errores:
            for e in errores:
                flash(e, 'danger')
            return render_template('carreras/form.html', carrera=datos, accion='Nueva')

        db.crear_carrera_db(nombre, descripcion)
        flash('Carrera creada correctamente.', 'success')
        return redirect(url_for('listar_carreras'))

    return render_template('carreras/form.html', carrera={}, accion='Nueva')

@app.route('/carreras/<int:id>/editar', methods=['GET', 'POST'])
def editar_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        descripcion = request.form.get('descripcion', '').strip()
        datos = {'id': id, 'nombre': nombre, 'descripcion': descripcion}

        errores = []
        if not nombre:
            errores.append('El nombre de la carrera es obligatorio.')
        elif len(nombre) > 100:
            errores.append('El nombre no puede superar los 100 caracteres.')
        elif db.existe_carrera_nombre(nombre, excluir_id=id):
            errores.append('Ya existe otra carrera con ese nombre.')

        if len(descripcion) > 255:
            errores.append('La descripción no puede superar los 255 caracteres.')

        if errores:
            for e in errores:
                flash(e, 'danger')
            return render_template('carreras/form.html', carrera=datos, accion='Editar')

        db.actualizar_carrera_db(id, nombre, descripcion)
        flash('Carrera actualizada correctamente.', 'success')
        return redirect(url_for('listar_carreras'))

    return render_template('carreras/form.html', carrera=carrera, accion='Editar')

@app.route('/carreras/<int:id>/eliminar', methods=['POST'])
def eliminar_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)

    cantidad = db.contar_estudiantes_por_carrera(id)
    if cantidad > 0:
        flash(f'No se puede eliminar la carrera "{carrera["nombre"]}" porque tiene {cantidad} estudiante(s) asignado(s).', 'warning')
        return redirect(url_for('listar_carreras'))

    db.eliminar_carrera_db(id)
    flash('Carrera eliminada correctamente.', 'success')
    return redirect(url_for('listar_carreras'))

@app.route('/carreras/<int:id>', methods=['GET'])
def detalle_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)
    estudiantes = db.obtener_estudiantes_de_carrera(id)
    return render_template('carreras/detalle.html', carrera=carrera, estudiantes=estudiantes)

# ==================== RUTAS DE ESTUDIANTES ====================

@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    busqueda = request.args.get('q', '').strip()
    carrera_id_str = request.args.get('carrera_id', '').strip()
    pagina_str = request.args.get('page', '1')

    carrera_id = int(carrera_id_str) if carrera_id_str.isdigit() else None
    pagina = int(pagina_str) if pagina_str.isdigit() and int(pagina_str) > 0 else 1
    por_pagina = 5

    estudiantes, total = db.listar_estudiantes_filtrado(
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        por_pagina=por_pagina
    )
    total_paginas = max(1, math.ceil(total / por_pagina))
    if pagina > total_paginas:
        pagina = total_paginas

    carreras = db.obtener_todas_carreras()

    return render_template(
        'estudiantes/lista.html',
        estudiantes=estudiantes,
        carreras=carreras,
        busqueda=busqueda,
        carrera_id=carrera_id,
        pagina=pagina,
        total_paginas=total_paginas,
        total=total
    )

@app.route('/estudiantes/nuevo', methods=['GET', 'POST'])
def crear_estudiante():
    carreras = db.obtener_todas_carreras()

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        correo = request.form.get('correo', '').strip()
        carrera_id_str = request.form.get('carrera_id', '').strip()

        datos = {
            'nombre': nombre,
            'apellido': apellido,
            'correo': correo,
            'carrera_id': int(carrera_id_str) if carrera_id_str.isdigit() else ''
        }

        errores = validar_estudiante(nombre, apellido, correo, carrera_id_str)

        if errores:
            for e in errores:
                flash(e, 'danger')
            return render_template('estudiantes/form.html', estudiante=datos, carreras=carreras, accion='Nuevo')

        db.crear_estudiante_db(nombre, apellido, correo, int(carrera_id_str))
        flash('Estudiante registrado correctamente.', 'success')
        return redirect(url_for('listar_estudiantes'))

    return render_template('estudiantes/form.html', estudiante={}, carreras=carreras, accion='Nuevo')

@app.route('/estudiantes/<int:id>/editar', methods=['GET', 'POST'])
def editar_estudiante(id):
    estudiante = db.obtener_estudiante_por_id(id)
    if not estudiante:
        abort(404)

    carreras = db.obtener_todas_carreras()

    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        apellido = request.form.get('apellido', '').strip()
        correo = request.form.get('correo', '').strip()
        carrera_id_str = request.form.get('carrera_id', '').strip()

        datos = {
            'id': id,
            'nombre': nombre,
            'apellido': apellido,
            'correo': correo,
            'carrera_id': int(carrera_id_str) if carrera_id_str.isdigit() else ''
        }

        errores = validar_estudiante(nombre, apellido, correo, carrera_id_str, excluir_id=id)

        if errores:
            for e in errores:
                flash(e, 'danger')
            return render_template('estudiantes/form.html', estudiante=datos, carreras=carreras, accion='Editar')

        db.actualizar_estudiante_db(id, nombre, apellido, correo, int(carrera_id_str))
        flash('Estudiante actualizado correctamente.', 'success')
        return redirect(url_for('listar_estudiantes'))

    return render_template('estudiantes/form.html', estudiante=estudiante, carreras=carreras, accion='Editar')

@app.route('/estudiantes/<int:id>/eliminar', methods=['POST'])
def eliminar_estudiante(id):
    estudiante = db.obtener_estudiante_por_id(id)
    if not estudiante:
        abort(404)

    db.eliminar_estudiante_db(id)
    flash('Estudiante eliminado correctamente.', 'success')
    return redirect(url_for('listar_estudiantes'))

def validar_estudiante(nombre, apellido, correo, carrera_id_str, excluir_id=None):
    errores = []
    if not nombre:
        errores.append('El nombre es obligatorio.')
    elif len(nombre) > 80:
        errores.append('El nombre no puede superar los 80 caracteres.')

    if not apellido:
        errores.append('El apellido es obligatorio.')
    elif len(apellido) > 80:
        errores.append('El apellido no puede superar los 80 caracteres.')

    if not correo:
        errores.append('El correo es obligatorio.')
    elif len(correo) > 120:
        errores.append('El correo no puede superar los 120 caracteres.')
    elif not EMAIL_REGEX.match(correo):
        errores.append('El formato del correo electrónico no es válido.')
    elif db.existe_estudiante_correo(correo, excluir_id=excluir_id):
        errores.append('Ya existe un estudiante registrado con ese correo.')

    if not carrera_id_str.isdigit() or not db.obtener_carrera_por_id(int(carrera_id_str)):
        errores.append('Debe seleccionar una carrera válida.')

    return errores

# ==================== MANEJO DE ERROR 404 ====================

@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)