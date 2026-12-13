const CACHE='dragonstaff-app-v3';
const FILES=['./','./index.html','./manifest.webmanifest','./assets/horizontal-foundations.png','./assets/chi-roll-foundations.png','./assets/advanced-horizontal.png','./assets/advanced-chi-rolls.png','./assets/advanced-vertical-other.png','./assets/simplified-horizontal.png','./assets/icon-192.png','./assets/icon-512.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
// Network first for this site's own files (so updates show at once), cache as the offline fallback.
// Requests to other sites (the GitHub API for shared links) are left alone.
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{const copy=r.clone();caches.open(CACHE).then(c=>c.put(e.request,copy));return r}).catch(()=>caches.match(e.request)));
});
