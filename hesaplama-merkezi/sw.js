/* SNS Hesaplama Merkezi, çevrimdışı önbellek. Önce ağ, ağ yoksa önbellek. Derleme: araclar/sayfala.py */
const V='hm-ba668a67e9';
const CORE=["/hesaplama-merkezi/", "/hesaplama-merkezi/fob-cif/", "/hesaplama-merkezi/ihracat-belgeleri/", "/hesaplama-merkezi/incoterms/", "/hesaplama-merkezi/ithalat-maliyeti/", "/hesaplama-merkezi/kar-marji/", "/hesaplama-merkezi/kdv-tevkifati/", "/hesaplama-merkezi/konteyner/", "/hesaplama-merkezi/kur-donusumu/", "/hesaplama-merkezi/packing-list/", "/hesaplama-merkezi/tasima-karsilastirma/", "/hesaplama-merkezi/yeniden-degerleme/", "/hesaplama-merkezi/yurt-disi-proje-teklifi/", "/kurlar.json", "/favicon.svg", "/icon-192.png", "/icon-512.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>Promise.all(CORE.map(u=>c.add(u).catch(()=>{})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('hm-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
  e.respondWith(fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('/hesaplama-merkezi/'))))});
