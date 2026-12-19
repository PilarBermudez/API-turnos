from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from turnos import (
    turnos,
    registrar_turno,
    consultar_turno,
    modificar_turno,
    cancelar_turno
)


router = APIRouter()


class Turno(BaseModel):
    paciente: str
    dni: str
    especialidad: str
    medico: str
    fecha: str
    hora: str


class ModificacionTurno(BaseModel):
    nueva_fecha: str
    nueva_hora: str


# 1: Registrar turno

@router.post("/alta_turno", status_code=201)
def alta_turno(id_turno: int, datos: Turno):

    resultado = registrar_turno(
        turnos,
        id_turno,
        datos.paciente,
        datos.dni,
        datos.especialidad,
        datos.medico,
        datos.fecha,
        datos.hora
    )

    if not resultado:
        raise HTTPException(
            status_code=400,
            detail="El turno ya se encuentra registrado"
        )

    return {
        "mensaje": "Turno registrado correctamente",
        "id_turno": id_turno,
        "datos": turnos[id_turno]
    }


# 2: Consultar turno

@router.get("/consultar_turno/{id_turno}")
def obtener_turno(id_turno: int):

    resultado = consultar_turno(turnos, id_turno)

    if resultado is None:
        raise HTTPException(
            status_code=404,
            detail="Turno no encontrado"
        )

    return {
        "mensaje": "Turno encontrado",
        "id_turno": id_turno,
        "datos": resultado
    }


# 3: Modificar turno

@router.put("/modificar_turno/{id_turno}")
def actualizar_turno(id_turno: int, datos: ModificacionTurno):

    resultado = modificar_turno(
        turnos,
        id_turno,
        datos.nueva_fecha,
        datos.nueva_hora
    )

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Turno no encontrado o no se puede modificar"
        )

    return {
        "mensaje": "Turno modificado correctamente",
        "id_turno": id_turno,
        "datos": turnos[id_turno]
    }


# 4: Cancelar turno

@router.delete("/cancelar_turno/{id_turno}")
def eliminar_turno(id_turno: int):

    resultado = cancelar_turno(turnos, id_turno)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Turno no encontrado o ya cancelado"
        )

    return {
        "mensaje": "Turno cancelado correctamente",
        "id_turno": id_turno
    }