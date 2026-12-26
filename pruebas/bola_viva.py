s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    await E("()=>{ window.requestAnimationFrame=()=>0; renderer.render=()=>{}; SND.play=()=>{}; }"); await pg.wait_for_timeout(1500)
    for l in await E("()=>RETOS.map((c,i)=>i+': '+c.map((r,n)=>CAL[i][n]+'['+r.join('+')+']').join('  '))"): print(l)
    J=r"""([cat,lv,caso,N])=>{ const out={}, fin={}; let rec=0, tmax=0, rs=[]; const n0=(k)=>out[k]=(out[k]||0)+1; for(let n=0;n<N;n++){ curCat=cat; intro(lv); $('bPlay').click(); if(mode==='ready') mode='run'; for(let i=0;i<8;i++){ update(1/60); sync(1/60); } const c=S.team[0]; c.x=8+4*Math.random(); c.y=GY+3+3*Math.random(); S.tx=c.x; placeBall(); S.riv.forEach((r,i)=>{ r.gone=false; r.ko=null; r.x=7+6*Math.random(); r.y=GY+2+5*Math.random(); });
       if(mode==='run') enterDuel(null); const a=caso==='ancho'?{vx:(Math.random()<.5?-1:1)*5,vy:-11,vz:0}:caso==='flojo'?{vx:0,vy:-2.2,vz:0}:caso==='alto'?{vx:0,vy:-14,vz:7}:{vx:(GX+(Math.random()-.5)*1.7-S.ball.x)*3,vy:-(S.ball.y-GY)*3,vz:Math.random()*2.5}; S.shot={tx:GX,th:.3,pw:.5}; kick(a); let fr=0, cogio=0, quien=null; for(;fr<900;fr++){ if(mode==='ended') break; update(1/60); if(fr%3===0) sync(1/20); if(S.loose&&S.ctrl&&!cogio){ cogio=1; rec++; tmax=Math.max(tmax,fr/60); if(rs.length<4) rs.push([S.team[0].x.toFixed(1),S.team[0].y.toFixed(1),(fr/60).toFixed(1)].join('/')); break; } } if(mode==='ended') n0(S.result.goal?'gol':S.result.msg); else if(!cogio) n0('SIN COGER '+S.ball.x.toFixed(1)+','+S.ball.y.toFixed(1)+','+S.ball.z.toFixed(1)); }
      return JSON.stringify({caso,cat,cogida:rec+'/'+N,tmax:tmax.toFixed(1),out,rs}); }"""
    for cat,lv in ((0,1),(4,0),(7,1)):
      for k in ('ancho','flojo','alto','normal'): print(await E(J,[cat,lv,k,40]),flush=True)
    print([e for e in errs if 'flatShading' not in e][:4]); await b.close()
asyncio.run(main())
''')
