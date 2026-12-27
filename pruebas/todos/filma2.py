# cabeza del portero en movimiento, vista desde la cámara del juego: python3 cabport.py salida.png [cat] [filtro]
import asyncio,sys,base64,io,json
sys.path.insert(0,'/home/claude/t'); from playwright.async_api import async_playwright; from PIL import Image,ImageDraw
T='/home/claude/t/'; PU,DIR,OUT=sys.argv[1:4]; import os; os.makedirs(OUT,exist_ok=True)
ES=[('parada izq',"S.shot={tx:GX+.7,th:.7,pw:.5}; kick(shotFrom(S.shot));",0,.07),('parada baja',"S.shot={tx:GX-.7,th:.15,pw:.6}; kick(shotFrom(S.shot));",0,.07),('sigue al jugador',"",0,.12)]+[(n,"finish(true,'x'); S.anim={h:0,p:0,d:0,g:0,...S.anim,d:%d};"%i,.5,.16) for i,n in enumerate(['busca','esconde','sentado','encoge','mareado'])]+[(n,"finish(false,'x'); S.anim={h:0,p:0,d:0,g:0,...S.anim,g:%d};"%i,.5,.16) for i,n in enumerate(['nonono','sumo','abanico','sixseven','muro','corona'])]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); pg=await b.new_page(viewport={'width':402,'height':800},service_workers='block',locale='es-ES'); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    async def rt(r):
      u=r.request.url
      if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif u.split('?')[0].endswith('/next/'):
        h=open(DIR+'/next/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"; assert a in h
        await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:okhero-novedades','0.3');localStorage.setItem('ensayo:stickhero-hero','26');localStorage.setItem('ensayo:stickhero-mano','diestro')"); await pg.goto('http://localhost:'+PU+'/next/')
    E=lambda c:pg.evaluate("c=>window.__e(c)",c)
    await pg.wait_for_function("()=>window.__e&&window.__e('cabezas.ok')",timeout=90000); await pg.wait_for_timeout(5000)
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')")
    k=0
    CL=[(7,'lento','',7,0,110,2),(7,'sigue',"",7,0,66,0),(3,'baja',"S.shot={tx:GX-.7,th:.15,pw:.6}; kick(shotFrom(S.shot));",5,0,40,-1),(7,'nonono',"finish(false,'x'); S.anim.g=0;",7,30,60,-1),(1,'mareado',"finish(true,'x'); S.anim.d=4;",7,170,80,-1),(6,'busca',"finish(true,'x'); S.anim.d=0;",7,240,70,-1)]
    for c,n,pre,dy,t0,nf,sg in CL:
      await E("""(()=>{ let sd=7; Math.random=()=>{ sd=(sd*16807)%%2147483647; return sd/2147483647; }; curCat=%d; heroNum=0; intro(2); $('bPlay').click(); if(TUT) saltaTut(); const st=n=>{ for(let i=0;i<n;i++){ update(1/60); sync(1/60); updCam(1/60); } }; window.__st=st; st(40); S.team[0].y=GY+%d; st(6); %s st(%d); window.__cam=new THREE.PerspectiveCamera(10,1,.05,80); window.__rt=window.__rt||new THREE.WebGLRenderTarget(960,960); })()"""%(c,dy,pre,t0))
      for f in range(nf):
        u=await E("""(()=>{ const P=V3(), Q=V3(), cam=window.__cam, R=960; %s window.__st(%d); const f=figs.gk; f.root.updateMatrixWorld(true); f.torso.getWorldPosition(P); P.y+=.50*gkScale(); camera.getWorldPosition(Q); cam.position.copy(Q); const D=Q.distanceTo(P), s=gkScale()*1.4; cam.fov=2*Math.atan(.34*s/D)*57.3; cam.updateProjectionMatrix(); const T=window.__T&&window.__T.distanceTo(P)<.6&&%d?window.__T.lerp(P,.25):(window.__T=P.clone()); cam.lookAt(T); cam.updateMatrixWorld(); const o=S.team[0]&&figs.team[0]; if(o) o.root.visible=false; const rt=window.__rt; renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene,cam); const px=new Uint8Array(R*R*4); renderer.readRenderTargetPixels(rt,0,0,R,R,px); renderer.setRenderTarget(null); const cv=document.createElement('canvas'); cv.width=cv.height=R; const g=cv.getContext('2d'), im=g.createImageData(R,R); for(let y=0;y<R;y++) im.data.set(px.subarray((R-1-y)*R*4,(R-y)*R*4),y*R*4); for(let i=3;i<im.data.length;i+=4) im.data[i]=255; g.putImageData(im,0,0); const c2=document.createElement('canvas'); c2.width=c2.height=540; const h=c2.getContext('2d'); h.imageSmoothingQuality='high'; h.drawImage(cv,0,0,540,540); return c2.toDataURL('image/jpeg',.92); })()"""%("S.team[0].x=GX+2.4*Math.sin(%f);"%(f/30*2.8) if sg==0 else "S.team[0].x=GX+2.4*Math.sin(%f);"%(f/60*2.8) if sg==2 else "",1 if sg==2 else 2,1 if f else 0)); open(f'{OUT}/{k:04d}.jpg','wb').write(base64.b64decode(u.split(',')[1])); k+=1
      print(n,k,errs[:2],flush=True)
    await b.close()
asyncio.run(main())
