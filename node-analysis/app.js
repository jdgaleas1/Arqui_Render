import express from 'express'
import Sentiment from 'sentiment'
import keyword_extractor from 'keyword-extractor'
import { Pool } from 'pg'
import { pool } from './db.js'

const app = express()
const sentiment = new Sentiment()

app.use(express.json())

app.post('/analyze', async (req, res) => {
  const { jobId, texto } = req.body

  if (!jobId || !texto) {
    return res.status(400).json({ error: 'Falta jobId o texto' })
  }

  try {
    // Marcar como PROCESANDO
    await pool.query(`UPDATE jobs SET estado = 'PROCESANDO' WHERE id = $1`, [jobId])

    // Análisis de sentimiento
    const result = sentiment.analyze(texto)
    const sentimiento = result.score > 0 ? 'positivo' : result.score < 0 ? 'negativo' : 'neutral'

    // Palabras clave
    const keywords = keyword_extractor.extract(texto, {
      language: 'spanish',
      remove_digits: true,
      return_changed_case: true,
      remove_duplicates: true
    })

    // Guardar en DB
    await pool.query(
      `UPDATE jobs SET estado = 'COMPLETADO', sentimiento = $1, palabras_clave = $2 WHERE id = $3`,
      [sentimiento, keywords, jobId]
    )

    return res.json({ mensaje: 'Análisis completado', sentimiento, keywords })
  } catch (err) {
    console.error('Error:', err)
    return res.status(500).json({ error: 'Fallo en análisis' })
  }
})

app.listen(3001, () => {
  console.log('Análisis escuchando en puerto 3001')
})
