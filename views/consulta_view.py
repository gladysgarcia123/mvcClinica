# =========================================
# views/consulta_view.py
# =========================================

from flask import render_template

# =========================================
# INDEX
# =========================================
def list(consultas):

    return render_template(
        'consultas/index.html',
        consultas=consultas
    )

# =========================================
# CREATE
# =========================================
def create(medicos, pacientes):

    return render_template(
        'consultas/create.html',
        medicos=medicos,
        pacientes=pacientes
    )

# =========================================
# EDIT
# =========================================
def edit(consulta, medicos, pacientes):

    return render_template(
        'consultas/edit.html',
        consulta=consulta,
        medicos=medicos,
        pacientes=pacientes
    )