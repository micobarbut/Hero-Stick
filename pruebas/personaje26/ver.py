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
    ks=[]
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden'); $('stage').querySelectorAll('.hud').forEach(o=>o.style.visibility='hidden')")
    for cat in map(int,(sys.argv[2] if len(sys.argv)>2 else '1,3,5,6,7').split(',')):
      for id in ((26,7) if len(sys.argv)>1 and sys.argv[1]=='x' else (26,)):
        for j,(an,zo) in enumerate(((0,1),(.75,1),(1.57,1),(3.14,1),(.35,0))):
          await E("""(()=>{ const cat=%d,an=%f,zo=%d,id=%d; if(window._f){ scene.remove(_f.root); } if(demo) demo.root.visible=false; const f=window._f=makeHero(id,cat,0,1); const e=CATEG[cat].h/1.77; f.root.scale.set(e,e,e); f.p=HP.stand(); applyHero(f); f.root.position.set(0,0,-19); f.root.rotation.y=0; f.root.updateMatrixWorld(true); const w=f.head.getWorldPosition(V3()), c=zo?w.clone().add(V3(0,.03,0)):V3(0,.88*e,-19), d=zo?1.0:3.1*e; camera.clearViewOffset(); setFov(zo?36:40); camera.position.set(c.x+Math.sin(an)*d,c.y+(zo?.03:.15),c.z+Math.cos(an)*d); camera.lookAt(c.x,c.y,c.z); camera.updateMatrixWorld(); renderer.render(scene,camera); })()"""%(cat,an,zo,id))
          k=f'/tmp/c26_{id}_{cat}_{j}.png'; d=await E("(()=>{ renderer.render(scene,camera); return renderer.domElement.toDataURL('image/png'); })()"); import base64; open(k,'wb').write(base64.b64decode(d.split(',')[1])); ks.append(k)
    import subprocess; subprocess.run(['montage',*ks,'-gravity','center','-crop','100%x54%+0+0','+repage','-tile','10x' if len(sys.argv)>1 and sys.argv[1]=='x' else '5x','-geometry','300x+2+2','/tmp/c26.png']); print(errs[:4]); await b.close()
asyncio.run(main())
