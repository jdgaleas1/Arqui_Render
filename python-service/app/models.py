from sqlalchemy import Column, Integer, String, Text, ARRAY, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    texto = Column(Text, nullable=False)
    estado = Column(String(20), default="PENDIENTE")
    sentimiento = Column(String(20), nullable=True)
    palabras_clave = Column(ARRAY(Text), nullable=True)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())
