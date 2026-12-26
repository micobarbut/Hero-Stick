import asyncio,sys,json
from playwright.async_api import async_playwright
T='/home/claude/t/'
ROB=r"""(CFG)=>{ let sm=CFG.sem; const R0=Math.random; Math.random=()=>{ sm=(sm+0x6D2B79F5)|0; let t=Math.imul(sm^sm>>>15,1|sm); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; }; const real=renderer.render; renderer.render=()=>{}; SND.play=()=>{}; const st=window.setTimeout; const out={part:0,gol:0,fallo:{},malos:[]}; const R=Math.random; c2d.setPointerCapture=()=>{};
      let T=performance.now()+1000; const ev=(k,x,y)=>{ const e=new PointerEvent(k,{clientX:x,clientY:y,pointerId:1,bubbles:true}); Object.defineProperty(e,'timeStamp',{value:T}); c2d.dispatchEvent(e); };
      const mira=(q)=>{ const nums=[S.ball.x,S.ball.y,S.ball.z,S.ball.vx,S.ball.vy,S.team[0].x,S.team[0].y,S.gk.x,S.gk.y,camera.position.x,camera.position.y,camera.position.z,camera.fov,...S.riv.flatMap(r=>[r.x,r.y])]; if(nums.some(n=>!isFinite(n))) { out.malos.push('NaN '+q); return true; } const f=figs.team[0]; if(!isFinite(f.rig.scale.y)||!isFinite(f.root.position.x)||!isFinite(f.head.position.y)||!isFinite(f.stick.position.x)) { out.malos.push('NaN figura '+q); return true; } if(S.team[0].x<-1||S.team[0].x>W+1||S.team[0].y<-1||S.team[0].y>L+2) { out.malos.push('fuera de pista '+q); return true; } return false; };
      for(let n=0;n<CFG.n;n++){ const c=n%8, l=Math.floor(R()*13), q='cat'+c+' niv'+(l+1); try{ if(l===12){ curCat=c; startEndless(); if(R()<.5){ streak=Math.floor(R()*20); start(); } } else { curCat=c; intro(l); if(l===3&&R()<.5) $('bJugada').click(); else $('bPlay').click(); }
        let x=200,y=600,abajo=false,fr=0,paso=0; const corta=R()<.12?R()*300:1e9; for(;fr<3600;fr++){ T+=16.7; if(!paused){ update(1/60*(R()<.02?3:1)); sync(1/60); emoTick(1/60);} sonidos(1/60); updCam(1/60); if(fr%7===0&&S.lv&&mira(q+' '+mode)) break;
          if(fr>corta){ if(R()<.5){ pause(); resume(); } else { pause(); $('bQuit').click(); break; } }
          if($('ovRes').classList.contains('show')) break;
          if(R()<.004) resize(); 
          if(mode==='ended'){ if(R()<.01) ev('pointerdown',x,y); continue; }
          if(!abajo){ if(R()<.12){ abajo=true; x=100+R()*200; y=520+R()*120; ev('pointerdown',x,y); paso=0; } }
          else { paso++; const lat=mode==='run'||R()<.5; x=Math.max(5,Math.min(395,x+(R()-.5)*(lat?70:14))); if(mode!=='run'&&R()<.7) y-=R()*34; y=Math.max(30,y); ev('pointermove',x,y); if(paso>5+R()*40){ ev('pointerup',x,y); abajo=false; } } }
        if(abajo) ev('pointerup',x,y); out.part++; if(fr>=3600) out.malos.push('atascado '+q+' modo '+mode+' loose '+S.loose+' ts '+S.ts+' ctrl '+S.ctrl); if(S.result){ if(S.result.goal) out.gol++; else out.fallo[S.result.msg]=(out.fallo[S.result.msg]||0)+1; if($('ovRes').classList.contains('show')&&R()<.3){ const b=['bAgain','bNext','bBack2'][Math.floor(R()*3)]; if($(b).style.display!=='none') $(b).click(); } } }catch(e){ out.malos.push('ERROR '+q+': '+e.message+' '+(e.stack||'').split('\\n')[1]); } if(out.malos.length>12) break; }
      renderer.render=real; Math.random=R0; return JSON.stringify(out); }"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':402,'height':800},service_workers='block',locale='es-ES')
    errs=[]; red=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text and errs.append(m.text[:200]))
    async def rt(r):
      u=r.request.url
      if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif u.split('?')[0].endswith('/next/'):
        h=open('/home/claude/hero-stick/next/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"; assert h.count(a)==1
        await r.fulfill(body=h.replace(a,"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in u: await r.continue_()
      else: red.append(r.request.method+' '+u); await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script("localStorage.setItem('ensayo:stickhero-azar','12345')"); await pg.goto('http://localhost:8124/next/'); await pg.wait_for_timeout(9000)
    ev0=pg.evaluate
    async def E(c,a=None): return await ev0("([c,a])=>{const f=window.__e('('+c+')'); return typeof f==='function'?f(a):f}",[c,a])

    N=int(sys.argv[1]); await E("()=>{ window.requestAnimationFrame=()=>0; window.M10=null; }")
    await E("""()=>{ const av=(F)=>{ if(F.__w) return; F.__w=1; const a=F.avanza; F.avanza=(b,dt,ev,t)=>{ const Q=window.Q10, v0=Math.hypot(b.vx,b.vy,b.vz), c0=!!S.ctrl; const r=a(b,dt,ev,t); if(Q){ if(ev.palo){ Q.toques++; const quien=mode==='ended'?'fin':'juego'; Q[quien]=(Q[quien]||0)+1; const v=Math.hypot(b.vx,b.vy,b.vz); Q.vmax=Math.max(Q.vmax,v); if(v>v0+7) Q.lanza++; }
        if(!b.inNet&&(b.x<-.1||b.x>W+.1||b.y<-.2||b.z<-.01||b.z>9)) Q.fuera++; } return r; }; };
      window.av10=av; const sy=sync; const U0=update; window.up10=(dt)=>{ if(FIS) av(FIS); const S0=S, c0=S.ctrl, l0=S.loose, x=S.ball&&S.ball.x, y=S.ball&&S.ball.y, z=S.ball&&S.ball.z, v=S.ball?Math.hypot(S.ball.vx,S.ball.vy,S.ball.vz):0; U0(dt); const Q=window.Q10; if(Q&&S===S0&&S.ball&&mode==='play'&&!c0&&S.ctrl&&l0){ Q.cap++; Q.alt+=z>.05?1:0; const d=dt*S.ts, j=Math.hypot(S.ball.x-x,S.ball.y-y,S.ball.z-z); Q.salto.push([j,v*d]); } }; }""")
    R2=ROB.replace("update(1/60*(R()<.02?3:1))","window.up10(1/60*(R()<.02?3:1))"); assert R2!=ROB
    for mot,st in [('original',0),('jolt',0),('jolt',1)]:
      if mot=='jolt':
        await E("()=>LAB.abre()"); await pg.evaluate("p=>{ const q=document.querySelector('#lab [data-motor=\"jolt\"]'); q.click(); }",0); await pg.wait_for_function("()=>window.__e('!!FIS')",timeout=30000,polling=200); await pg.evaluate("p=>document.querySelector(`#lab [data-perfil=\"simulacion\"]`).click()",0); await pg.evaluate("p=>document.querySelector(`#lab [data-st=\"${p}\"]`).click()",'true' if st else 'false'); await pg.evaluate("()=>document.querySelector('#lab [data-fin]').click()")
      else: await E("()=>{ LAB.abre(); document.querySelector('#lab [data-motor=\"original\"]').click(); document.querySelector('#lab [data-fin]').click(); }")
      await E("()=>{ window.Q10={toques:0,vmax:0,lanza:0,fuera:0,cap:0,alt:0,salto:[]}; }")
      r=json.loads(await E(R2,{'sem':77,'n':N})); print(mot,'sticks',st,'partidas',r['part'],'goles',r['gol'],r['fallo'],'MALOS',r['malos'][:3],flush=True)
      print('   ',await E("()=>{ const Q=window.Q10, s=Q.salto; Q.exceso=s.length?+Math.max(...s.map(a=>a[0]-a[1])).toFixed(3):0; Q.media=s.length?+(s.reduce((a,q)=>a+Math.max(0,q[0]-q[1]),0)/s.length).toFixed(3):0; delete Q.salto; return JSON.stringify(Q); }"),await E("()=>FIS?JSON.stringify(FIS.memoria())+' ms '+FIS.m.ms.toFixed(3)+' pico '+FIS.m.msMax.toFixed(2):''"),flush=True)
    print('errores',[e for e in errs if 'flatShading' not in e][:6],'subidas',[x for x in red if 'supabase' in x][:4]); await b.close()
asyncio.run(main())
