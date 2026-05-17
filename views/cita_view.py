from flask import render_template


# =========================
# LISTAR CITAS
# =========================
def list(citas):

    return render_template(
        'citas/index.html',
        citas=citas
    )


# =========================
# CREAR CITA
# =========================
def create(
    medicos,
    pacientes
):

    return render_template(
        'citas/create.html',
        medicos=medicos,
        pacientes=pacientes
    )


# =========================
# EDITAR CITA
# =========================
def edit(
    cita,
    medicos,
    pacientes
):

    return render_template(
        'citas/edit.html',
        cita=cita,
        medicos=medicos,
        pacientes=pacientes
    )


# =========================
# DETALLE CITA
# =========================
def detail(cita):

    return render_template(
        'citas/detail.html',
        cita=cita
    )