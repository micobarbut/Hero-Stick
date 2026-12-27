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
    import base64; ks=[]
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')")
    for n,(c,pre,k,g) in enumerate([(1,'',30,0),(3,"S.shot={tx:GX+.7,th:.7,pw:.5}; kick(shotFrom(S.shot));",28,0),(6,"S.shot={tx:GX-.7,th:.2,pw:.6}; kick(shotFrom(S.shot));",26,0),(7,"finish(true,'x');",90,0),(1,"finish(false,'x');",80,0),(7,'',60,1.5),(3,'',60,-1.5),(6,'',60,2.8)]):
        await E("""(()=>{ curCat=%d; heroId=[7,3,8,10][%d%%4]; intro(2); $('bPlay').click(); if(TUT) saltaTut(); for(let i=0;i<30;i++){ update(1/60); sync(1/60);} S.team[0].y=GY+5; %s for(let i=0;i<%d;i++){ update(1/60); sync(1/60); updCam(1/60);} const f=figs.gk, w=f.hip.getWorldPosition(V3()), a=f.root.rotation.y+%f; camera.clearViewOffset(); setFov(34); const s=S.lv.sc; camera.position.set(w.x+3*s*Math.sin(a),1.1*s,w.z+3*s*Math.cos(a)); camera.lookAt(w.x,.6*s,w.z); camera.updateMatrixWorld(); renderer.render(scene,camera); })()"""%(c,n,pre,k,g)); q=f'/tmp/po_{n}.png'; d=await E("(()=>{ renderer.render(scene,camera); return renderer.domElement.toDataURL('image/png'); })()"); open(q,'wb').write(base64.b64decode(d.split(',')[1])); ks.append(q)
    import subprocess; subprocess.run(['montage',*ks,'-tile','8x','-geometry','300x+2+2','/tmp/pj.png']); print([e for e in errs if 'flat' not in e][:4]); await b.close()
asyncio.run(main())
