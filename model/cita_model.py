from database import db
from datetime import datetime


class Cita(db.Model):

    __tablename__ = 'citas'

    # ======================================
    # CAMPOS
    # ======================================

    id = db.Column(db.Integer, primary_key=True)

    fecha_hora = db.Column(
        db.DateTime,
        nullable=False
    )

    motivo = db.Column(
        db.Text,
        nullable=False
    )

    estado = db.Column(
        db.String(20),
        default='Pendiente'
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # ======================================
    # FOREIGN KEYS
    # ======================================

    medico_id = db.Column(
        db.Integer,
        db.ForeignKey('medicos.id'),
        nullable=False
    )

    paciente_id = db.Column(
        db.Integer,
        db.ForeignKey('pacientes.id'),
        nullable=False
    )

    # ======================================
    # RELACIONES
    # ======================================

    medico = db.relationship(
        'Medico',
        backref='citas'
    )

    paciente = db.relationship(
        'Paciente',
        backref='citas'
    )

    # ======================================
    # CONSTRUCTOR
    # ======================================

    def __init__(
        self,
        fecha_hora,
        motivo,
        medico_id,
        paciente_id,
        estado='Pendiente'
    ):

        self.fecha_hora = fecha_hora
        self.motivo = motivo
        self.medico_id = medico_id
        self.paciente_id = paciente_id
        self.estado = estado

    # ======================================
    # SAVE
    # ======================================

    def save(self):

        db.session.add(self)
        db.session.commit()

    # ======================================
    # GET ALL
    # ======================================

    @staticmethod
    def get_all():

        return Cita.query.all()

    # ======================================
    # GET BY ID
    # ======================================

    @staticmethod
    def get_by_id(id):

        return Cita.query.get(id)

    # ======================================
    # UPDATE
    # ======================================

    def update(
        self,
        fecha_hora=None,
        motivo=None,
        estado=None,
        medico_id=None,
        paciente_id=None
    ):

        if fecha_hora:
            self.fecha_hora = fecha_hora

        if motivo:
            self.motivo = motivo

        if estado:
            self.estado = estado

        if medico_id:
            self.medico_id = medico_id

        if paciente_id:
            self.paciente_id = paciente_id

        db.session.commit()

    # ======================================
    # DELETE
    # ======================================

    def delete(self):

        db.session.delete(self)
        db.session.commit()

    # ======================================
    # TO DICT
    # ======================================

    def to_dict(self):

        return {
            'id': self.id,
            'fecha_hora': self.fecha_hora.strftime('%Y-%m-%d %H:%M'),
            'motivo': self.motivo,
            'estado': self.estado,
            'medico': self.medico.nombre if self.medico else None,
            'paciente': self.paciente.nombre if self.paciente else None,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M')
        }