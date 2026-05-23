from flask import request, render_template, redirect, url_for, Blueprint

from blueprintapp.app import db
from blueprintapp.tareas.models import Tarea

bp_tarea = Blueprint(
    'bp_tarea',
    __name__,
    template_folder='templates'
)


@bp_tarea.route("/")
def index():

    tareas = Tarea.query.all()

    return render_template(
        'tareas/index.html',
        tareas=tareas
    )


@bp_tarea.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        return render_template('tareas/create.html')

    elif request.method == 'POST':

        descripcion = request.form.get('descripcion')

        # Verificar si el checkbox fue marcado
        completado = True if 'completado' in request.form else False

        # Crear un objeto tarea
        tarea = Tarea(
            descripcion=descripcion,
            completado=completado
        )

        # Insertar a la base de datos
        db.session.add(tarea)
        db.session.commit()

        # Redireccion al listado de tareas
        return redirect(url_for('bp_tarea.index'))


@bp_tarea.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    # Buscar tarea por id
    tarea = Tarea.query.get_or_404(id)

    if request.method == 'GET':

        return render_template(
            'tareas/edit.html',
            tarea=tarea
        )

    elif request.method == 'POST':

        descripcion = request.form.get('descripcion')
        completado = True if 'completado' in request.form else False

        tarea.descripcion = descripcion
        tarea.completado = completado

        db.session.commit()

        # Redireccionar al listado
        return redirect(url_for('bp_tarea.index'))


@bp_tarea.route("/delete/<int:id>", methods=['POST'])
def delete(id):

    # Buscar tarea
    tarea = Tarea.query.get_or_404(id)

    # Eliminar tarea
    db.session.delete(tarea)
    db.session.commit()

    # Redireccionar
    return redirect(url_for('bp_tarea.index'))