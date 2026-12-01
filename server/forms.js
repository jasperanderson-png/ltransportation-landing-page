// Form handler for the Legacy Transportation website (replaces Netlify Forms).
// No dependencies: Node 18+ built-ins only. Runs as the systemd service "legacy-forms",
// listening on 127.0.0.1 only; Caddy forwards /api/forms* to it.
//
//   POST /api/forms        save a "quote" or "driver-application" submission, then redirect to /thanks
//   GET  /api/forms/leads  list submissions (Caddy protects this path with a password)
//
// Submissions are appended, one JSON object per line, to $DATA_DIR/submissions.jsonl.

const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = Number(process.env.PORT || 8790);
const DATA_DIR = process.env.DATA_DIR || '/var/lib/legacy-forms';
const FILE = path.join(DATA_DIR, 'submissions.jsonl');
const FORMS = new Set(['quote', 'driver-application']);
const MAX_BODY = 20 * 1024;
const MAX_FIELD = 5000;

fs.mkdirSync(DATA_DIR, { recursive: true });

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function readBody(req) {
  return new Promise((resolve, reject) => {
    let size = 0, over = false; const chunks = [];
    req.on('data', (c) => {
      size += c.length;
      if (size > MAX_BODY) { over = true; chunks.length = 0; return; } // drain the rest, keep nothing
      chunks.push(c);
    });
    req.on('end', () => over ? reject(Object.assign(new Error('too large'), { status: 413 })) : resolve(Buffer.concat(chunks).toString('utf8')));
    req.on('error', reject);
  });
}

function send(res, status, body, type = 'text/plain; charset=utf-8', extra = {}) {
  res.writeHead(status, { 'Content-Type': type, 'Cache-Control': 'no-store', ...extra });
  res.end(body);
}

async function handleSubmit(req, res) {
  const raw = await readBody(req);
  const params = new URLSearchParams(raw);
  const form = params.get('form-name');
  if (!FORMS.has(form)) return send(res, 400, 'Unknown form');

  // Honeypot: real people never fill this hidden field. Pretend success so bots don't retry.
  if (params.get('bot-field')) return send(res, 303, '', undefined, { Location: '/thanks' });

  const fields = {};
  for (const [k, v] of params) {
    if (k === 'form-name' || k === 'bot-field') continue;
    fields[k.slice(0, 100)] = v.slice(0, MAX_FIELD);
  }
  const entry = {
    at: new Date().toISOString(),
    form,
    ip: req.headers['x-forwarded-for'] || req.socket.remoteAddress,
    fields,
  };
  fs.appendFileSync(FILE, JSON.stringify(entry) + '\n');
  console.log(`saved ${form} submission`);
  // 303 sends browsers without JavaScript to the thank-you page; main.js's fetch follows it too.
  send(res, 303, '', undefined, { Location: '/thanks' });
}

function handleLeads(req, res) {
  let rows = [];
  try {
    rows = fs.readFileSync(FILE, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l)).reverse();
  } catch (e) { if (e.code !== 'ENOENT') throw e; }
  const cards = rows.map((r) => `<section><h2>${esc(r.form === 'quote' ? 'Quote request' : 'Driver application')}
<time>${esc(new Date(r.at).toLocaleString('en-US', { timeZone: 'America/New_York' }))} ET</time></h2>
<dl>${Object.entries(r.fields).filter(([, v]) => v !== '').map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl></section>`).join('');
  send(res, 200, `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Form submissions</title><style>
body{font:15px/1.5 system-ui,sans-serif;margin:0 auto;max-width:860px;padding:24px 16px;background:#F5F3EE;color:#0F1411}
section{background:#fff;border:1px solid #ddd;border-radius:8px;padding:16px 20px;margin:0 0 16px}
h2{font-size:17px;margin:0 0 10px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
time{font-weight:400;color:#5A625D;font-size:14px}dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 16px;margin:0}
dt{color:#5A625D}dd{margin:0;white-space:pre-wrap;overflow-wrap:anywhere}</style></head><body>
<h1>Form submissions (${rows.length})</h1>${cards || '<p>No submissions yet.</p>'}</body></html>`, 'text/html; charset=utf-8');
}

http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, 'http://localhost');
    if (req.method === 'POST' && url.pathname === '/api/forms') return await handleSubmit(req, res);
    if (req.method === 'GET' && url.pathname === '/api/forms/leads') return handleLeads(req, res);
    send(res, 404, 'Not found');
  } catch (e) {
    if (e.status !== 413) console.error(e);
    if (!res.headersSent) send(res, e.status || 500, 'Error');
  }
}).listen(PORT, '127.0.0.1', () => console.log(`legacy-forms listening on 127.0.0.1:${PORT}`));
