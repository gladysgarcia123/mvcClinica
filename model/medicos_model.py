from database import db
from werkzeug.security import generate_password_hash, check_password_hash


class Medico(db.Model):

    __tablename__ = 'medicos'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(25), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    especialidad = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    correo = db.Column(db.String(100))

    # ======================================
    # RELACION CON CONSULTAS
    # ======================================

    consultas = db.relationship(
    'Consulta',
    back_populates='medico'
)
    cita = db.relationship(
        'Cita', back_populates='medico'
    )


    # ======================================
    # CONSTRUCTOR
    # ======================================

    def __init__(
        self,
        nombre,
        username,
        password,
        especialidad,
        telefono,
        correo
    ):

        self.nombre = nombre
        self.username = username
        self.password = self.hash_password(password)
        self.especialidad = especialidad
        self.telefono = telefono
        self.correo = correo

    # ======================================
    # HASH PASSWORD
    # ======================================

    @staticmethod
    def hash_password(password):

        return generate_password_hash(password)

    # ======================================
    # VERIFY PASSWORD
    # ======================================

    def verify_password(self, password):

        return check_password_hash(
            self.password,
            password
        )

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

        return Medico.query.all()

    # ======================================
    # GET BY ID
    # ======================================

    @staticmethod
    def get_by_id(id):

        return Medico.query.get(id)

    # ======================================
    # UPDATE
    # ======================================

    def update(
        self,
        nombre=None,
        username=None,
        password=None,
        especialidad=None,
        telefono=None,
        correo=None
    ):

        if nombre:
            self.nombre = nombre

        if username:
            self.username = username

        if password:
            self.password = self.hash_password(password)

        if especialidad:
            self.especialidad = especialidad

        if telefono:
            self.telefono = telefono

        if correo:
            self.correo = correo

        db.session.commit()

    # ======================================
    # DELETE
    # ======================================

    def delete(self):

        db.session.delete(self)
        db.session.commit()