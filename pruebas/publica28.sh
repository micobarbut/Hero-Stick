# beta pública: la misma página, con las imágenes y la física en la raíz
python3 - <<'P'
import shutil,os,re
H='/home/claude/hero-stick/'; h=open('/home/claude/nx/index.html',encoding='utf8').read(); n=h.count('next/cab/'); h=h.replace('next/cab/','cab/'); open(H+'index.html','w',encoding='utf8',newline='').write(h); print('cab',n)
for f in os.listdir(H+'next/cab'): shutil.copy(H+'next/cab/'+f,H+'cab/'+f)
os.makedirs(H+'jolt',exist_ok=True)
for f in os.listdir(H+'next/jolt'):
    if f!='laboratorio.js': shutil.copy(H+'next/jolt/'+f,H+'jolt/'+f)
open(H+'version.json','w').write('{"v":"118"}')
q=open(H+'sw.js',encoding='utf8').read()
if False:
    def c(a,b):
        global q
        assert q.count(a)==1,a; q=q.replace(a,b)
    q=q.replace("okhero-v98","okhero-v118").replace("?v=98","?v=118").replace("listo-98","listo-118")
    c("const find = (req","const JOLT = './jolt/jolt-physics-1.1.2.wasm-compat.js';   // motor de física: versión fija, tampoco se vuelve a descargar\nconst FIS = ['./jolt/motor.js?v=118', './jolt/caidas.js?v=118'];\nconst find = (req")
    c("saveLib(THREE_URL), saveCab(c)]","saveLib(THREE_URL), saveLib(new URL(JOLT, self.location).href), c.addAll(FIS), saveCab(c)]")
    c("const lib = url.hostname === 'cdnjs.cloudflare.com';","const lib = url.hostname === 'cdnjs.cloudflare.com' || same && url.pathname.includes('/jolt/jolt-physics-');")
    open(H+'sw.js','w',encoding='utf8').write(q)
P
node --check /home/claude/hero-stick/sw.js
