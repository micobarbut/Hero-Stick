// OkHero!: guarda el juego en el móvil para que abra rápido y funcione sin conexión.
const CACHE = 'okhero-v185';
const LIBS = 'stickhero-libs-1';   // motor 3D: no cambia con cada versión, no se vuelve a descargar
const CORE = ['./', './index.html', './manifest.webmanifest', './logo.svg', './fonts/kanit-500.woff', './fonts/kanit-800.woff', './fonts/kanit-800i.woff'];
const EXTRA = ['./icon-192.png', './icon-512.png', './icon-180.png', './icon-maskable-512.png', './favicon-64.png', './logo.svg'];
const CAB = 'blanco bola1 bola2 bola3 c1a c1j c1m c1n f107a f107j f107m f107n f10a f10j f10m f10n f11a f11j f11m f11n f12615j f126a f126j f126m f126n f14a f14j f14m f14n f2615j f26a f26j f26m f26n f3a f3j f3m f3n f4a f4j f4m f4n f5a f5j f5m f5n f7a f7j f7m f7n f8a f8j f8m f8n f9a f9j f9m f9n g107a g107j g107m g107n g10a g10j g10m g10n g11a g11j g11m g11n g14a g14j g14m g14n g1a g1j g1m g1n g2615j g26a g26j g26m g26n g3a g3j g3m g3n g4a g4j g4m g4n g5a g5j g5m g5n g7a g7j g7m g7n g8a g8j g8m g8n g9a g9j g9m g9n gente h107a h107j h107m h107n h10a h10j h10m h10n h11a h11j h11m h11n h12615j h126a h126j h126m h126n h14a h14j h14m h14n h2615j h26a h26j h26m h26n h3a h3j h3m h3n h4a h4j h4m h4n h5a h5j h5m h5n h7a h7j h7m h7n h8a h8j h8m h8n h9a h9j h9m h9n k1a k1j k1m k1n pared s107a s107j s107m s107n s10a s10j s10m s10n s11a s11j s11m s11n s14m s14n s1a s1j s1m s1n s3a s3j s3m s3n s4a s4j s4m s4n s5a s5j s5m s5n s7a s7j s7m s7n s8a s8m s8n s9j s9m s9n t12615j t126a t126j t126m t126n t3a t3j t3m t3n t8a t8j t8m t8n x12615jdolor x12615jfeliz x12615jfuerza x12615jgrito x12615jguino x12615jn x12615jojos x12615jpena x12615jsusto x126adolor x126afeliz x126afuerza x126agrito x126aguino x126an x126aojos x126apena x126asusto x126jdolor x126jfeliz x126jfuerza x126jgrito x126jguino x126jn x126jojos x126jpena x126jsusto x126mdolor x126mfeliz x126mfuerza x126mgrito x126mguino x126mn x126mojos x126mpena x126msusto x126ndolor x126nfeliz x126nfuerza x126ngrito x126nguino x126nn x126nojos x126npena x126nsusto k100e k100t d126m e126m y126m d26m y26m oxsv oxsh'.split(' ').map(n => './cab/' + n + '.webp?v=' + (/^oxs/.test(n)?184:/^h10[mj]$/.test(n)?157:/^k100/.test(n)?119:/^[cgks]1[nmja]$/.test(n)?122:118)).concat('./cab/fiel.json?v=174');   // caras, público y efectos: sin ellos no está completo
const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
const JOLT = './jolt/jolt-physics-1.1.2.wasm-compat.js';   // motor de física: versión fija, tampoco se vuelve a descargar
const FIS = ['./jolt/motor.js?v=185', './jolt/caidas.js?v=185'];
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
    await c.put('./listo-185', new Response('ok'));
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
  if (same && url.pathname.includes('/next/')) return;   // la versión de prueba va siempre a la red: nunca una copia guardada, ni la de la pública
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
