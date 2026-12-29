// App files work offline. Fresh copies are used whenever there is signal.
const V='alpha-trip-2',FILES=['./','leaflet.js','chargers.json','leaflet.css','manifest.webmanifest','icon-192.png','icon-512.png','icon-180.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('alpha-trip-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  e.respondWith((async()=>{const c=await caches.open(V),a=new AbortController(),t=setTimeout(()=>a.abort(),4000);
    try{const f=await fetch(r.url,{signal:a.signal,cache:'no-cache'});if(f.ok)c.put(r.mode==='navigate'?'./':r,f.clone());return f}
    catch{return(await c.match(r.mode==='navigate'?'./':r))||Response.error()}finally{clearTimeout(t)}})())});
