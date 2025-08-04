/node-analysis
│
├── app.js
├── package.json
├── Dockerfile
└── db.js


app.js = Archivo principal. Define el servidor Express, expone el endpoint /analyze y contiene la lógica para:
- Marcar un jobId como PROCESANDO
- Calcular el sentimiento con sentiment
- Extraer keywords con keyword-extractor
- Guardar resultados en PostgreSQL y marcar como COMPLETADO.

package.json = Define el proyecto Node.js, sus dependencias (express, pg, sentiment, etc.) y los scripts de ejecución.

db.js =	Configura la conexión a la base de datos PostgreSQL utilizando pg.Pool. Exporta un pool reutilizable en las consultas.

Dockerfile = Construye la imagen Docker para este microservicio. Instala Node.js, las dependencias y ejecuta app.js.