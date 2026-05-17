# =========================================
# controllers/medico_controller.py
# =========================================

from flask import request,redirect,url_for,Blueprint

from model.medicos_model import Medico
from views import medico_view

# CREAR BLUEPRINT
medico_bp = Blueprint(
    'medico',
    __name__,
    url_prefix="/medicos"
)

# =========================================
# INDEX
# =========================================
@medico_bp.route("/")
def index():

    medicos = Medico.get_all()

    return medico_view.list(medicos)

# =========================================
# CREATE
# =========================================
@medico_bp.route(
    "/create",
    methods=['GET', 'POST']
)
def create():

    if request.method == 'POST':

        nombre = request.form['nombre']
        username = request.form['username']
        password = request.form['password']
        especialidad = request.form['especialidad']
        telefono = request.form['telefono']
        correo = request.form['correo']

        medico = Medico(
            nombre=nombre,
            username=username,
            password=password,
            especialidad=especialidad,
            telefono=telefono,
            correo=correo
        )

        medico.save()

        return redirect(
            url_for('medico.index')
        )

    return medico_view.create()

# =========================================
# EDIT
# =========================================
@medico_bp.route(
    "/edit/<int:id>",
    methods=['GET', 'POST']
)
def edit(id):

    medico = Medico.get_by_id(id)

    if request.method == 'POST':

        nombre = request.form['nombre']
        username = request.form['username']
        password = request.form['password']
        especialidad = request.form['especialidad']
        telefono = request.form['telefono']
        correo = request.form['correo']

        medico.update(
            nombre=nombre,
            username=username,
            password=password,
            especialidad=especialidad,
            telefono=telefono,
            correo=correo
        )

        return redirect(
            url_for('medico.index')
        )

    return medico_view.edit(medico)

# =========================================
# DELETE
# =========================================
@medico_bp.route("/delete/<int:id>")
def delete(id):

    medico = Medico.get_by_id(id)

    medico.delete()

    return redirect(
        url_for('medico.index')
    )