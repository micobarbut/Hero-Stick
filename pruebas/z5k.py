import asyncio,sys
from playwright.async_api import async_playwright
T='/home/claude/t/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':402,'height':760},service_workers='block',locale='es-ES')
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    async def rt(r):
      if 'three.min.js' in r.request.url: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif 'index.html' in r.request.url:
        h=open('/home/claude/nx/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"; assert h.count(a)==1
        await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in r.request.url: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt)
    await pg.add_init_script('localStorage.setItem("stickhero-tut",'+repr('["chut","mueve","recula","finta","rechace","pase","primera","pared","borde","bloqueo","tri","aros","picada","aclarado","alto","aire","detras"]')+')'); await pg.add_init_script('localStorage.setItem("stickhero-kit",JSON.stringify({e:100,c:[12,0],p:[12,0],m:[12,0]}))'); await pg.goto('http://localhost:8123/index.html'); await pg.wait_for_timeout(2500); print('carga',errs)
    ev0=pg.evaluate
    async def E(c,a=None): return await ev0("([c,a])=>{const f=window.__e('('+c+')'); return typeof f==='function'?f(a):f}",[c,a])
    # bucle parado: se avanza a mano
    await E("()=>{ window.__raf=requestAnimationFrame; window.requestAnimationFrame=()=>0; window.adv=(n,dt=1/60)=>{ for(let i=0;i<n;i++){ update(dt); sync(dt); updCam(dt);} renderer.render(scene,camera); draw2d(); } }")
    await pg.wait_for_timeout(300)
    async def shot(name): await pg.screenshot(path=T+name+'.png')
    async def fire(dx,dy,steps=6):
      await E("""([dx,dy,n])=>{ const r=c2d.getBoundingClientRect(),x=200,y=620,t=performance.now(); c2d.setPointerCapture=()=>{};
        const ev=(k,x,y,tt)=>{const e=new PointerEvent(k,{clientX:x+r.left,clientY:y+r.top,pointerId:1,bubbles:true}); Object.defineProperty(e,'timeStamp',{value:tt}); c2d.dispatchEvent(e)};
        ev('pointerdown',x,y,t); for(let i=1;i<=n;i++) ev('pointermove',x+dx*i/n,y+dy*i/n,t+i*25); window.__up=()=>ev('pointerup',x+dx,y+dy,t+n*25+5); }""",[dx,dy,steps])


    print('i18n',await E("""()=>{ const src=document.scripts[document.scripts.length-1].textContent, f=new Set(), re=/\\b_\\((['"])((?:\\\\.|(?!\\1).)*)\\1/g; let m; while(m=re.exec(src)) f.add(m[2].replace(/\\\\'/g,"'")); const re2=/finish\\((?:true|false),\\s*(?:[^'"]*\\?)?'([^']+)'(?::'([^']+)')?/g; while(m=re2.exec(src)){ f.add(m[1]); if(m[2]) f.add(m[2]); } NAMES.forEach(x=>f.add(x)); CATEG.forEach(x=>{f.add(x.name);f.add(x.ages);}); Object.values(JUG).forEach(p=>{f.add(p.t);f.add(p.n);}); Object.values(OBT).concat(Object.values(OBL)).forEach(x=>f.add(x)); for(let c=0;c<8;c++) for(let i=0;i<12;i++){ const q=lvInfo(c,i); f.add(q.name); f.add(q.tipo); } [3,7].forEach(i=>f.add(makeLevel(i,false,0).brief)); Object.values(MAT).forEach(x=>x.n&&f.add(x.n)); Object.values(LEC).forEach(L=>{ f.add(L.n); L.p.forEach(p=>f.add(p.t)); }); f.add('¡Bien hecho!'); f.add('Otra vez: tú puedes.'); const fijo=new Set(); const w=document.createTreeWalker($('stage'),NodeFilter.SHOW_TEXT); return JSON.stringify({falta:[...f].filter(k=>!TXT[k]&&k.trim()),incompletas:Object.keys(TXT).filter(k=>TXT[k].length!==3||TXT[k].some(x=>!x)),ayuda:Object.keys(NOV).map(l=>l+':'+Object.keys(NOV[l].g).length+'/'+NOV[l].n.length+'/'+NOV[l].r.length)}); }"""))
    await E("()=>{ setLang('es'); }")
    r=await E("""()=>{ const real=renderer.render; renderer.render=()=>{}; SND.play=()=>{}; const st=window.setTimeout; const out={part:0,gol:0,fallo:{},malos:[]}; const R=Math.random; c2d.setPointerCapture=()=>{};
      let T=performance.now()+1000; const ev=(k,x,y)=>{ const e=new PointerEvent(k,{clientX:x,clientY:y,pointerId:1,bubbles:true}); Object.defineProperty(e,'timeStamp',{value:T}); c2d.dispatchEvent(e); };
      const mira=(q)=>{ const nums=[S.ball.x,S.ball.y,S.ball.z,S.ball.vx,S.ball.vy,S.team[0].x,S.team[0].y,S.gk.x,S.gk.y,camera.position.x,camera.position.y,camera.position.z,camera.fov,...S.riv.flatMap(r=>[r.x,r.y])]; if(nums.some(n=>!isFinite(n))) { out.malos.push('NaN '+q); return true; } const f=figs.team[0]; if(!isFinite(f.rig.scale.y)||!isFinite(f.root.position.x)||!isFinite(f.head.position.y)||!isFinite(f.stick.position.x)) { out.malos.push('NaN figura '+q); return true; } if(S.team[0].x<-1||S.team[0].x>W+1||S.team[0].y<-1||S.team[0].y>L+2) { out.malos.push('fuera de pista '+q); return true; } return false; };
      for(let n=0;n<900;n++){ const c=n%8, l=Math.floor(R()*13), q='cat'+c+' niv'+(l+1); try{ if(l===12){ curCat=c; startEndless(); if(R()<.5){ streak=Math.floor(R()*20); start(); } } else { curCat=c; intro(l); if(l===3&&R()<.5) $('bJugada').click(); else $('bPlay').click(); }
        let x=200,y=600,abajo=false,fr=0,paso=0; const corta=R()<.12?R()*300:1e9; for(;fr<3600;fr++){ T+=16.7; if(!paused){ update(1/60*(R()<.02?3:1)); sync(1/60); emoTick(1/60);} sonidos(1/60); updCam(1/60); if(fr%7===0&&S.lv&&mira(q+' '+mode)) break;
          if(fr>corta){ if(R()<.5){ pause(); resume(); } else { pause(); $('bQuit').click(); break; } }
          if($('ovRes').classList.contains('show')) break;
          if(R()<.004) resize(); 
          if(mode==='ended'){ if(R()<.01) ev('pointerdown',x,y); continue; }
          if(!abajo){ if(R()<.12){ abajo=true; x=100+R()*200; y=520+R()*120; ev('pointerdown',x,y); paso=0; } }
          else { paso++; const lat=mode==='run'||R()<.5; x=Math.max(5,Math.min(395,x+(R()-.5)*(lat?70:14))); if(mode!=='run'&&R()<.7) y-=R()*34; y=Math.max(30,y); ev('pointermove',x,y); if(paso>5+R()*40){ ev('pointerup',x,y); abajo=false; } } }
        if(abajo) ev('pointerup',x,y); out.part++; if(fr>=3600) out.malos.push('atascado '+q+' modo '+mode+' loose '+S.loose+' ts '+S.ts+' ctrl '+S.ctrl); if(S.result){ if(S.result.goal) out.gol++; else out.fallo[S.result.msg]=(out.fallo[S.result.msg]||0)+1; if($('ovRes').classList.contains('show')&&R()<.3){ const b=['bAgain','bNext','bBack2'][Math.floor(R()*3)]; if($(b).style.display!=='none') $(b).click(); } } }catch(e){ out.malos.push('ERROR '+q+': '+e.message+' '+(e.stack||'').split('\\n')[1]); } if(out.malos.length>12) break; }
      renderer.render=real; return JSON.stringify(out); }""")
    print('robot',r); print('errores',errs[:10])
    print(await E("()=>JSON.stringify({geo:renderer.info.memory.geometries,tex:renderer.info.memory.textures,hijos:scene.children.length,memo:Object.keys(memo).length})"))
    await b.close()
asyncio.run(main())
