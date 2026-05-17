# =========================================
# controllers/consulta_controllers.py
# =========================================

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from database import db

from model.consultas_model import Consulta
from model.medicos_model import Medico
from model.paciente_model import Paciente

from datetime import datetime

# =========================================
# BLUEPRINT
# =========================================

consulta_bp = Blueprint(
    'consulta',
    __name__,
    url_prefix='/consultas'
)

# =========================================
# LISTAR
# =========================================

@consulta_bp.route('/')
def index():

    consultas = Consulta.query.all()

    return render_template(
        'consultas/index.html',
        consultas=consultas
    )

# =========================================
# CREAR
# =========================================

@consulta_bp.route(
    '/crear',
    methods=['GET', 'POST']
)
def create():

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'POST':

        fecha_str = request.form.get('fecha')
        diagnostico = request.form.get('diagnostico')
        tratamiento = request.form.get('tratamiento')
        id_medico = request.form.get('id_medico')
        id_paciente = request.form.get('id_paciente')

        # VALIDACIONES

        if (
            not fecha_str or
            not diagnostico or
            not tratamiento or
            not id_medico or
            not id_paciente
        ):

            flash(
                'Todos los campos son obligatorios',
                'error'
            )

            return redirect(
                url_for('consulta.create')
            )

        try:

            fecha = datetime.strptime(
                fecha_str,
                '%Y-%m-%d'
            )

        except ValueError:

            flash(
                'Formato de fecha inválido',
                'error'
            )

            return redirect(
                url_for('consulta.create')
            )

        consulta = Consulta(
            fecha=fecha,
            diagnostico=diagnostico,
            tratamiento=tratamiento,
            id_medico=int(id_medico),
            id_paciente=int(id_paciente)
        )

        db.session.add(consulta)
        db.session.commit()

        flash(
            'Consulta registrada exitosamente',
            'success'
        )

        return redirect(
            url_for('consulta.list')
        )

    return render_template(
        'consultas/create.html',
        medicos=medicos,
        pacientes=pacientes
    )

# =========================================
# EDITAR
# =========================================

@consulta_bp.route(
    '/editar/<int:id>',
    methods=['GET', 'POST']
)
def edit(id):

    consulta = Consulta.query.get_or_404(id)

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == 'POST':

        fecha_str = request.form.get('fecha')

        consulta.diagnostico = request.form.get(
            'diagnostico'
        )

        consulta.tratamiento = request.form.get(
            'tratamiento'
        )

        consulta.id_medico = int(
            request.form.get('id_medico')
        )

        consulta.id_paciente = int(
            request.form.get('id_paciente')
        )

        # VALIDACIONES

        if (
            not fecha_str or
            not consulta.diagnostico or
            not consulta.tratamiento
        ):

            flash(
                'Todos los campos son obligatorios',
                'error'
            )

            return redirect(
                url_for(
                    'consulta.edit',
                    id=id
                )
            )

        try:

            consulta.fecha = datetime.strptime(
                fecha_str,
                '%Y-%m-%d'
            )

        except ValueError:

            flash(
                'Formato de fecha inválido',
                'error'
            )

            return redirect(
                url_for(
                    'consulta.edit',
                    id=id
                )
            )

        db.session.commit()

        flash(
            'Consulta actualizada exitosamente',
            'success'
        )

        return redirect(
            url_for('consulta.list')
        )

    return render_template(
        'consultas/edit.html',
        consulta=consulta,
        medicos=medicos,
        pacientes=pacientes
    )

# =========================================
# ELIMINAR
# =========================================

@consulta_bp.route('/delete/<int:id>')
def delete(id):

    consulta = Consulta.query.get_or_404(id)

    db.session.delete(consulta)
    db.session.commit()

    flash(
        'Consulta eliminada exitosamente',
        'success'
    )

    return redirect(
        url_for('consulta.list')
    )

# =========================================
# FILTRAR
# =========================================

@consulta_bp.route(
    '/filtrar',
    methods=['GET', 'POST']
)
def filtrar():

    consultas = []

    fecha_inicio = None
    fecha_fin = None

    if request.method == 'POST':

        fecha_inicio_str = request.form.get(
            'fecha_inicio'
        )

        fecha_fin_str = request.form.get(
            'fecha_fin'
        )

        if fecha_inicio_str:

            fecha_inicio = datetime.strptime(
                fecha_inicio_str,
                '%Y-%m-%d'
            )

        if fecha_fin_str:

            fecha_fin = datetime.strptime(
                fecha_fin_str,
                '%Y-%m-%d'
            )

        query = Consulta.query

        if fecha_inicio:

            query = query.filter(
                Consulta.fecha >= fecha_inicio
            )

        if fecha_fin:

            query = query.filter(
                Consulta.fecha <= fecha_fin
            )

        consultas = query.all()

    return render_template(
        'consultas/filtrar.html',
        consultas=consultas,
        fecha_inicio=fecha_inicio,
        fecha_fin=fecha_fin
    )