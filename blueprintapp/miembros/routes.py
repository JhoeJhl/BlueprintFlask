from flask import request, render_template, redirect, url_for, Blueprint

from blueprintapp.app import db
from blueprintapp.miembros.models import Miembro

bp_miembro = Blueprint('bp_miembro', __name__, template_folder='templates')


@bp_miembro.route("/")
def index():

    miembros = Miembro.query.all()

    return render_template(
        'miembro/index.html',
        miembros=miembros
    )


@bp_miembro.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        return render_template('miembro/create.html')

    elif request.method == 'POST':

        nombre = request.form.get('nombre')
        email = request.form.get('email')

        # Crear un objeto miembro
        miembro = Miembro(
            nombre=nombre,
            email=email
        )

        # Insertar a la base de datos
        db.session.add(miembro)
        db.session.commit()

        # Redireccion al listado de miembros
        return redirect(url_for('bp_miembro.index'))


@bp_miembro.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    # Buscar el miembro por id
    miembro = Miembro.query.get_or_404(id)
    if request.method == 'GET':

        return render_template(
            'miembro/edit.html',
            miembro=miembro
        )
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
      
        #Actualizacion de datos
        miembro.nombre = nombre
        miembro.email = email
        
        db.session.commit()

        # Redireccionar al listado
        return redirect(url_for('bp_miembro.index'))


@bp_miembro.route("/delete/<int:id>", methods=['POST'])
def delete(id):

    # Buscar el miembro
    miembro = Miembro.query.get_or_404(id)

    # Eliminar de la base de datos
    db.session.delete(miembro)
    db.session.commit()

    # Redireccionar al listado
    return redirect(url_for('bp_miembro.index'))