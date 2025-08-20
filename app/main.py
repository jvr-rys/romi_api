from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="API de Pacientes", description="API para gestionar pacientes y sus síntomas")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/pacientes/", response_model=schemas.LeerPaciente)
def crear_paciente_endpoint(paciente: schemas.CrearPaciente, db: Session = Depends(get_db)):
    return crud.crear_paciente(db=db, paciente=paciente)

@app.get("/pacientes/", response_model=list[schemas.LeerPaciente])
def listar_pacientes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.obtener_todos_pacientes(db=db, skip=skip, limit=limit)

@app.get("/pacientes/{paciente_id}", response_model=schemas.LeerPaciente)
def obtener_paciente_endpoint(paciente_id: int, db: Session = Depends(get_db)):
    db_paciente = crud.obtener_pacientes(db=db, paciente_id=paciente_id)
    if not db_paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return db_paciente
