#!/usr/bin/env python3
"""Run from the project folder after changing any picture or font: python3 tools/make-sw.py
Writes sw.js with a fingerprint of every file, so devices download only what changed."""
import glob, hashlib, json
files = {f: hashlib.sha256(open(f, 'rb').read()).hexdigest()[:12]
         for f in sorted(glob.glob('art/*') + glob.glob('fonts/*') + ['manifest.webmanifest'])}
open('sw.js', 'w').write('''// Made by tools/make-sw.py. Keeps a copy of Lantern Quest on the device so it can be played without the internet.
// The game itself: the newest version whenever there is a connection, the saved copy when there isn't.
// Pictures and fonts: the saved copy. Each has a fingerprint, so only new or changed ones are downloaded.
const CACHE='lantern-quest-2';
const FILES=''' + json.dumps(files, indent=0) + ''';
const base=new URL('./',self.registration.scope).href,keyOf=f=>base+f+'?'+FILES[f];
const print=async r=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',await r.clone().arrayBuffer()))].map(b=>b.toString(16).padStart(2,'0')).join('').slice(0,12);
// Fetch a file and save it. If the browser hands back an old copy, ask the website again.
async function get(c,f){let r=await fetch(base+f);if(r.ok&&await print(r)!==FILES[f])r=await fetch(base+f,{cache:'reload'});if(r.ok&&await print(r)===FILES[f])await c.put(keyOf(f),r.clone()).catch(()=>{});return r}
async function page(c){const r=await fetch(base,{cache:'no-cache'});if(r.ok)await c.put(base,r.clone());return r}
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(async c=>{
  await page(c).catch(()=>{});const list=Object.keys(FILES);
  await Promise.all(Array.from({length:4},async()=>{while(list.length){const f=list.shift();if(!await c.match(keyOf(f)))await get(c,f).catch(()=>{})}}))}))});
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())if(k!==CACHE&&k.startsWith('lantern-quest'))await caches.delete(k);
  const c=await caches.open(CACHE),good=new Set([base,...Object.keys(FILES).map(keyOf)]);
  for(const q of await c.keys())if(!good.has(q.url))await c.delete(q);
  await self.clients.claim()})()));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET'||!u.href.startsWith(base))return;
  if(e.request.mode==='navigate'){e.respondWith((async()=>{
    const c=await caches.open(CACHE),old=await c.match(base),net=page(c);net.catch(()=>{});if(!old)return net;
    // A slow connection gets three seconds, then the saved copy opens instead
    const r=await Promise.race([net.catch(()=>null),new Promise(done=>setTimeout(done,3000))]);return r&&r.ok?r:old})());return}
  const f=(u.origin+u.pathname).slice(base.length);if(!FILES[f]||u.searchParams.has('again'))return;   // the second try goes straight to the website
  e.respondWith((async()=>{const c=await caches.open(CACHE);return await c.match(keyOf(f))||get(c,f)})())});
''')
print(len(files), 'files')
