# cabeza del portero en movimiento, vista desde la cámara del juego: python3 cabport.py salida.png [cat] [filtro]
import asyncio,sys,base64,io,json
sys.path.insert(0,'/home/claude/t'); from playwright.async_api import async_playwright; from PIL import Image,ImageDraw
T='/home/claude/t/'; OUT=sys.argv[1]; CAT=int(sys.argv[2]) if len(sys.argv)>2 else 7; FIL=sys.argv[3].split(',') if len(sys.argv)>3 else None; N=10; W=240
ES=[('parada izq',"S.shot={tx:GX+.7,th:.7,pw:.5}; kick(shotFrom(S.shot));",0,.07),('parada baja',"S.shot={tx:GX-.7,th:.15,pw:.6}; kick(shotFrom(S.shot));",0,.07),('sigue al jugador',"",0,.12)]+[(n,"finish(true,'x'); S.anim={h:0,p:0,d:0,g:0,...S.anim,d:%d};"%i,3.1,.14) for i,n in enumerate(['busca','esconde','sentado','encoge','mareado'])]+[(n,"finish(false,'x'); S.anim={h:0,p:0,d:0,g:0,...S.anim,g:%d};"%i,.5,.16) for i,n in enumerate(['nonono','sumo','abanico','sixseven','muro','corona'])]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); pg=await b.new_page(viewport={'width':402,'height':800},service_workers='block',locale='es-ES'); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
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
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')")
    L=[e for e in ES if not FIL or e[0] in FIL]; o=Image.new('RGB',(150+N*W,len(L)*W),(28,28,27)); d=ImageDraw.Draw(o)
    for r,(n,pre,t0,dt) in enumerate(L):
      js="""(()=>{ curCat=%d; heroNum=0; intro(2); $('bPlay').click(); if(TUT) saltaTut(); const st=n=>{ for(let i=0;i<n;i++){ update(1/60); sync(1/60); updCam(1/60); } }; st(40); S.team[0].y=GY+%f; st(6); %s st(%d); const out=[], lg=[], rt=new THREE.WebGLRenderTarget(340,340), cam=new THREE.PerspectiveCamera(10,1,.05,80), px=new Uint8Array(340*340*4), cv=document.createElement('canvas'); cv.width=340*%d; cv.height=340; const g=cv.getContext('2d'), P=V3(), Q=V3(); let pj=0, sal=0, ant='', aq=null, mx=0;
      for(let k=0;k<%d;k++){ for(let q=0;q<%d;q++){ if(%d&&S.team[0]){ S.team[0].x=GX+2.2*Math.sin((k*%d+q)/60*2.2); } st(1); const f=figs.gk; f.root.updateMatrixWorld(true); f.head.getWorldPosition(P); camera.getWorldPosition(Q); cam.position.copy(Q); const D=Q.distanceTo(P), s=gkScale()*(f.ni||1); cam.fov=2*Math.atan(.36*s/D)*57.3; cam.updateProjectionMatrix(); cam.lookAt(P.x,P.y+.03*s,P.z); cam.updateMatrixWorld(); fielMira(cam); const h=f.fiel, e=h.cas?'c':h.par+h.lad; if(ant&&e!==ant) sal++; ant=e; const wq=f.head.getWorldQuaternion(new THREE.Quaternion()); if(aq) mx=Math.max(mx,aq.angleTo(wq)*57.3*60); aq=wq.clone(); }
        renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene,cam); renderer.readRenderTargetPixels(rt,0,0,340,340,px); renderer.setRenderTarget(null); const im=g.createImageData(340,340); for(let y=0;y<340;y++) im.data.set(px.subarray((339-y)*1360,(340-y)*1360),y*1360); for(let i=3;i<im.data.length;i+=4) im.data[i]=255; g.putImageData(im,k*340,0); const h=figs.gk.fiel; lg.push(h.par+(h.lad?'2':'1')+' '+Math.round(h.th*57.3)); }
      rt.dispose(); return JSON.stringify({u:cv.toDataURL('image/png'),lg,sal,mx:Math.round(mx)}); })()"""%(CAT,5 if 'parada' in n else 7,pre,int(t0*60),N,N,round(dt*60),1 if n.startswith('sigue') else 0,round(dt*60))
      R=json.loads(await E(js)); im=Image.open(io.BytesIO(base64.b64decode(R['u'].split(',')[1]))).convert('RGB').resize((N*W,W),Image.LANCZOS); o.paste(im,(150,r*W)); d.text((6,r*W+70),n+'\ncambios '+str(R['sal'])+'\nmax '+str(R['mx'])+' gr/s',fill=(239,232,203))
      for i,t in enumerate(R['lg']): d.text((154+i*W,r*W+4),t,fill=(255,140,40))
      print(n,'cambios de dibujo',R['sal'],'giro máx',R['mx'])
    o.save(OUT); print(errs[:3]); await b.close()
asyncio.run(main())
