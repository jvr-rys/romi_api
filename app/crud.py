from sqlalchemy.orm import Session
from . import models, schemas

def crear_paciente(db: Session, paciente: schemas.CrearPaciente):
    db_paciente = models.Paciente(
        nombre=paciente.nombre,
        edad=paciente.edad,
        sintomas=paciente.sintomas
    )
    db.add(db_paciente)
    db.commit()
    db.refresh(db_paciente)
    return db_paciente

def obtener_pacientes(db: Session, paciente_id: int):
    return db.query(models.Paciente).filter(models.Paciente.id == paciente_id).first()

def obtener_todos_pacientes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Paciente).offset(skip).limit(limit).all()
