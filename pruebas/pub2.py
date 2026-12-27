import asyncio,sys,json
from playwright.async_api import async_playwright
T='/home/claude/t/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for lang,vp in (('es',(402,874)),):
      cx=await b.new_context(viewport={'width':vp[0],'height':vp[1]},service_workers='block',locale='es-ES'); pg=await cx.new_page(); errs=[]; red=[]
      pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text and errs.append(m.text[:200]))
      async def rt(r):
        u=r.request.url
        if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
        elif u.split('?')[0].endswith('8124/'):
          h=open('/home/claude/hero-stick/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"; assert h.count(a)==1
          await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
        elif 'localhost' in u: await r.continue_()
        else: red.append(r.request.method+' '+u+' '+(r.request.post_data or '')[:60]+(r.request.post_data or '')[-30:]); await r.abort()
      await pg.route('**/*',rt)
      await pg.add_init_script("if(!localStorage.getItem('x')){localStorage.setItem('x','1');localStorage.setItem('stickhero-lang','%s');localStorage.setItem('stickhero-cat-best',JSON.stringify({'0-0':3,'0-11':2,'1-3':1}));localStorage.setItem('stickhero-cat-cur','1');localStorage.setItem('stickhero-contra-racha','7');localStorage.setItem('stickhero-ranking','{}');}"%lang)
      await pg.goto('http://localhost:8124/'); E=lambda c:pg.evaluate("c=>window.__e(c)",c)
      await pg.wait_for_function("document.getElementById('nov').classList.contains('show')",timeout=60000); await pg.wait_for_timeout(3000)
      print(lang,await E("JSON.stringify({FIS:!!FIS,CAI:!!CAI,BIO:BIO.on,LAB:!!LAB,ENSAYO,PRUEBA,best,curCat,bestStreak,un:unlocked(1),rk:localStorage.getItem('stickhero-ranking'),fk:localStorage.getItem('okhero-fisica-114'),lab:document.querySelectorAll('[data-lab]').length})"))
      await pg.screenshot(path=f'/tmp/n_{lang}0.png')
      await pg.click('#novOk')
      print('fallo en plena jugada:',await E("""(()=>{ window.requestAnimationFrame=()=>0; curCat=7; intro(7); $('bPlay').click(); if(TUT) saltaTut(); for(let k=0;k<20;k++){update(1/60);sync(1/60);} const g=CAI; FIS.predice=()=>{throw Error('prueba')}; predict(1,-9,2); const r=[!!FIS,!!CAI]; S.shot={tx:GX+.5,th:.7,pw:.3}; kick(shotFrom(S.shot)); for(let k=0;k<200;k++){update(1/60);sync(1/60);} return JSON.stringify([r,mode,isFinite(S.ball.x)]); })()"""))
      await pg.evaluate("localStorage.setItem('okhero-fisica-114','3')"); await pg.evaluate("addEventListener('pagehide',()=>localStorage.setItem('okhero-fisica-114','3'))"); await pg.reload(); await pg.wait_for_timeout(9000); print('tras tres cierres seguidos',await E("JSON.stringify([!!FIS,!!CAI,BIO.on,mode])"))
      print('errores',errs,'red',red[:4]); await cx.close()
asyncio.run(main())
