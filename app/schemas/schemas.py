from pydantic import BaseModel
from typing import Optional


class IncidenciaBase(BaseModel):
    titulo: str
    descripcion: str
    prioridad: str
    estado: str


class IncidenciaCreate(IncidenciaBase):
    """Esquema para crear una nueva incidencia."""
    pass


class IncidenciaResponse(IncidenciaBase):
    """Esquema de respuesta con el id incluido."""
    id: int

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    """Esquema para la petición de login."""
    username: str
    password: str


class TokenResponse(BaseModel):
    """Esquema de respuesta del token JWT."""
    access_token: str
    token_type: str


class UsuarioResponse(BaseModel):
    """Esquema de respuesta con información del usuario autenticado."""
    username: str
    mensaje: str
