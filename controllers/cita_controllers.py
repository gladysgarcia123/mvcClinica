from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from database import db
from model.cita_model import Cita
from model.medicos_model import Medico
from model.paciente_model import Paciente
from datetime import datetime, timedelta

cita_bp = Blueprint('cita', __name__, url_prefix='/citas')

@cita_bp.route('/')
def index():
    citas = Cita.query.order_by(Cita.fecha_hora).all()
    return render_template('citas/index.html', citas=citas)

@cita_bp.route('/agenda')
def agenda():
    """Vista de agenda/calendario"""
    medicos = Medico.query.all()
    return render_template('citas/agenda.html', medicos=medicos)

@cita_bp.route('/api/citas')
def api_citas():
    """API para obtener citas en formato JSON (para calendario)"""
    citas = Cita.query.all()
    eventos = []
    for cita in citas:
        eventos.append({
            'id': cita.id_cita,
            'title': f"{cita.paciente.nombre} - {cita.medico.nombre}",
            'start': cita.fecha_hora.strftime('%Y-%m-%dT%H:%M:%S'),
            'end': (cita.fecha_hora + timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M:%S'),
            'color': 'green' if cita.estado == 'Confirmada' else 'orange' if cita.estado == 'Pendiente' else 'red',
            'estado': cita.estado
        })
    return jsonify(eventos)

@cita_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    
    if request.method == 'POST':
        fecha_str = request.form.get('fecha')
        hora_str = request.form.get('hora')
        motivo = request.form.get('motivo')
        id_medico = request.form.get('id_medico')
        id_paciente = request.form.get('id_paciente')
        estado = request.form.get('estado', 'Pendiente')
        
        if not fecha_str or not hora_str or not motivo or not id_medico or not id_paciente:
            flash('Todos los campos son obligatorios', 'error')
            return redirect(url_for('cita.crear'))
        
        try:
            fecha_hora = datetime.strptime(f"{fecha_str} {hora_str}", '%Y-%m-%d %H:%M')
        except ValueError:
            flash('Formato de fecha/hora inválido', 'error')
            return redirect(url_for('cita.crear'))
        
        # Verificar disponibilidad del médico
        cita_existente = Cita.query.filter_by(
            id_medico=int(id_medico),
            fecha_hora=fecha_hora,
            estado='Confirmada'
        ).first()
        
        if cita_existente:
            flash('El médico ya tiene una cita confirmada en ese horario', 'error')
            return redirect(url_for('cita.crear'))
        
        cita = Cita(
            fecha_hora=fecha_hora,
            motivo=motivo,
            estado=estado,
            id_medico=int(id_medico),
            id_paciente=int(id_paciente)
        )
        
        db.session.add(cita)
        db.session.commit()
        
        flash('Cita agendada exitosamente', 'success')
        return redirect(url_for('cita.index'))
    
    return render_template('citas/create.html', medicos=medicos, pacientes=pacientes)

@cita_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cita = Cita.query.get_or_404(id)
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    
    if request.method == 'POST':
        fecha_str = request.form.get('fecha')
        hora_str = request.form.get('hora')
        cita.motivo = request.form.get('motivo')
        cita.id_medico = int(request.form.get('id_medico'))
        cita.id_paciente = int(request.form.get('id_paciente'))
        cita.estado = request.form.get('estado')
        
        try:
            cita.fecha_hora = datetime.strptime(f"{fecha_str} {hora_str}", '%Y-%m-%d %H:%M')
        except ValueError:
            flash('Formato de fecha/hora inválido', 'error')
            return redirect(url_for('cita.edit', id=id))
        
        db.session.commit()
        flash('Cita actualizada exitosamente', 'success')
        return redirect(url_for('cita.index'))
    
    return render_template('citas/edit.html', cita=cita, medicos=medicos, pacientes=pacientes)

@cita_bp.route('/cambiar-estado/<int:id>/<estado>')
def cambiar_estado(id, estado):
    cita = Cita.query.get_or_404(id)
    cita.estado = estado
    db.session.commit()
    flash(f'Cita {estado}', 'success')
    return redirect(url_for('cita.index'))

@cita_bp.route('/eliminar/<int:id>')
def delete(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    flash('Cita eliminada exitosamente', 'success')
    return redirect(url_for('cita.index'))