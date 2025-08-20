from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.types import JSON
from .database import Base

class Paciente(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    edad = Column(Integer)
    sintomas = Column(JSON)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())
