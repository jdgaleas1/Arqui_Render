from sqlalchemy.orm import Session
from app import models

def crear_job(db: Session, texto: str):
    """Crear un nuevo job en la base de datos"""
    nuevo = models.Job(texto=texto, estado="PENDIENTE")
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def obtener_job(db: Session, job_id: int):
    """Obtener un job por su ID"""
    return db.query(models.Job).filter(models.Job.id == job_id).first()

def actualizar_job_estado(db: Session, job_id: int, estado: str):
    """Actualizar solo el estado de un job"""
    job = db.query(models.Job).filter(models.Job.id == job_id).first()
    if job:
        job.estado = estado
        db.commit()
        db.refresh(job)
    return job