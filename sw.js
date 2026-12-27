// OkHero!: guarda el juego en el móvil para que abra rápido y funcione sin conexión.
const CACHE = 'okhero-v114';
const LIBS = 'stickhero-libs-1';   // motor 3D: no cambia con cada versión, no se vuelve a descargar
const CORE = ['./', './index.html', './manifest.webmanifest', './logo.svg', './fonts/kanit-500.woff', './fonts/kanit-800.woff', './fonts/kanit-800i.woff'];
const EXTRA = ['./icon-192.png', './icon-512.png', './icon-180.png', './icon-maskable-512.png', './favicon-64.png', './logo.svg'];
const CAB = 'blanco bola1 bola2 bola3 f107a f107j f107m f107n f10a f10j f10m f10n f11a f11j f11m f11n f14a f14j f14m f14n f3a f3j f3m f3n f4a f4j f4m f4n f5a f5j f5m f5n f7a f7j f7m f7n f8a f8j f8m f8n f9a f9j f9m f9n gente p107a p107j p107m p107n p10a p10j p10m p10n p11a p11j p11m p11n p14a p14j p14m p14n p3a p3j p3m p3n p4a p4j p4m p4n p5a p5j p5m p5n p7a p7j p7m p7n p8a p8j p8m p8n p9a p9j p9m p9n pared q107a q107j q107m q107n q10a q10j q10m q10n q11a q11j q11m q11n q14a q14j q14m q14n q1a q1j q1m q1n q3a q3j q3m q3n q4a q4j q4m q4n q5a q5j q5m q5n q7a q7j q7m q7n q8a q8j q8m q8n q9a q9j q9m q9n'.split(' ').map(n => './cab/' + n + '.webp?v=114');   // caras, público y efectos: sin ellos no está completo
const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
const JOLT = './jolt/jolt-physics-1.1.2.wasm-compat.js';   // motor de física: versión fija, tampoco se vuelve a descargar
const FIS = ['./jolt/motor.js?v=114', './jolt/caidas.js?v=114'];
const find = (req, o) => caches.match(req, Object.assign({ ignoreVary: true }, o));

async function saveLib(url) {
  const c = await caches.open(LIBS), hit = await c.match(url, { ignoreVary: true });
  if (hit) return hit;
  const r = await fetch(url, { mode: 'cors', credentials: 'omit' });
  if (!r.ok) throw new Error('No se ha podido guardar ' + url);
  await c.put(url, r.clone());
  return r;
}
// de seis en seis y con reintentos, para no ahogar una conexión lenta mientras se abre el juego
async function saveCab(c) {
  const q = CAB.slice();
  await Promise.all([0, 1, 2, 3, 4, 5].map(async () => { for (let u; (u = q.shift());) for (let n = 0; ; n++) try { if (!await c.match(u)) await c.add(u); break; } catch (e) { if (n > 2) throw e; await new Promise(r => setTimeout(r, 700 * (n + 1))); } }));
}
// Sin la página o sin el motor 3D el juego no arranca: si algo de eso falla, no se da por instalado y se reintenta en la próxima visita.
self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const c = await caches.open(CACHE);
    await Promise.all([c.addAll(CORE.map(u => new Request(u, { cache: 'reload' }))), saveLib(THREE_URL), saveLib(new URL(JOLT, self.location).href), c.addAll(FIS), saveCab(c)]);
    await Promise.all([...EXTRA.map(u => c.add(u).catch(() => null))]);
    await c.put('./listo-114', new Response('ok'));
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => /^(stickhero|okhero)-/.test(k) && k !== CACHE && k !== LIBS).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const same = url.origin === self.location.origin;
  const lib = url.hostname === 'cdnjs.cloudflare.com' || same && url.pathname.includes('/jolt/jolt-physics-');
  if (!same && !lib) return;
  if (same && url.pathname.endsWith('version.json')) return;   // la versión se pregunta siempre al servidor
  // La página: primero la red, para recibir cada versión nueva; con mala cobertura, a los 3 s se abre la copia guardada.
  if (same && (req.mode === 'navigate' || url.pathname.endsWith('.html') || url.pathname.endsWith('/'))) {
    const nav = req.mode === 'navigate';
    const saved = () => find(req, { ignoreSearch: nav }).then(r => r || (nav ? find('./index.html') : undefined));
    const net = fetch(req.url, { cache: 'no-store', credentials: 'same-origin' }).then(r => {
      if (r && r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); }
      return r;
    });
    e.waitUntil(net.catch(() => null));
    e.respondWith(new Promise(resolve => {
      let done = false;
      const give = r => { if (!done && r) { done = true; resolve(r); } };
      const t = setTimeout(() => saved().then(give), 3000);
      net.then(r => { clearTimeout(t); if (r && r.ok) give(r); else saved().then(c => give(c || r)); })
         .catch(() => { clearTimeout(t); saved().then(c => give(c || Response.error())); });
    }));
    return;
  }
  // Motor 3D: siempre la copia guardada; si falta, se descarga y se guarda.
  if (lib) { e.respondWith(find(req.url).then(hit => hit || saveLib(req.url)).catch(() => Response.error())); return; }
  // Iconos, logo y fuentes: copia guardada al instante y se refresca por detrás.
  e.respondWith(find(req).then(hit => {
    const net = fetch(req).then(r => { if (r && r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); } return r; }).catch(() => hit || Response.error());
    return hit || net;
  }));
});
