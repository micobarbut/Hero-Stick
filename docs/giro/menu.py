# menú real: python3 menu.py html salida "he:el,..." [n instantes]
import sys; HT,SAL,HC=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 8
exec(open('/tmp/base_reg.py').read().replace("sys.argv[1]","HT"))
from PIL import Image
import io,base64
async def main():
  async with async_playwright() as p:
    b=await nav(p); cx,pg=await nuevo(b,HT,init="localStorage.setItem('okhero-novedades','0.9')",w=395,h=858); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); await pg.goto('http://localhost:8123/index.html')
    for _ in range(60):
      await pg.wait_for_timeout(500)
      if await E_(pg,"!!cabezas.ok"): break
    C=[x.split(':') for x in HC.split(',')]; o=Image.new('RGB',(N*230,len(C)*250))
    await E_(pg,"(()=>{ window.requestAnimationFrame=()=>0; GRAF.lab=null; GRAF.i=0; GRAF.aplica(); })()")
    for r,(h,c) in enumerate(C):
      await E_(pg,"(()=>{ heroId=%s; heroEl=0; elegido=true; curCat=%s; menu(); })()"%(h,c))
      for k in range(N):
        u=await E_(pg,"(()=>{ renderer.info.autoReset=true; for(let i=0;i<75;i++){ poseDemo(1/60); update(1/60); sync(1/60); updCam(1/60); } for(let n=0;n<3;n++) POST.pinta(); const h=demo.head.getWorldPosition(new THREE.Vector3()).project(camera), c=renderer.domElement; return [c.toDataURL('image/jpeg',.93),(h.x+1)/2,(1-h.y)/2,demo.fiel.a] })()")
        im=Image.open(io.BytesIO(base64.b64decode(u[0].split(',')[1]))).convert('RGB'); w,hh=im.size; m=int(w*.17); x,y=int(u[1]*w),int(u[2]*hh)+int(m*.35); o.paste(im.crop((x-m,y-int(m*1.08),x+m,y+int(m*1.08))).resize((230,250)),(k*230,r*250))
    o.save(SAL,quality=92); print(er[:2],o.size); await b.close()
asyncio.run(main())
