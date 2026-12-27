# mira una equipación en el juego: python3 prueba.py 100  -> /tmp/kit1.png (pantalla), /tmp/kit2.png (cuerpo, 4 vistas x jugadores), /tmp/kit3.png (partida)
import asyncio,sys,base64,io
sys.path.insert(0,'/home/claude/t'); from playwright.async_api import async_playwright; from PIL import Image
NOM=sys.argv[3] if len(sys.argv)>3 else 'Xavi'; T='/home/claude/t/'; K=int(sys.argv[1]); que=sys.argv[2] if len(sys.argv)>2 else '123'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); pg=await b.new_page(viewport={'width':402,'height':800},service_workers='block',locale='es-ES'); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text and errs.append(m.text[:200]))
    async def rt(r):
      u=r.request.url
      if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif u.split('?')[0].endswith('/next/'):
        h=open('/home/claude/hero-stick/next/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"; assert a in h
        await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:okhero-novedades','0.3');localStorage.setItem('stickhero-player',JSON.stringify({id:'x',secret:'y',name:'"+NOM+"'}));localStorage.setItem('ensayo:stickhero-hero','26');localStorage.setItem('ensayo:stickhero-mano','diestro')"); await pg.goto('http://localhost:8124/next/')
    E=lambda c:pg.evaluate("c=>window.__e(c)",c)
    await pg.wait_for_function("()=>window.__e&&window.__e('cabezas.ok')",timeout=90000); await pg.wait_for_timeout(5000)
    if '1' in que:
      await E("curCat=7; abreKit('ovMenu')"); await pg.click('#kitZ [data-z=k]'); await pg.wait_for_timeout(1200); await pg.click(f'#kitK [data-k="{K}"]'); await pg.wait_for_timeout(4000); im=[await pg.screenshot()]
      await pg.click('#bGira'); await pg.wait_for_timeout(3000); im.append(await pg.screenshot()); await pg.click('#bKitOk'); await pg.wait_for_timeout(2500); im.append(await pg.screenshot()); await E("show('ovHero'); heroUI()"); await pg.wait_for_timeout(2500); im.append(await pg.screenshot())
      o=Image.new('RGB',(402*4,800)); [o.paste(Image.open(io.BytesIO(x)),(402*i,0)) for i,x in enumerate(im)]; o.save('/tmp/kit1.png'); print(await E("JSON.stringify([kit,kitSig(),rivalKit()])"))
    await E(f"clubCarga({K}); kit.e={K}; heroUI(); window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show'))"); await pg.wait_for_timeout(1500)
    if '2' in que:
      J=[(26,7,1),(26,7,-1),(7,1,1),(10,4,1)]; an=[0,-.75,-1.571,3.1416]; o=Image.new('RGB',(420*4,658*len(J)))
      for r,(h,c,mz) in enumerate(J):
        for q,a in enumerate(an):
          d=await E("(()=>{ heroId=%d; heroNum=%d; if(window.__f) scene.remove(window.__f.root); const f=window.__f=makeHero(heroId,%d,0,%d); f.p=HP.erguido(); f.p.hy=.96; f.root.position.set(10,0,9); f.root.rotation.y=%f; applyHero(f); f.root.updateMatrixWorld(true); if(demo) demo.root.visible=false; const cam=new THREE.PerspectiveCamera(20,300/470,.1,60); cam.position.set(10,1.05,9+5.6*%f); cam.lookAt(10,%f,9); cam.updateMatrixWorld(); const rt=new THREE.WebGLRenderTarget(600,940); renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene,cam); const px=new Uint8Array(600*940*4); renderer.readRenderTargetPixels(rt,0,0,600,940,px); renderer.setRenderTarget(null); rt.dispose(); const cv=document.createElement('canvas'); cv.width=600; cv.height=940; const g=cv.getContext('2d'), im=g.createImageData(600,940); for(let y=0;y<940;y++) im.data.set(px.subarray((939-y)*2400,(940-y)*2400),y*2400); for(let i=3;i<im.data.length;i+=4) im.data[i]=255; g.putImageData(im,0,0); return cv.toDataURL('image/png'); })()"%(h,0 if r<2 else (80 if r==2 else 4),c,mz,a,1 if r!=2 else .95,.95))
          o.paste(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).resize((420,658),Image.LANCZOS),(420*q,658*r))
      o.save('/tmp/kit2.png')
    if '3' in que:
      await E("if(window.__f) scene.remove(window.__f.root); 0"); im=[]
      for h,c,k,x in ((26,7,40,''),(7,1,70,''),(3,5,60,'S.shot={tx:GX+.5,th:.7,pw:.5}; kick(shotFrom(S.shot));')):
        await E("(()=>{ heroId=%d; heroNum=0; curCat=%d; intro(2); $('bPlay').click(); if(TUT) saltaTut(); for(let i=0;i<%d;i++){ update(1/60); sync(1/60); updCam(1/60); } %s for(let i=0;i<14;i++){ update(1/60); sync(1/60); updCam(1/60); } renderer.render(scene,camera); })()"%(h,c,k,x)); im.append(await pg.screenshot())
      o=Image.new('RGB',(402*3,800)); [o.paste(Image.open(io.BytesIO(x)),(402*i,0)) for i,x in enumerate(im)]; o.save('/tmp/kit3.png')
    print('errores',errs[:5]); await b.close()
asyncio.run(main())
