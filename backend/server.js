const express = require('express');
const { Pool } = require('pg');
const app = express();
app.use(express.json());
const pool = new Pool({
  host: process.env.DB_HOST || 'postgres',
  user: 'visio', password: 'visio123', database: 'visiospark'
});
async function init() {
  for (let i = 0; i < 30; i++) {
    try {
      await pool.query('CREATE TABLE IF NOT EXISTS registrations(id SERIAL PRIMARY KEY, name TEXT, email TEXT, event TEXT)');
      return;
    } catch (e) { await new Promise(r => setTimeout(r, 2000)); }
  }
}
init();
app.get('/api/health', (req, res) => res.json({ status: 'ok' }));
app.get('/api/registrations', async (req, res) => {
  const r = await pool.query('SELECT * FROM registrations ORDER BY id DESC');
  res.json(r.rows);
});
app.post('/api/register', async (req, res) => {
  const { name, email, event } = req.body;
  await pool.query('INSERT INTO registrations(name,email,event) VALUES($1,$2,$3)', [name, email, event]);
  res.json({ message: 'Registered' });
});
app.listen(3000, () => console.log('backend on 3000'));
