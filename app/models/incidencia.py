from sqlalchemy import Column, Integer, String, Text
from app.config.db import Base


class Incidencia(Base):
    """Modelo SQLAlchemy para la tabla incidencias."""
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    titulo = Column(String(150), nullable=False)
    descripcion = Column(Text, nullable=False)
    prioridad = Column(String(20), nullable=False)
    estado = Column(String(20), nullable=False)
