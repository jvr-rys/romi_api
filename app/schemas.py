from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

class CrearPaciente(BaseModel):
    nombre: str = Field(..., example="Juan Perez")
    edad: int = Field(..., ge=0, example=30)
    sintomas: List[str] = Field(..., example=["Fiebre", "Tos"])

class LeerPaciente(BaseModel):
    id: int
    nombre: str
    edad: int
    sintomas: List[str]
    creado_en: datetime

    class Config:
        orm_mode = True
