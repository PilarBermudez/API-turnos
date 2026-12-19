from fastapi import FastAPI
from rutas import router

app = FastAPI(
    title="Sistema de Gestion de Turnos Medicos",
    description="API REST para administrar turnos medicos",
    version="1.0"
)

# Incorporar las rutas de turnos
app.include_router(router)