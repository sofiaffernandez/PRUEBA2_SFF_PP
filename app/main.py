from fastapi import FastAPI
from app.config.db import Base, engine
from app.routers import incidencias, auth

# Crear las tablas en la base de datos (si no existen)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Incidencias",
    description="API RESTful para la gestión de incidencias de soporte técnico",
    version="1.0.0",
)

# Registrar routers
app.include_router(incidencias.router)
app.include_router(auth.router)


@app.get("/", tags=["Root"])
def root():
    """Endpoint raíz de la API."""
    return {"mensaje": "API de Incidencias funcionando correctamente"}