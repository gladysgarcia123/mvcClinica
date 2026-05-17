# =========================================
# controllers/paciente_controller.py
# =========================================

from flask import request, redirect,url_for, Blueprint


from model.paciente_model import Paciente
from views import paciente_view

paciente_bp = Blueprint(
    'paciente',
    __name__,
    url_prefix="/pacientes"
)

# =========================
# INDEX
# =========================
@paciente_bp.route("/")
def index():

    pacientes = Paciente.get_all()

    return paciente_view.list(pacientes)

# =========================
# CREATE
# =========================
@paciente_bp.route(
    "/create",
    methods=['GET', 'POST']
)
def create():

    if request.method == 'POST':

        Paciente.create(
            request.form['nombre'],
            request.form['edad'],
            request.form['direccion'],
            request.form['telefono']
        )

        return redirect(
            url_for('paciente.index')
        )

    return paciente_view.create()

# =========================
# EDIT
# =========================
@paciente_bp.route(
    "/edit/<int:id>",
    methods=['GET', 'POST']
)
def edit(id):

    paciente = Paciente.get_by_id(id)

    if request.method == 'POST':

        Paciente.update(
            id,
            request.form['nombre'],
            request.form['edad'],
            request.form['direccion'],
            request.form['telefono']
        )

        return redirect(
            url_for('paciente.index')
        )

    return paciente_view.edit(paciente)

# =========================
# DELETE
# =========================
@paciente_bp.route("/delete/<int:id>")
def delete(id):

    Paciente.delete(id)

    return redirect(
        url_for('paciente.index')
    )