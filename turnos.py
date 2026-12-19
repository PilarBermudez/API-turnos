# Diccionario de turnos

turnos = {
    1: {
        "paciente": "Sergio Cardozo",
        "dni": "1234",
        "especialidad": "Cardiologia",
        "medico": "Dr. Leo",
        "fecha": "2026-11-10",
        "hora": "10:30",
        "estado": "confirmado"
    },

    2: {
        "paciente": "Maria Toha",
        "dni": "5678",
        "especialidad": "Dermatologia",
        "medico": "Dra. Lopez",
        "fecha": "2026-11-11",
        "hora": "11:00",
        "estado": "confirmado"
    },

    3: {
        "paciente": "Damian Tucci",
        "dni": "4321",
        "especialidad": "Pediatria",
        "medico": "Dr. Fernandez",
        "fecha": "2026-11-12",
        "hora": "09:00",
        "estado": "confirmado"
    },

    4: {
        "paciente": "Adriana Lopez",
        "dni": "8765",
        "especialidad": "Traumatologia",
        "medico": "Dra. Sanchez",
        "fecha": "2026-11-13",
        "hora": "14:30",
        "estado": "confirmado"
    }
}


# 1: Registrar turno

def registrar_turno(turnos, id_turno, paciente, dni,
                    especialidad, medico, fecha, hora):

    if id_turno in turnos:
        return False

    turnos[id_turno] = {
        "paciente": paciente,
        "dni": dni,
        "especialidad": especialidad,
        "medico": medico,
        "fecha": fecha,
        "hora": hora,
        "estado": "confirmado"
    }

    return True


# 2: Consultar turno

def consultar_turno(turnos, id_turno):

    turno = turnos.get(id_turno)

    if turno is not None:
        return turno

    return None


# 3: Modificar turno

def modificar_turno(turnos, id_turno, nueva_fecha, nueva_hora):

    if id_turno in turnos:

        if turnos[id_turno]["estado"] == "confirmado":

            turnos[id_turno]["fecha"] = nueva_fecha
            turnos[id_turno]["hora"] = nueva_hora

            return True

    return False


# 4: Cancelar turno

def cancelar_turno(turnos, id_turno):

    if id_turno in turnos:

        if turnos[id_turno]["estado"] == "confirmado":

            turnos[id_turno]["estado"] = "cancelado"

            return True

    return False