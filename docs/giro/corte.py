# giro de la cabeza: python3 giro.py <html> <ids> <salida> [paso]
exec(open('/tmp/base_reg.py').read())
from PIL import Image,ImageDraw
import base64,io
async def main():
  async with async_playwright() as p:
    b=await nav(p); cx,pg=await nuevo(b,sys.argv[1],init="localStorage.setItem('okhero-novedades','0.9')",w=440,h=956); await pg.goto('http://localhost:8123/index.html')
    for _ in range(60):
      await pg.wait_for_timeout(500)
      if await E_(pg,"!!cabezas.ok"): break
    A=eval(sys.argv[4]) if len(sys.argv)>4 else list(range(-10,191,10)); ids=sys.argv[2].split(','); W=300
    await E_(pg,"""(()=>{ paused=true; window.__stop=1; const cat={n:0,m:3,j:5,a:7}; window.__cab=(cab,ang,pit)=>{ if(window.__c!==cab){ window.__c=cab; if(window.__f) scene.remove(window.__f.root); const m=cab.match(/^(\\d+?)(15)?([nmja])$/); const id=+m[1], c=m[2]?4:cat[m[3]]; const f=window.__f=makeHero(id,c,0); scene.add(f.root); f.root.position.set(100,0,100); for(const o of f.rig.children) if(o!==f.head) o.visible=false; } const f=window.__f; f.root.updateMatrixWorld(true); const h=new THREE.Vector3().setFromMatrixPosition(f.head.matrixWorld); const C=new THREE.PerspectiveCamera(16,1,.1,50), a=ang/57.2958, q=(pit||0)/57.2958, d=1.25; C.position.set(h.x+Math.sin(a)*Math.cos(q)*d,h.y+.05+Math.sin(q)*d,h.z+Math.cos(a)*Math.cos(q)*d); C.lookAt(h.x,h.y+.05,h.z); C.updateMatrixWorld(); window.__rt=window.__rt||new THREE.WebGLRenderTarget(256,256,{encoding:THREE.sRGBEncoding}); REF.en=false; const vis=[]; scene.children.forEach(o=>{ if(o!==f.root&&o.visible&&!o.isLight){ o.visible=false; vis.push(o); } }); const bg=scene.background, fo=scene.fog; scene.background=new THREE.Color('#cfd8d3'); scene.fog=null; const pr=renderer.getPixelRatio(), sz=renderer.getSize(new THREE.Vector2()); renderer.setRenderTarget(null); renderer.setPixelRatio(1); renderer.setSize(256,256,false); renderer.shadowMap.autoUpdate=false; const L=f.fiel?[f.fiel]:[]; if(f.fiel&&!f.fiel.__p){ f.fiel.__p=1; Object.defineProperty(f.fiel,'lm',{get:()=>window.__lm,set(){},configurable:true}); } fielMira(C); renderer.render(scene,C); const u=renderer.domElement.toDataURL('image/jpeg',.92); renderer.setPixelRatio(pr); renderer.setSize(sz.x,sz.y,false); vis.forEach(o=>o.visible=true); scene.background=bg; scene.fog=fo; return u; }; })()""")
    o=Image.new('RGB',(W*len(A),W*len(ids))); dr=ImageDraw.Draw(o)
    for r,i in enumerate(ids):
      for c,a in enumerate(A):
        ang,pit=(a if isinstance(a,tuple) else (a,0)); u=await pg.evaluate("a=>{ window.__lm=a[3]; return window.__cab(a[0],a[1],a[2]); }",[i,ang,0,pit]); im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).resize((W,W)); o.paste(im,(c*W,r*W)); dr.text((c*W+4,r*W+4),f'{i} {a}',fill=(0,0,0))
    o.save(sys.argv[3],quality=90); await b.close()
asyncio.run(main())
