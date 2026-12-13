const CACHE='dragonstaff-app-v1';
const FILES=['./','./index.html','./manifest.webmanifest','./assets/horizontal-foundations.png','./assets/chi-roll-foundations.png','./assets/advanced-horizontal.png','./assets/advanced-chi-rolls.png','./assets/advanced-vertical-other.png','./assets/simplified-horizontal.png','./assets/icon-192.png','./assets/icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE).map(k=>caches.delete(k))))));
self.addEventListener('fetch',e=>e.respondWith(caches.match(e.request).then(hit=>hit||fetch(e.request))));
