import re,base64,urllib.request,json,os
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA)).read()
css=g('https://fonts.googleapis.com/css2?family=Cabin:wght@400..700&family=Hammersmith+One&display=swap').decode()
F=''
for b in re.findall(r'/\* latin \*/\s*(@font-face \{.*?\})',css,re.S):
    u=re.search(r'url\((.*?)\)',b)[1]
    F+=b.replace(u,'data:font/woff2;base64,'+base64.b64encode(g(u)).decode())
from v import FICHAS,LISTA
h=open('src.html').read().replace('<!--FICHAS-->',FICHAS).replace('<!--LISTA-->',LISTA).replace('/*FONTS*/',F)
from datetime import datetime;from zoneinfo import ZoneInfo
V=datetime.now(ZoneInfo('Europe/Madrid')).strftime('%d/%m %H:%M')
h=h.replace('</body>','<div id="version" style="position:fixed;z-index:7;top:calc(env(safe-area-inset-top,0px) + 6px);right:6px;font:700 11px sans-serif;background:#14213d;color:#fff;border-radius:8px;padding:3px 7px;pointer-events:none">v '+V+'</div></body>')
o='../';os.makedirs(o+'publicar',exist_ok=True)
open(o+'guia-londres.html','w').write(h.replace('<!--PWA-->\n',''))
p=h.replace('<!--PWA-->','<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-192.png"><meta name="theme-color" content="#c8102e">').replace('</body>','<script>if("serviceWorker" in navigator){navigator.serviceWorker.register("sw.js");navigator.storage?.persist?.()}</script></body>')
open(o+'publicar/index.html','w').write(p)
json.dump({"name":"Guía de Londres","short_name":"Londres","lang":"es","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#c8102e","icons":[{"src":f"icon-{s}.png","sizes":f"{s}x{s}","type":"image/png","purpose":"any"} for s in(192,512)]},open(o+'publicar/manifest.webmanifest','w'),ensure_ascii=False)
open(o+'publicar/sw.js','w').write("""const C='londres-3',F=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
const red=fetch(e.request,{cache:'no-cache'}).then(async r=>{if(r.ok)await(await caches.open(C)).put(e.request,r.clone());return r});e.waitUntil(red.catch(()=>{}));
e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(c=>c||(e.request.mode==='navigate'?red.then(r=>r.ok?r:caches.match('./').then(x=>x||r)):red)))});
""")
import shutil
for s in(192,512):shutil.copy(f'icon-{s}.png',o+f'publicar/icon-{s}.png')
