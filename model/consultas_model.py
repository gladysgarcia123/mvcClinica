# =========================================
# model/consulta_model.py
# =========================================

from database import db

class Consulta(db.Model):

    __tablename__ = 'consultas'

    id = db.Column(db.Integer, primary_key=True)

    fecha = db.Column(
        db.String(50),
        nullable=False
    )

    diagnostico = db.Column(
        db.String(200),
        nullable=False
    )

    tratamiento = db.Column(
        db.String(200),
        nullable=False
    )

    id_medico = db.Column(
        db.Integer,
        db.ForeignKey('medicos.id'),
        nullable=False
    )

    id_paciente = db.Column(
        db.Integer,
        db.ForeignKey('pacientes.id'),
        nullable=False
    )

    # ======================================
    # RELACIONES
    # ======================================

    medico = db.relationship(
    'Medico',
    back_populates='consultas'
)

    paciente = db.relationship(
    'Paciente',
    back_populates='consultas'
)

    # ======================================
    # CONSTRUCTOR
    # ======================================

def __init__(
        self,
        fecha,
        diagnostico,
        tratamiento,
        id_medico,
        id_paciente
    ):

        self.fecha = fecha
        self.diagnostico = diagnostico
        self.tratamiento = tratamiento
        self.id_medico = id_medico
        self.id_paciente = id_paciente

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

        return Consulta.query.all()

    # ======================================
    # GET BY ID
    # ======================================

@staticmethod
def get_by_id(id):

        return Consulta.query.get(id)

    # ======================================
    # UPDATE
    # ======================================

def update(
        self,
        fecha=None,
        diagnostico=None,
        tratamiento=None,
        id_medico=None,
        id_paciente=None
    ):

        if fecha:
            self.fecha = fecha

        if diagnostico:
            self.diagnostico = diagnostico

        if tratamiento:
            self.tratamiento = tratamiento

        if id_medico:
            self.id_medico = id_medico

        if id_paciente:
            self.id_paciente = id_paciente

        db.session.commit()

    # ======================================
    # DELETE
    # ======================================

def delete(self):

        db.session.delete(self)
        db.session.commit()