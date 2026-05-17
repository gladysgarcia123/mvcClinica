from flask import Flask, request
from controllers import medico_controllers, paciente_controllers, consulta_controllers, cita_controllers

from database import db


app = Flask(__name__)

# Configuración
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///medico.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(medico_controllers.medico_bp)
app.register_blueprint( paciente_controllers.paciente_bp)
app.register_blueprint(consulta_controllers.consulta_bp)
app.register_blueprint(cita_controllers.cita_bp)

 

app.secret_key = 'mi-clave-secreta-para-flash-messages-2026'

@app.context_processor
def inject_active_path():

    def is_active(path):
        return 'active' if request.path == path else ''

    return dict(is_active=is_active)

@app.route("/")
def home():
    return "<h1>Consultas médicas</h1>"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)