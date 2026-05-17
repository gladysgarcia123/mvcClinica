# =========================================
# models/paciente_model.py
# =========================================

from database import db

class Paciente(db.Model):

    __tablename__ = 'pacientes'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    edad = db.Column(db.Integer)
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(20))

    # =========================
    # CREATE
    # =========================
    #relacion con consultas
    consultas = db.relationship(
    'Consulta',
    back_populates='paciente'
)
    cita = db.relationship(
        'Cita', back_populates='paciente'
    )
    @staticmethod
    def create(nombre, edad, direccion, telefono):

        paciente = Paciente(
            nombre=nombre,
            edad=edad,
            direccion=direccion,
            telefono=telefono
        )

        db.session.add(paciente)
        db.session.commit()

    # =========================
    # GET ALL
    # =========================
    @staticmethod
    def get_all():
        return Paciente.query.all()

    # =========================
    # GET BY ID
    # =========================
    @staticmethod
    def get_by_id(id):
        return Paciente.query.get(id)

    # =========================
    # UPDATE
    # =========================
    @staticmethod
    def update(id, nombre, edad,
               direccion, telefono):

        paciente = Paciente.query.get(id)

        if paciente:

            paciente.nombre = nombre
            paciente.edad = edad
            paciente.direccion = direccion
            paciente.telefono = telefono

            db.session.commit()

    # =========================
    # DELETE
    # =========================
    @staticmethod
    def delete(id):

        paciente = Paciente.query.get(id)

        if paciente:

            db.session.delete(paciente)
            db.session.commit()