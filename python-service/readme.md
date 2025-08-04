/python-service
│
├── app/
│   ├── main.py            # Entrypoint FastAPI
│   ├── models.py          # Definición ORM (SQLAlchemy)
│   ├── database.py        # Conexión a PostgreSQL
│   └── crud.py            # Operaciones sobre la DB
│
├── requirements.txt       # Dependencias
├── Dockerfile             # Imagen para FastAPI + Gunicorn
└── gunicorn_conf.py       # Configuración Gunicorn


requerimientos:
fastapi
fastapi
uvicorn
gunicorn
psycopg2-binary
sqlalchemy
requests
