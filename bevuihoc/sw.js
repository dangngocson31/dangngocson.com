/* Khi có mạng: luôn lấy bản mới nhất. Khi mất mạng: dùng bản đã lưu trong máy. */
const CACHE = 'bvh-cd-985eb1d6';
const FILES = ["./", "./index.html", "./manifest.json", "./icon-192.png", "./icon-512.png", "./fonts/nunito-latin-ext.woff2", "./fonts/nunito-latin.woff2", "./fonts/nunito-vietnamese.woff2", "./hinh/admission_tickets.webp", "./hinh/beans.webp", "./hinh/bear.webp", "./hinh/cinema.webp", "./hinh/clapper_board.webp", "./hinh/cloud.webp", "./hinh/cow_face.webp", "./hinh/cup_with_straw.webp", "./hinh/dragon.webp", "./hinh/ewe.webp", "./hinh/film_frames.webp", "./hinh/film_projector.webp", "./hinh/flying_saucer.webp", "./hinh/folded_hands.webp", "./hinh/fox.webp", "./hinh/frog.webp", "./hinh/glowing_star.webp", "./hinh/goose.webp", "./hinh/grapes.webp", "./hinh/horse_face.webp", "./hinh/lion.webp", "./hinh/magic_wand.webp", "./hinh/monkey_face.webp", "./hinh/mouse_face.webp", "./hinh/movie_camera.webp", "./hinh/peach.webp", "./hinh/performing_arts.webp", "./hinh/pig.webp", "./hinh/pig_face.webp", "./hinh/popcorn.webp", "./hinh/prayer_beads.webp", "./hinh/rabbit.webp", "./hinh/sailboat.webp", "./hinh/seedling.webp", "./hinh/snake.webp", "./hinh/sunrise_over_mountains.webp", "./hinh/swan.webp", "./hinh/ticket.webp", "./hinh/trophy.webp", "./hinh/turtle.webp", "./hinh/volcano.webp", "./hinh/wolf.webp"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(FILES.map(u => fetch(u, { cache: 'reload' }).then(r => { if (r.ok) return c.put(u, r); })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const timeout = (ms, p) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), ms))]);
self.addEventListener('fetch', e => {
  const req = e.request; if (req.method !== 'GET') return;
  const url = new URL(req.url); if (url.origin !== location.origin) return;
  const isPage = req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('.html');
  if (isPage) {
    e.respondWith(timeout(4000, fetch(req, { cache: 'no-cache' }))
      .then(r => { if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put('./index.html', cp)); } return r; })
      .catch(() => caches.match('./index.html')));
    return;
  }
  e.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req).then(r => { if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); } return r; })));
});
