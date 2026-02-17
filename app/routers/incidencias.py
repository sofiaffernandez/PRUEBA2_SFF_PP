from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.config.db import get_db
from app.models.incidencia import Incidencia
from app.schemas.schemas import IncidenciaCreate, IncidenciaResponse
from app.auth.jwt_auth import verificar_token

router = APIRouter()


@router.get("/incidencias", response_model=List[IncidenciaResponse], tags=["Incidencias"])
def obtener_incidencias(db: Session = Depends(get_db)):
    """Devuelve el listado completo de incidencias (público)."""
    incidencias = db.query(Incidencia).all()
    return incidencias


@router.post("/incidencias", response_model=IncidenciaResponse, status_code=201, tags=["Incidencias"])
def crear_incidencia(
    incidencia: IncidenciaCreate,
    db: Session = Depends(get_db),
    username: str = Depends(verificar_token),
):
    """Crea una nueva incidencia (requiere autenticación JWT)."""
    nueva = Incidencia(
        titulo=incidencia.titulo,
        descripcion=incidencia.descripcion,
        prioridad=incidencia.prioridad,
        estado=incidencia.estado,
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva
