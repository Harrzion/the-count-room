import re
h=open('index.html').read()

i=h.index('.bg-photo{')
j=h.index('}',h.index('base64',i))+1
h=h[:i]+h[j:]
h=re.sub(r'\.bg-shade\{[\s\S]*?\}\n?','',h,count=1)
h=h.replace("<script>if(!location.search.includes('full')&&Math.min(screen.width,screen.height)<768)location.replace('lite.html');</script>",'')

i=h.index('function buildCasino(){')
j=h.index('\n}',i)+2
h=h[:i]+'function buildCasino(){}\n'+h[j:]

i=h.index('function startMusic(){')
j=h.index('\n}',i)+2
h=h[:i]+'function startMusic(){}\n'+h[j:]

h=h.replace('<title>Count Room</title>','''<title>Count Room</title>
<style>
body{background:#050505}
#casinoBg{display:none}
.rail-card,.placard{background:#101216;backdrop-filter:none}
label.set:has(#setMusic),label.set:has(#setMusicStyle),label.set:has(#setSeats),#muteBtn{display:none}
nav button[data-tab="profit"]{display:none}
</style>''')
h=h.replace('/* ================= init ================= */','''S.cfg.music=false;
S.cfg.sfx=false;
document.addEventListener("DOMContentLoaded",()=>{ el("setMusic").checked=false; el("setSFX")&&(el("setSFX").checked=false); });
/* ================= init ================= */''')
h=h.replace('<footer>','<footer><a href="index.html?full=1" style="color:#c9a24b">Full version</a> · ')
open('lite.html','w').write(h)
