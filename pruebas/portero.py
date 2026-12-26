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

    async def motor(mot,per='arcade',hz=120):
      await E("()=>LAB.abre()"); await pg.evaluate("m=>document.querySelector(`#lab [data-motor=\"${m}\"]`).click()",mot)
      if mot=='jolt':
        await pg.wait_for_function("()=>window.__e('!!FIS')",timeout=30000,polling=200); await pg.evaluate("p=>document.querySelector(`#lab [data-perfil=\"${p}\"]`).click()",per); await pg.evaluate("p=>document.querySelector(`#lab [data-hz=\"${p}\"]`).click()",hz)
      await pg.evaluate("()=>document.querySelector('#lab [data-fin]').click()")


    await E("()=>{ window.requestAnimationFrame=()=>0; }"); 
    P8=r"""()=>{ const out=[]; const nom=['guardaI','guardaD','musloI','musloD','patinI','patinD','petoI','petoD','brazoL','brazoS','casco','guanteLibre','guanteStick','stickMango','stickPala'];
      const dist=(b,q)=>{ const [A,B,r]=q,ex=B[0]-A[0],ey=B[1]-A[1],ez=B[2]-A[2],l=ex*ex+ey*ey+ez*ez,z=b.z+BR,t=l?clamp(((b.x-A[0])*ex+(b.y-A[1])*ey+(z-A[2])*ez)/l,0,1):0; return Math.hypot(b.x-A[0]-ex*t,b.y-A[1]-ey*t,z-A[2]-ez*t)-r-BR; };
      for(const cat of [0,3,7]){ curCat=cat; intro(7); $('bPlay').click(); for(let k=0;k<40;k++) update(1/60); const base=gkParts();
       const prueba=(j,v,vg,solo)=>{ const mv=(d)=>base.map((q,i)=>{ const lejos=solo&&i!==j?40:0; return [[q[0][0],q[0][1]+d,q[0][2]+lejos],[q[1][0],q[1][1]+d,q[1][2]+lejos],q[2],q[3]]; }); const q=base[j], m=[(q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2,(q[0][2]+q[1][2])/2], D=.9;
          FIS.portero(null); const z0=Math.max(0,m[2]-BR), tt=D/(v+vg), a0=-vg*tt, b={x:m[0],y:m[1]+D,z:z0,vx:0,vy:-v,vz:z0>.01?4.9*tt:0,inNet:false}; FIS.golpe(b,0); let P=mv(a0), pen=0, hit=null, sal=0; FIS.portero(P,1/60);
          for(let k=1;k<26;k++){ const e={}; P=mv(a0+vg*k/60); FIS.portero(P,1/60); FIS.avanza(b,1/60,e,null); for(const p of (solo?[P[j]]:P)) pen=Math.min(pen,dist(b,p)); if(e.save&&!hit){ hit=e.save; sal=b.vy; } } return {pen,hit:!!hit,mat:hit===q[3],sal,vy:b.vy,y:b.y-(m[1]+a0+vg*25/60)}; };
       const r={cat,n:0,sinTocar:[],penMax:0,mal:[]}; for(let j=0;j<base.length;j++) for(const v of [6,15,25,35,50]) for(const s of [1,0]){ const a=prueba(j,v,0,s); r.n++; const nm=nom[j]+'@'+v+(s?'':'*'); if(!a.hit) r.sinTocar.push(nm); r.penMax=Math.min(r.penMax,a.pen); if(a.vy<-2&&a.y<-.1) r.mal.push(nm+' '+a.vy.toFixed(1)); if(s&&a.hit&&!a.mat) r.mal.push('material '+nm); }
       r.mueve={}; for(const j of [1,6,10,11,12]) r.mueve[nom[j]]=[-2,0,2,4].map(vg=>+prueba(j,18,vg,1).sal.toFixed(2)); out.push(r); }
      FIS.portero(null); return out.map(o=>JSON.stringify(o)).join('\\n'); }"""
    for p in ('arcade','simulacion'): await motor('jolt',p); print(p); print(await E(P8))
    print('errores',[e for e in errs if 'flatShading' not in e][:4]); await b.close()
asyncio.run(main())
