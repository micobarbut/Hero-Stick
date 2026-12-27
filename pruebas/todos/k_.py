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
    print(await E("JSON.stringify(['1n','1m','1j','1a'].map(i=>{ const g=cab3Geo(i); g.computeBoundingBox(); const b=g.boundingBox; return [i,b.min.toArray().map(v=>+v.toFixed(3)),b.max.toArray().map(v=>+v.toFixed(3)),RASGOS[i]]; }))"))
    print(await E("(()=>{const s=poseKeeper.toString(); const i=s.indexOf('la ca'); return s.slice(i,i+1500)})()")); await b.close()
asyncio.run(main())
