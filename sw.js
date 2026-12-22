// Stick Hero: guarda el juego en el móvil para que abra rápido y funcione sin conexión.
const CACHE = 'stickhero-v16';
const LIBS = 'stickhero-libs-1';   // motor 3D y fuentes: no cambian con cada versión, no se vuelven a descargar
const CORE = ['./', './index.html', './manifest.webmanifest'];
const EXTRA = ['./icon-192.png', './icon-512.png', './icon-180.png', './icon-maskable-512.png', './favicon-64.png'];
const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
const FONTS_URL = 'https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Kanit:ital,wght@0,500;0,700;1,800&display=swap';
const find = (req, o) => caches.match(req, Object.assign({ ignoreVary: true }, o));

async function saveLib(url) {
  const c = await caches.open(LIBS), hit = await c.match(url, { ignoreVary: true });
  if (hit) return hit;
  const r = await fetch(url, { mode: 'cors', credentials: 'omit' });
  if (!r.ok) throw new Error('No se ha podido guardar ' + url);
  await c.put(url, r.clone());
  return r;
}
// Las fuentes son varios archivos: se guardan los que tienen las letras que usa el juego.
async function saveFonts() {
  const css = await (await saveLib(FONTS_URL)).text();
  const urls = css.split('@font-face').slice(1).filter(b => !/unicode-range/.test(b) || /U\+0000-00FF/i.test(b))
    .map(b => (b.match(/url\(["']?([^"')]+)/) || [])[1]).filter(Boolean);
  await Promise.all(urls.map(u => saveLib(u).catch(() => null)));
}
// Sin la página o sin el motor 3D el juego no arranca: si algo de eso falla, no se da por instalado y se reintenta en la próxima visita.
self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const c = await caches.open(CACHE);
    await Promise.all([c.addAll(CORE.map(u => new Request(u, { cache: 'reload' }))), saveLib(THREE_URL)]);
    await Promise.all([...EXTRA.map(u => c.add(u).catch(() => null)), saveFonts().catch(() => null)]);
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('stickhero-') && k !== CACHE && k !== LIBS).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const same = url.origin === self.location.origin;
  const lib = url.hostname === 'cdnjs.cloudflare.com' || url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com';
  if (!same && !lib) return;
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
  // Motor 3D y fuentes: siempre la copia guardada; si falta, se descarga y se guarda.
  if (lib) { e.respondWith(find(req.url).then(hit => hit || saveLib(req.url)).catch(() => Response.error())); return; }
  // Iconos: copia guardada al instante y se refresca por detrás.
  e.respondWith(find(req).then(hit => {
    const net = fetch(req).then(r => { if (r && r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); } return r; }).catch(() => hit || Response.error());
    return hit || net;
  }));
});
