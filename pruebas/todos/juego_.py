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
    for n,cat in (('a',0),):
      await E("(()=>{ curCat=%d; sexo=0; later=true; show('ovHero'); heroUI(); if(demo){scene.remove(demo.root);demo=null;} })()"%cat); await pg.wait_for_timeout(3500); await pg.screenshot(path=f'/tmp/s_{n}.png')
    for n,cat,k,acc,he in (('f',1,60,'',3),('g',3,95,'',8),('h',5,60,'S.shot={tx:GX+.5,th:.7,pw:.5}; kick(shotFrom(S.shot));',10),('i',7,60,'S.shot={tx:GX+.5,th:.7,pw:.5}; kick(shotFrom(S.shot));',3),('j',7,40,"S.team[0].ko=1; finish(false,'Te roban la bola');",8),('k',6,70,'',107),('l',3,60,'S.shot={tx:GX+.5,th:.7,pw:.5}; kick(shotFrom(S.shot));',14),('m',7,80,'',11)):
      await E("(()=>{ window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); heroId=%d; curCat=%d; intro(2); $('bPlay').click(); if(TUT) saltaTut(); for(let i=0;i<%d;i++){ update(1/60); sync(1/60); updCam(1/60);} %s for(let i=0;i<150;i++){ update(1/60); sync(1/60); updCam(1/60);} document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); renderer.render(scene,camera); draw2d(); })()"%(he,cat,k if not acc else 30,acc)); await pg.screenshot(path=f'/tmp/s_{n}.png'); print(await E("mode+' '+(S.result?S.result.goal:'')"))
    print(errs[:4]); await b.close()
asyncio.run(main())
