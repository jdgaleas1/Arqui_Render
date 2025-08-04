import pg from 'pg'

const { Pool } = pg

export const pool = new Pool({
  user: 'postgres',
  host: 'db',
  database: 'analyticoresystem',
  password: 'postgres',
  port: 5432
})
