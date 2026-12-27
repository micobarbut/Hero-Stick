import asyncio,sys
sys.path.insert(0,'/home/claude/t'); from playwright.async_api import async_playwright
T='/home/claude/t/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); pg=await b.new_page(viewport={'width':402,'height':800},service_workers='block',locale='es-ES'); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text and errs.append(m.text[:200]))
    async def rt(r):
      u=r.request.url
      if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif u.split('?')[0].endswith('/next/'):
        h=open('/home/claude/hero-stick/next/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"
        await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:okhero-novedades','0.3');localStorage.setItem('ensayo:stickhero-hero','26');localStorage.setItem('ensayo:stickhero-mano','diestro')"); await pg.goto('http://localhost:8124/next/'); await pg.wait_for_timeout(12000)
    E=lambda c:pg.evaluate("c=>window.__e(c)",c); print(await E("JSON.stringify([heroId,cabezas.ok,CAB_DIR,!!cabTex['26a'],!!cabTex['2615j']])"))
    import base64
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')"); ks=[]
    for cat,id,dx,dz in ((1,26,0,.72),(1,26,-.5,.5),(5,26,0,.72),(5,26,-.5,.5),(5,26,-.72,.05),(7,26,0,.72),(7,26,-.5,.5)):
      for x in ('n','feliz','grito','fuerza','susto','pena','dolor','ojos'):
        await E("""(()=>{ const cat=%d; if(window._f) scene.remove(_f.root); if(demo) demo.root.visible=false; const f=window._f=makeHero(%d,cat,0,1); for(let i=0;i<4;i++) gesto(f,'%s',.3); const e=CATEG[cat].h/1.77; f.root.scale.set(e,e,e); f.p=HP.stand(); applyHero(f); f.root.position.set(0,0,-19); f.root.updateMatrixWorld(true); const w=f.head.getWorldPosition(V3()); camera.clearViewOffset(); setFov(36); camera.position.set(w.x+(%f),w.y,w.z+(%f)); camera.lookAt(w); camera.updateMatrixWorld(); renderer.render(scene,camera); })()"""%(cat,id,x,dx,dz)); k=f'/tmp/x_{cat}_{dx}_{x}.png'; d=await E("(()=>{ renderer.render(scene,camera); return renderer.domElement.toDataURL('image/png'); })()"); open(k,'wb').write(base64.b64decode(d.split(',')[1])); ks.append(k)
    import subprocess; subprocess.run(['montage',*ks,'-gravity','center','-crop','100%x50%+0+0','+repage','-tile','8x','-geometry','220x+2+2','/tmp/x26.png']); print(errs[:4]); await b.close()
asyncio.run(main())
