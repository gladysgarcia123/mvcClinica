from flask import render_template


# =========================
# LISTAR MÉDICOS
# =========================
def list(medicos):
    return render_template(
        'medicos/index.html',
        medicos=medicos
    )


# =========================
# CREAR MÉDICO
# =========================
def create():
    return render_template(
        'medicos/create.html'
    )


# =========================
# EDITAR MÉDICO
# =========================
def edit(medico):
    return render_template(
        'medicos/edit.html',
        medico=medico
    )


