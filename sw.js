const V='ue-20261206192128';
const CORE=['./','index.html','manifest.webmanifest','ue-192.png','ue-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(K=>Promise.all(K.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
if(u.pathname.endsWith('/version.txt'))return;
if(r.mode==='navigate'||u.pathname.endsWith('/index.html')){e.respondWith(fetch(u.pathname.endsWith('/')?u.pathname+'index.html':r.url,{cache:'no-store'}).then(res=>{const c=res.clone();caches.open(V).then(x=>x.put('index.html',c));return res}).catch(()=>caches.match('index.html').then(x=>x||caches.match('./'))));return}
e.respondWith(caches.match(r).then(x=>x||fetch(r).then(res=>{const c=res.clone();caches.open(V).then(y=>y.put(r,c));return res})))});
