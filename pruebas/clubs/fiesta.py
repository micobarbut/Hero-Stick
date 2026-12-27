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
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:okhero-novedades','0.3');localStorage.setItem('ensayo:stickhero-hero','26');localStorage.setItem('ensayo:stickhero-mano','diestro');localStorage.setItem('ensayo:stickhero-kit',JSON.stringify({e:100,c:[12,0],p:[12,0],m:[12,0]}))"); await pg.goto('http://localhost:8124/next/'); await pg.wait_for_timeout(12000)
    E=lambda c:pg.evaluate("c=>window.__e(c)",c); print(await E("JSON.stringify([heroId,cabezas.ok,CAB_DIR,!!cabTex['26a'],!!cabTex['2615j']])"))
    import base64; ks=[]
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')")
    for n in range(10):
      for t in (55,120):
        await E("""(()=>{ document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); curCat=[1,3,6,7][%d%%4]; heroId=[3,8,10,5,107,14,7,11,3,8][%d]; intro(2); $('bPlay').click(); if(TUT) saltaTut(); for(let i=0;i<20;i++){ update(1/60); sync(1/60);} S.team[0].y=GY+6; finish(%s,'x'); if(%s) S.anim.h=%d%%FEST.length; for(let i=0;i<%d;i++){ update(1/60); sync(1/60); updCam(1/60);} const f=figs.team[0], w=f.hip.getWorldPosition(V3()), a=f.root.rotation.y+.35; camera.clearViewOffset(); setFov(40); const s=S.lv.sc; camera.position.set(w.x+3.2*s*Math.sin(a),1.3*s,w.z+3.2*s*Math.cos(a)); camera.lookAt(w.x,.85*s,w.z); camera.updateMatrixWorld(); renderer.render(scene,camera); })()"""%(n,n,'true' if n<8 else 'false','true' if n<8 else 'false',n*5+1,t)); k=f'/tmp/fe_{n}_{t}.png'; d=await E("(()=>{ renderer.render(scene,camera); return renderer.domElement.toDataURL('image/png'); })()"); open(k,'wb').write(base64.b64decode(d.split(',')[1])); ks.append(k)
    import subprocess; subprocess.run(['montage',*ks,'-tile','10x','-geometry','240x+2+2','/tmp/fe.png']); print([e for e in errs if 'flat' not in e][:4]); await b.close()
asyncio.run(main())
