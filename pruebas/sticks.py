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


    await E("()=>{ window.requestAnimationFrame=()=>0; }"); await motor('jolt','simulacion')
    print(await E(r"""()=>{ const out=[]; curCat=7; intro(9); $('bPlay').click(); for(let k=0;k<30;k++){ update(1/60); sync(1/60); } const lejos=[[0,0,-20],[0,0,-20],.03,MATJ];
      // la bola contra la pala de un rival, quieta o en movimiento, a varias velocidades y alturas
      const f=figs.riv[0], st=f.stick; f.root.updateMatrixWorld(true); st.updateWorldMatrix(true,false); const Q=_pj.map(p=>V3(...p).applyMatrix4(st.matrixWorld)).map(v=>[v.x,v.z,Math.max(.02,v.y)]), base=[[Q[0],Q[1],.022,MATJ],[Q[2],Q[3],.034,MATJ]]; out.push('pala '+JSON.stringify(Q[3].map(v=>+v.toFixed(2))));
      const d1=(b,q)=>{ const [A,B,r]=q,ex=B[0]-A[0],ey=B[1]-A[1],ez=B[2]-A[2],l=ex*ex+ey*ey+ez*ez,t=l?clamp(((b.x-A[0])*ex+(b.y-A[1])*ey+(b.z+BR-A[2])*ez)/l,0,1):0; return Math.hypot(b.x-A[0]-ex*t,b.y-A[1]-ey*t,b.z+BR-A[2]-ez*t)-r-BR; };
      let n=0,toca=0,pen=0,nan=0,bajo=0; const V={}; for(const v of [2,6,12,20,35,50]) for(const vg of [0,3,12]) for(let a=0;a<12;a++) for(const j of [0,1]){ const q=base[j], m=[0,1,2].map(e=>(q[0][e]+q[1][e])/2), an=a/12*6.283, dx=Math.cos(an), dy=Math.sin(an), D=Math.min(.8,v*.2); const mv=s=>base.map(p=>[[p[0][0]+dx*s,p[0][1]+dy*s,p[0][2]],[p[1][0]+dx*s,p[1][1]+dy*s,p[1][2]],p[2],p[3]]);
        const tt=D/(v+vg), a0=-vg*tt; FIS.portero(null); const z0=Math.max(0,m[2]-BR), b={x:m[0]+dx*D,y:m[1]+dy*D,z:z0,vx:-dx*v,vy:-dy*v,vz:z0>.01?4.9*tt:0,inNet:false}; FIS.golpe(b,0); FIS.portero(mv(a0),1/60); let t=0, sal=0; for(let k=1;k<=24;k++){ const e={}, P=mv(a0+vg*k/60); FIS.portero(P,1/60); FIS.avanza(b,1/60,e,null); if(e.palo&&!t){ t=1; sal=b.vx*dx+b.vy*dy; } if(e.save) out.push('cuenta como parada!'); for(const p of P){ const q=d1(b,p); pen=Math.min(pen,q); const kk='hund'+vg; window[kk]=Math.min(window[kk]||0,q); } if(!isFinite(b.x)) nan++; if(b.z<-.005) bajo++; } n++; toca+=t; if(t&&j===1){ const k=v+'/'+vg; (V[k]=V[k]||[]).push(sal); } }
      out.push('tiros '+n+' tocan '+toca+' hundimiento máx '+(pen*1000).toFixed(1)+' mm · NaN '+nan+' · bajo la pista '+bajo); for(const k in V) out.push('  llega/pala '+k+' m/s → sale '+(V[k].reduce((a,b)=>a+b)/V[k].length).toFixed(1)+' (máx '+Math.max(...V[k]).toFixed(1)+')'); out.push('por velocidad de la pala (mm) 0: '+(hund0*1000).toFixed(1)+' · 3: '+(hund3*1000).toFixed(1)+' · 12: '+(hund12*1000).toFixed(1)); FIS.portero(null); return out.join('\n'); }""")); print([e for e in errs if 'flatShading' not in e][:4]); await b.close()
asyncio.run(main())
