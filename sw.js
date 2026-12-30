// Guarda Kueri en el teléfono para que funcione sin internet.
// herramientas/publicar.py cambia VERSION y BASE cada vez que se publica.
const VERSION = 'kueri-32112d88';
const BASE = ["./", "index.html", "manifest.webmanifest", "app/estilo.css?v=88b0bd93", "app/motor.js?v=f602264c", "app/python.js?v=a884ed46", "app/pydatos.js?v=42f4e989", "app/pynum.js?v=9e8a6aeb", "app/pyplot.js?v=404e80d0", "app/aprende.js?v=5fd41bb9", "app/taller.js?v=01806896", "app/redes.js?v=aa44724b", "app/graficas.js?v=c0d509dc", "app/hoja.js?v=7aeb6e95", "app/xl.js?v=bb0d64fb", "app/consola.js?v=270f6233", "app/terminal.js?v=6393e547", "app/sonido.js?v=5e1bec7b", "app/memoria.js?v=1ddab457", "app/app.js?v=323f62d5", "contenido/indice.json", "contenido/glosario.json", "contenido/guias.json", "contenido/practica.json", "contenido/misiones.json", "contenido/sql-basico.json", "contenido/sql-intermedio.json", "contenido/sql-avanzado.json", "contenido/python-basico.json", "contenido/python-intermedio.json", "contenido/python-avanzado.json", "contenido/estadistica-basico.json", "contenido/estadistica-intermedio.json", "contenido/estadistica-avanzado.json", "contenido/excel-basico.json", "contenido/excel-intermedio.json", "contenido/excel-avanzado.json", "contenido/git-basico.json", "contenido/git-intermedio.json", "contenido/git-avanzado.json", "contenido/limpieza-basico.json", "contenido/limpieza-intermedio.json", "contenido/limpieza-avanzado.json", "contenido/visualizacion-basico.json", "contenido/visualizacion-intermedio.json", "contenido/visualizacion-avanzado.json", "contenido/matematicas-basico.json", "contenido/matematicas-intermedio.json", "contenido/matematicas-avanzado.json", "contenido/ml-basico.json", "contenido/ml-intermedio.json", "contenido/ml-avanzado.json", "contenido/negocio-basico.json", "contenido/negocio-intermedio.json", "contenido/negocio-avanzado.json", "contenido/ingenieria-basico.json", "contenido/ingenieria-intermedio.json", "contenido/ingenieria-avanzado.json", "contenido/nube-basico.json", "contenido/nube-intermedio.json", "contenido/nube-avanzado.json", "contenido/dl-basico.json", "contenido/dl-intermedio.json", "contenido/dl-avanzado.json", "contenido/ia-basico.json", "contenido/ia-intermedio.json", "contenido/ia-avanzado.json", "contenido/etica-basico.json", "contenido/etica-intermedio.json", "contenido/etica-avanzado.json", "contenido/bases-basico.json", "contenido/bases-intermedio.json", "contenido/bases-avanzado.json", "contenido/nosql-basico.json", "contenido/nosql-intermedio.json", "contenido/nosql-avanzado.json", "contenido/tableros-basico.json", "contenido/tableros-intermedio.json", "contenido/tableros-avanzado.json", "contenido/conseguir-basico.json", "contenido/conseguir-intermedio.json", "contenido/conseguir-avanzado.json", "contenido/algoritmos-basico.json", "contenido/algoritmos-intermedio.json", "contenido/algoritmos-avanzado.json", "contenido/causas-basico.json", "contenido/causas-intermedio.json", "contenido/causas-avanzado.json", "contenido/series-basico.json", "contenido/series-intermedio.json", "contenido/series-avanzado.json", "contenido/optimizacion-basico.json", "contenido/optimizacion-intermedio.json", "contenido/optimizacion-avanzado.json", "contenido/produccion-basico.json", "contenido/produccion-intermedio.json", "contenido/produccion-avanzado.json", "contenido/mapas-basico.json", "contenido/mapas-intermedio.json", "contenido/mapas-avanzado.json", "iconos/icono-180.png", "iconos/icono-192.png", "iconos/icono-512.png"];

self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(BASE.map(u => new Request(u, {cache: 'no-cache'})))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys()
  .then(ks => Promise.all(ks.filter(k => k.startsWith('kueri-') && k !== VERSION && k !== 'kueri-letras').map(k => caches.delete(k))))
  .then(() => self.clients.claim())));

// Todo abre al instante desde la copia guardada: cada versión se guarda completa.
// Lo nuevo se descarga por detrás y app.js avisa cuando está listo.
const guardado = async (req, clave) => (await (await caches.open(VERSION)).match(clave)) || fetch(req);

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  // Tipografía: se guarda la primera vez que carga.
  if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    e.respondWith(caches.open('kueri-letras').then(async c => (await c.match(e.request)) || fetch(e.request).then(r => { c.put(e.request, r.clone()); return r; })));
    return;
  }
  if (url.origin !== location.origin) return;
  if (e.request.mode === 'navigate') { e.respondWith(guardado(e.request, 'index.html')); return; }
  if (url.pathname.includes('/contenido/')) { e.respondWith(guardado(e.request, e.request.url)); return; }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
});
