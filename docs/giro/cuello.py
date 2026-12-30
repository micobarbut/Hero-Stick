# cuello en grande: python3 cue.py html salida.jpg "he:cat,he:cat" angulos incl [cabeza 1/0] [W] [js pose]
import sys; HT,SAL,HC,AN,PI,CAB=sys.argv[1:7]; W=int(sys.argv[7]) if len(sys.argv)>7 else 500; JS=sys.argv[8] if len(sys.argv)>8 else ''
exec(open('/tmp/base_reg.py').read().replace("sys.argv[1]","HT"))
from PIL import Image,ImageDraw
import io,base64
async def main():
  async with async_playwright() as p:
    b=await nav(p); cx,pg=await nuevo(b,HT,init="localStorage.setItem('okhero-novedades','0.9')",w=440,h=956); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); await pg.goto('http://localhost:8123/index.html')
    for _ in range(60):
      await pg.wait_for_timeout(500)
      if await E_(pg,"!!cabezas.ok"): break
    A=[int(x) for x in AN.split(',')]; C=[x.split(':') for x in HC.split(',')]; o=Image.new('RGB',(W*len(A),W*len(C))); d=ImageDraw.Draw(o)
    await E_(pg,"(()=>{ window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); })()")
    for r,(HE,c) in enumerate(C):
      await E_(pg,"(()=>{ heroId=%s; heroEl=0; curCat=%s; intro([3,2,8,10,3,2,6,8][%s]); document.getElementById('bPlay').click(); if(TUT) saltaTut(); mode='run'; for(let i=0;i<30;i++){ update(1/60); sync(1/60); updCam(1/60); } GRAF.lab=null; GRAF.i=0; GRAF.aplica(); %s; })()"%(HE,c,c,JS))
      for k,a in enumerate(A):
        u=await E_(pg,"(()=>{ const F=figs.team[0]; for(const f of [...figs.team,...figs.riv,figs.gk]) f.root.visible=f===F; F.head.visible=%s; const h=F.head.getWorldPosition(new THREE.Vector3()), s=S.lv.sc||1, q=(%d)/57.3+F.root.rotation.y, i=%s/57.3, D=1.9*s; camera.clearViewOffset(); setFov(24); const y=h.y-.13*s; camera.position.set(h.x+Math.sin(q)*Math.cos(i)*D,y+Math.sin(i)*D,h.z+Math.cos(q)*Math.cos(i)*D); camera.lookAt(h.x,y,h.z); camera.updateMatrixWorld(); renderer.info.autoReset=true; for(let n=0;n<5;n++) POST.pinta(); return renderer.domElement.toDataURL('image/jpeg',.92); })()"%('true' if CAB=='1' else 'false',a,PI))
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); w,h=im.size; m=int(w*.5); im=im.crop((0,h//2-m,w,h//2+m)).resize((W,W)); o.paste(im,(k*W,r*W)); d.text((k*W+4,r*W+4),f'{HE} cat{c} {a}',fill=(255,0,0))
    if len(C)==1: print(await E_(pg,"JSON.stringify((()=>{ const F=figs.team[0], v=x=>x.toArray().map(n=>+n.toFixed(3)), e=new THREE.Euler().setFromQuaternion(F.torso.quaternion,'YXZ'), g=new THREE.Euler().setFromQuaternion(F.head.quaternion,'YXZ'); return {torso:[e.x,e.y,e.z],head:[g.x,g.y,g.z],hp:v(F.head.position),tp:v(F.torso.position),chin:F.chin,sc:F.head.scale.x,look:F.p.look,lean:F.p.lean}; })())"))
    o.save(SAL,quality=92); print(er[:2]); await b.close()
asyncio.run(main())
