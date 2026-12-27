import asyncio,sys,json
from playwright.async_api import async_playwright
T='/home/claude/t/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for lang,vp in (('es',(402,874)),('ca',(360,640)),('en',(402,874)),('pt',(320,568))):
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
      over=await E("(()=>{const r=[];for(const k of ['gestos','nuevo','reglas']){document.querySelector('#novS [data-t='+k+']').click(); const c=$('novC'); r.push([k,c.scrollWidth-c.clientWidth,c.scrollHeight,c.clientHeight,[...document.querySelectorAll('#novS button')].some(b=>b.scrollWidth>b.clientWidth+1)]);}return JSON.stringify(r)})()"); print(over)
      if lang in('es','pt'):
        await E("document.querySelector('#novS [data-t=gestos]').click()"); await pg.evaluate("document.getElementById('novC').scrollTop=430"); await pg.wait_for_timeout(300); await pg.screenshot(path=f'/tmp/n_{lang}1.png')
        await pg.evaluate("document.getElementById('novC').scrollTop=4000"); await pg.wait_for_timeout(300); await pg.screenshot(path=f'/tmp/n_{lang}2.png')
      await E("document.querySelector('#novS [data-t=nuevo]').click()"); await pg.wait_for_timeout(200); await pg.screenshot(path=f'/tmp/n_{lang}3.png')
      await pg.click('#novOk'); print('tras cerrar',await E("$('nov').classList.contains('show')+' '+OVS.filter(o=>$(o).classList.contains('show'))+' '+localStorage.getItem('okhero-novedades')")); 
      if lang=='es':
        await pg.reload(); await pg.wait_for_timeout(12000); print('segunda vez',await E("$('nov').classList.contains('show')+' '+OVS.filter(o=>$(o).classList.contains('show'))+' '+JSON.stringify(best)")); await E("later=true;menu()"); await pg.wait_for_timeout(500); await pg.screenshot(path='/tmp/n_menu.png'); await pg.click('#bRules'); await pg.wait_for_timeout(600); await pg.screenshot(path='/tmp/n_ayuda.png'); await pg.keyboard.press('Escape'); print('ayuda cerrada',await E("$('nov').classList.contains('show')"))
      print('errores',errs,'red',red[:4]); await cx.close()
asyncio.run(main())
