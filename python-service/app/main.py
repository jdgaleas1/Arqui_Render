from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app import database, models, crud
from fastapi.middleware.cors import CORSMiddleware
import time
import sqlalchemy

app = FastAPI()

# Permitir llamadas desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Espera a que la DB esté disponible y crea las tablas si no existen
for i in range(10):
    try:
        from app import models, database
        # 🔧 FIX: Usar checkfirst=True para evitar errores si ya existe
        models.Base.metadata.create_all(bind=database.engine, checkfirst=True)
        print("✅ Base de datos conectada y tablas verificadas")
        break
    except sqlalchemy.exc.OperationalError as e:
        print(f"⏳ Esperando a que la base de datos esté lista... intento {i+1}/10")
        time.sleep(2)
    except sqlalchemy.exc.IntegrityError as e:
        # 🔧 FIX: Manejar errores de integridad específicamente
        print(f"⚠️  Advertencia: {e}")
        print("🔄 Las tablas posiblemente ya existen, continuando...")
        break
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        if i == 9:  # último intento
            raise e
        time.sleep(2)

class TextoEntrada(BaseModel):
    texto: str

@app.post("/submit")
def submit_text(data: TextoEntrada, db: Session = Depends(database.get_db)):
    """🔧 FIX: Usar Depends() para inyección de dependencias"""
    if not data.texto.strip():
        raise HTTPException(status_code=400, detail="Texto vacío")

    # Crear trabajo en estado PENDIENTE
    nuevo_job = crud.crear_job(db, data.texto)

    # Llamar al servicio de análisis (interno)
    try:
        import requests
        response = requests.post("http://node-analysis:3001/analyze", json={
            "jobId": nuevo_job.id,
            "texto": nuevo_job.texto
        }, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"⚠️  Error llamando al analizador: {e}")
        raise HTTPException(status_code=500, detail=f"Error llamando al analizador: {e}")

    return {"jobId": nuevo_job.id}

@app.get("/result/{job_id}")
def get_result(job_id: int, db: Session = Depends(database.get_db)):
    """🔧 FIX: Usar Depends() para inyección de dependencias"""
    job = crud.obtener_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job no encontrado")

    return {
        "jobId": job.id,
        "estado": job.estado,
        "sentimiento": job.sentimiento,
        "palabras_clave": job.palabras_clave
    }

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "python-submission-service"}

@app.get("/docs")
def get_docs():
    """Endpoint adicional para documentación automática"""
    return {"message": "Visita /docs para la documentación interactiva"}