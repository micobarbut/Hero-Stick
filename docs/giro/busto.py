# busto con cuerpo, girando la cámara: python3 busto.py <html> salida.jpg heroe cats angulos [inclinación]
import sys; HT,SAL,HE,CT,AN=sys.argv[1:6]; PI=sys.argv[6] if len(sys.argv)>6 else '8'
exec(open('/tmp/base_reg.py').read().replace("sys.argv[1]","HT"))
from PIL import Image,ImageDraw
import io,base64
async def main():
  async with async_playwright() as p:
    b=await nav(p); cx,pg=await nuevo(b,HT,init="localStorage.setItem('okhero-novedades','0.9')",w=440,h=956); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); await pg.goto('http://localhost:8123/index.html')
    for _ in range(60):
      await pg.wait_for_timeout(500)
      if await E_(pg,"!!cabezas.ok"): break
    A=[int(x) for x in AN.split(',')]; C=CT.split(','); W=300; o=Image.new('RGB',(W*len(A),W*len(C))); d=ImageDraw.Draw(o)
    await E_(pg,"(()=>{ window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); })()")
    for r,c in enumerate(C):
      await E_(pg,"(()=>{ heroId=%s; heroEl=0; curCat=%s; intro([3,2,8,10,3,2,6,8][%s]); document.getElementById('bPlay').click(); if(TUT) saltaTut(); mode='run'; for(let i=0;i<30;i++){ update(1/60); sync(1/60); updCam(1/60); } GRAF.lab=null; GRAF.i=1; GRAF.aplica(); })()"%(HE,c,c))
      for k,a in enumerate(A):
        u=await E_(pg,"(()=>{ const F=figs.team[0]; for(const f of [...figs.team,...figs.riv,figs.gk]) f.root.visible=f===F; const h=F.head.getWorldPosition(new THREE.Vector3()), s=S.lv.sc||1, q=(%d)/57.3+F.root.rotation.y, i=%s/57.3, D=2.6*s; camera.clearViewOffset(); setFov(24); camera.position.set(h.x+Math.sin(q)*Math.cos(i)*D,h.y-.12*s+Math.sin(i)*D,h.z+Math.cos(q)*Math.cos(i)*D); camera.lookAt(h.x,h.y-.12*s,h.z); camera.updateMatrixWorld(); renderer.info.autoReset=true; let u; for(let n=0;n<5;n++) POST.pinta(); return renderer.domElement.toDataURL('image/jpeg',.9); })()"%(a,PI))
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); w,h=im.size; m=int(w*.5); im=im.crop((0,h//2-m,w,h//2+m)).resize((W,W)); o.paste(im,(k*W,r*W)); d.text((k*W+4,r*W+4),f'{HE} cat{c} {a}',fill=(255,255,255))
    o.save(SAL,quality=90); print(er[:2]); await b.close()
asyncio.run(main())
