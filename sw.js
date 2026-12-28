// ERPコンサルタント学習ツール for SAP S/4HANA®：一度ひらいたページをこのブラウザに残し、電波がなくても開けるようにする
const V = 'erp-202612281002';
const CORE = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('erp-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (u.origin !== self.location.origin) return;
  // ページ本体は新しいものを先に取りに行き、だめなら残したものを出す
  if (r.mode === 'navigate' || u.pathname.endsWith('/') || u.pathname.endsWith('.html')) {
    e.respondWith(fetch(r).then(res => { if (res.ok) { const c = res.clone(); caches.open(V).then(ca => ca.put(r, c)); } return res; })
      .catch(() => caches.match(r).then(m => m || caches.match('index.html'))));
    return;
  }
  // 開発オブジェクトの索引などは、はじめて読んだときに残す
  e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => { if (res.ok && u.pathname.includes('/api/')) { const c = res.clone(); caches.open(V).then(ca => ca.put(r, c)); } return res; })));
});
