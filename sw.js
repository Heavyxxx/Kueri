// Guarda Kueri en el teléfono para que funcione sin internet.
// herramientas/publicar.py cambia VERSION y BASE cada vez que se publica.
const VERSION = 'kueri-cdb62d87';
const BASE = ["./", "index.html", "manifest.webmanifest", "app/estilo.css?v=ca9d26ee", "app/motor.js?v=cc7d9518", "app/python.js?v=8fa51a74", "app/pydatos.js?v=12101a5f", "app/pynum.js?v=ecb6c0b6", "app/graficas.js?v=2b280bfb", "app/hoja.js?v=7aeb6e95", "app/xl.js?v=bb0d64fb", "app/consola.js?v=270f6233", "app/terminal.js?v=6393e547", "app/sonido.js?v=5e1bec7b", "app/app.js?v=72eafd67", "contenido/indice.json", "contenido/sql-basico.json", "contenido/sql-intermedio.json", "contenido/sql-avanzado.json", "contenido/python-basico.json", "contenido/python-intermedio.json", "contenido/python-avanzado.json", "contenido/estadistica-basico.json", "contenido/estadistica-intermedio.json", "contenido/estadistica-avanzado.json", "contenido/excel-basico.json", "contenido/excel-intermedio.json", "contenido/excel-avanzado.json", "contenido/git-basico.json", "contenido/git-intermedio.json", "contenido/git-avanzado.json", "contenido/limpieza-basico.json", "contenido/limpieza-intermedio.json", "contenido/limpieza-avanzado.json", "iconos/icono-180.png", "iconos/icono-192.png", "iconos/icono-512.png"];

self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(BASE.map(u => new Request(u, {cache: 'no-cache'})))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys()
  .then(ks => Promise.all(ks.filter(k => k.startsWith('kueri-') && k !== VERSION && k !== 'kueri-letras').map(k => caches.delete(k))))
  .then(() => self.clients.claim())));

// Primero internet, para recibir lo nuevo; si no hay o tarda más de 4 segundos, la copia guardada.
async function reciente(req, clave) {
  const c = await caches.open(VERSION), copia = await c.match(clave);
  const red = fetch(req.url, {cache: 'no-cache'}).then(r => { if (r.ok) c.put(clave, r.clone()); return r; });
  if (!copia) return red;
  return Promise.race([red.then(r => r.ok ? r : copia), new Promise(s => setTimeout(s, 4000, copia))]).catch(() => copia);
}

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  // Tipografía: se guarda la primera vez que carga.
  if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    e.respondWith(caches.open('kueri-letras').then(async c => (await c.match(e.request)) || fetch(e.request).then(r => { c.put(e.request, r.clone()); return r; })));
    return;
  }
  if (url.origin !== location.origin) return;
  if (e.request.mode === 'navigate') { e.respondWith(reciente(e.request, 'index.html')); return; }
  if (url.pathname.includes('/contenido/')) { e.respondWith(reciente(e.request, e.request.url)); return; }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
});
