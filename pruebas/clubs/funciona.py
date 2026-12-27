# mira una equipación en el juego: python3 prueba.py 100  -> /tmp/kit1.png (pantalla), /tmp/kit2.png (cuerpo, 4 vistas x jugadores), /tmp/kit3.png (partida)
import asyncio,sys,base64,io
sys.path.insert(0,'/home/claude/t'); from playwright.async_api import async_playwright; from PIL import Image
T='/home/claude/t/'; K=int(sys.argv[1]); que=sys.argv[2] if len(sys.argv)>2 else '123'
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
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:okhero-novedades','0.3');localStorage.setItem('ensayo:stickhero-hero','26');localStorage.setItem('ensayo:stickhero-mano','diestro')"); await pg.goto('http://localhost:8124/next/')
    E=lambda c:pg.evaluate("c=>window.__e(c)",c)
    await pg.wait_for_function("()=>window.__e&&window.__e('cabezas.ok')",timeout=90000); await pg.wait_for_timeout(5000)
    R={}
    J=lambda c:E("JSON.stringify("+c+")")
    await E("curCat=7; kit={e:6,c:[8,0],p:[8,0],m:[8,0]}; eMia=6; setKit(); abreKit('ovMenu')")
    await pg.click('#kitZ [data-z=k]'); await pg.click(f'#kitK [data-k="{K}"]'); await pg.wait_for_timeout(1500); print('puesta',await J("[kit.e,eMia,kitSig()]"))
    await pg.click('#kitK [data-k="0"]'); print('tu diseño',await J("[kit.e,kit.c]"))
    await pg.click(f'#kitK [data-k="{K}"]'); await pg.click('#kitZ [data-z=p]'); await pg.click('#kitC [data-c="3"]'); print('cambia un color',await J("[kit.e,kit.p]")); await pg.click('#kitZ [data-z=c]'); await pg.click('#kitE [data-e="4"]'); print('estampado',await J("[kit.e]"))
    await pg.click('#kitZ [data-z=k]'); await pg.click(f'#kitK [data-k="{K}"]')
    for w,h in ((320,568),(360,640),(430,932)):
      for l in ('es','ca','en','pt'):
        await pg.set_viewport_size({'width':w,'height':h}); await E(f"lang='{l}'; FIX.forEach(f=>f()); kitUI()"); await pg.wait_for_timeout(250)
        z=await pg.evaluate("()=>{ const o=document.querySelector('#ovKit'), L=[...o.querySelectorAll('button,b,small,h2')].filter(e=>e.offsetParent); return {fuera:L.filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1||r.left<-1||r.bottom>innerHeight+1&&!e.closest('#kitK')}).map(e=>e.textContent), corta:L.filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent), t:[...document.querySelectorAll('#kitZ button,#kitK b,#kitK small')].map(e=>e.textContent)} }"); print(w,l,z)
      await pg.screenshot(path=f'/tmp/p{w}.png')
    await pg.set_viewport_size({'width':402,'height':800}); await pg.reload(); await pg.wait_for_function("()=>window.__e&&window.__e('cabezas.ok')",timeout=90000); print('tras recargar',await J("[kit.e,eMia,kitSig(),kz]"))
    await E("mode='menu'; me=me||{}; me.name='Laia'; menu()"); await pg.wait_for_timeout(1500); a=await E('demo.id'); await E("me.name='Pol'"); await pg.wait_for_timeout(1500); print('cambio de nombre',a,'->',await E('demo.id'), await E("Object.keys(memo).filter(k=>k.startsWith('shirt')).join(' ')"))
    print('datos raros',await J("[kitOk({e:100,c:[1,2],p:[1,2],m:[1,2]}),kitOk({e:777,c:[1,2],p:[1,2],m:[1,2]}),kitOk({e:3,c:[1,2],p:[1,2],m:[1,99]})]"))
    print('otro móvil',await E("(async()=>{ kit={e:0,c:[1,0],p:[1,0],m:[1,0]}; kitAt=1; mode='menu'; const o=window.fetch; let v=0; window.fetch=async(u,x)=>{ if(String(u).includes('hs_sync_kit')){ v=x.body; return new Response(JSON.stringify({kit:{e:100,c:[2,0],p:[2,0],m:[2,0],n:9,h:7},at:Date.now()}),{status:200,headers:{'content-type':'application/json'}}); } return o(u,x); }; me=me||{id:'x',secret:'y',name:'z'}; try{ await syncKit(); }catch(e){ return 'fallo '+e; } window.fetch=o; return JSON.stringify([kit.e,heroNum,heroId,eMia,v]); })()"))
    print('errores',errs[:5]); await b.close()
asyncio.run(main())
