# Imagen base ligera de Python
FROM python:3.10-slim

# Crear directorio de trabajo
WORKDIR /app

# Copiar archivo de dependencias
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fuente y config
COPY ./app ./app
COPY gunicorn_conf.py .

# Exponer el puerto interno de FastAPI
EXPOSE 8000

# Usar Gunicorn con UvicornWorker (ASGI compatible)
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-c", "gunicorn_conf.py", "app.main:app"]
