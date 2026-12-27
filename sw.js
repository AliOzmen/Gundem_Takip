// Arayüz dosyaları değişince SURUM'u artır.
const SURUM = 'v1', KABUK = 'kabuk-' + SURUM, VERI = 'veri';
const DOSYALAR = ['./', 'manifest.webmanifest', 'fonts/latin.woff2', 'fonts/latin-ext.woff2', 'icons/192.png',
  ...['ai-sunucu', 'tek-sunucu', 'uzay-webb', 'uzay-iss', 'kod-satir', 'kod-ekran'].map(x => `img/${x}.webp`)];

self.addEventListener('install', e => e.waitUntil(
  caches.open(KABUK).then(c => c.addAll(DOSYALAR.map(u => new Request(u, {cache: 'reload'})))).then(() => self.skipWaiting())));

self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('kabuk-') && k !== KABUK).map(k => caches.delete(k))))
    .then(() => self.clients.claim())));

// Önce ağ, olmazsa telefondaki kopya
async function agOnce(istek, depo, anahtar) {
  const c = await caches.open(depo);
  try {
    const y = await fetch(istek, {cache: 'no-cache', signal: AbortSignal.timeout(8000)});
    if (y.ok) await c.put(anahtar, y.clone());
    return y;
  } catch (hata) {
    const eski = await c.match(anahtar);
    if (eski) return eski;
    throw hata;
  }
}

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (e.request.mode === 'navigate') e.respondWith(agOnce(new URL('./', self.registration.scope).href, KABUK, './'));
  else if (u.pathname.includes('/data/')) e.respondWith(agOnce(u.href, VERI, u.origin + u.pathname));
  else e.respondWith(caches.match(e.request, {ignoreSearch: true}).then(y => y || fetch(e.request)));
});
