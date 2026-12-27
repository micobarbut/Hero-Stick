# compara lámina y juego en los cuatro ángulos de la lámina: frente, tres cuartos, perfil y espalda
import asyncio,sys,base64
from playwright.async_api import async_playwright
from PIL import Image
T='/home/claude/t/'; CAT={'n':1,'m':3,'k':5,'j':6,'a':7}
REC=dict(n=((105,85,275,255),(370,90,520,240),(600,95,770,265),(775,45,1067,337)),m=((115,18,250,153),(390,14,520,144),(612,17,745,150),(772,12,1077,317)),k=((118,5,250,137),(390,4,512,126),(618,5,743,130),(772,8,1077,313)),j=((118,3,248,133),(388,2,512,126),(620,3,743,126),(772,8,1077,313)),a=((128,0,258,130),(436,0,560,124),(690,0,814,124),(903,5,1227,329)))
CC={'n':1,'m':3,'j':6,'a':7}
async def main(ids,ang,out,port='8124/next/'):
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); pg=await b.new_page(viewport={'width':420,'height':420},service_workers='block',locale='es-ES'); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text and errs.append(m.text[:400]))
    async def rt(r):
      u=r.request.url
      if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif u.split('?')[0].endswith('/next/'):
        h=open('/home/claude/hero-stick/next/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"
        await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:okhero-novedades','0.3');localStorage.setItem('ensayo:stickhero-hero','26');localStorage.setItem('ensayo:stickhero-mano','diestro')"); await pg.goto('http://localhost:'+port); await pg.wait_for_timeout(9000)
    E=lambda c:pg.evaluate("c=>window.__e(c)",c); await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')")
    sys.path.insert(0,T+'todos'); import base as BA, cv2; filas=[]
    for id in ids.split(','):
      f=[]; M=BA.med(id); im=BA.lam(id)[...,::-1]
      if ang is None:
        for v in 'FQSB':
          k=M['k'][v]; x,y=((M[v][0][0]+M[v][1][0])/2 if v=='F' else M[v][5][0]+(58 if v=='Q' else 28)/k if v!='B' else M['B'][0]),((M[v][0][1]+M[v][1][1])/2 if v!='B' else M['B'][1]); r=175/k; X0=int(x-r); Y0=int(y-r+17/k); z=cv2.copyMakeBorder(im,400,400,400,400,cv2.BORDER_REPLICATE)[Y0+400:Y0+400+int(2*r),X0+400:X0+400+int(2*r)]; f.append(Image.fromarray(z).resize((300,300),Image.LANCZOS))
      for an in (ang or (0,-.72,-1.571,3.1416)):
        d=await E("""(()=>{ const cat=%d,an=%f,id=%d; if(window._f) scene.remove(_f.root); if(demo) demo.root.visible=false; const f=window._f=makeHero(id,cat,0,-1); f.root.scale.set(-1,1,1); f.p=HP.stand(); f.p.lean=0; f.p.twist=0; f.p.look=[0,0]; applyHero(f); f.root.position.set(0,0,-19); f.root.updateMatrixWorld(true); const q=f.head.getWorldQuaternion(new THREE.Quaternion()), K=f.head.getWorldScale(V3()).x, w=f.head.getWorldPosition(V3()).add(V3(0,.035*K,0)), dir=V3(Math.sin(an),0,Math.cos(an)).applyQuaternion(q); camera.clearViewOffset(); setFov(12); camera.position.copy(w).addScaledVector(dir,1.75*K); camera.up.set(0,1,0).applyQuaternion(q); camera.lookAt(w); camera.updateMatrixWorld(); renderer.render(scene,camera); camera.up.set(0,1,0); return renderer.domElement.toDataURL('image/png'); })()"""%(CC[id[-1]],an,int(id[:-1])))
        open('/tmp/_c.png','wb').write(base64.b64decode(d.split(',')[1])); f.append(Image.open('/tmp/_c.png').convert('RGB').resize((300,300),Image.LANCZOS))
      n=4 if ang is None else 8
      for i in range(0,len(f),n): filas.append(f[i:i+n])
    if ang is None: filas=[filas[j]+filas[j+1] for j in range(0,len(filas),2)]
    W=max(map(len,filas)); o=Image.new('RGB',(W*304,len(filas)*304),(28,28,27))
    for y,r in enumerate(filas):
      for x,i in enumerate(r): o.paste(i,(x*304,y*304))
    o.save(out); print('errores',errs[:3]); await b.close()
if __name__=='__main__':
  A=sys.argv; asyncio.run(main(A[1],[float(v) for v in A[2].split(',')] if len(A)>2 and A[2]!='-' else None,A[3] if len(A)>3 else '/tmp/cmp.png'))
