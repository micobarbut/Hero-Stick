s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    await E("()=>{ window.requestAnimationFrame=()=>0; renderer.render=()=>{}; SND.play=()=>{}; }"); await pg.wait_for_function("()=>window.__e('!!CAI')",timeout=30000,polling=200)
    cl=lambda q: pg.evaluate("q=>document.querySelector('#lab '+q).click()",q)
    M=[]
    for i in range(5):
      await E("()=>LAB.abre()"); await cl('[data-cae="false"]'); a=await E("()=>[!!CAI,FIS.memoria().usada]"); await cl('[data-cae="true"]'); await cl('[data-fin]'); b=await E("()=>[!!CAI,FIS.memoria().usada]"); M.append((a,b))
    print('interruptor',M)
    N=[]
    for i in range(3):
      await E("()=>LAB.abre()"); await cl('[data-motor="original"]'); a=await E("()=>[!!CAI,!!FIS]"); await cl('[data-motor="jolt"]'); await pg.wait_for_function("()=>window.__e('!!FIS&&!!CAI')",timeout=30000,polling=200); N.append((a,await E("()=>FIS.memoria().usada")))
    await cl('[data-fin]'); print('motor',N)
    print('contra la valla',await E("""()=>{ curCat=5; intro(3); $('bPlay').click(); mode='run'; for(let i=0;i<10;i++){ update(1/60); sync(1/60); } S.ball.x=GX; S.ball.y=GY-.2; S.goalX=GX; S.kicks.push({x:9,y:7,sp:15}); const c=S.team[0]; c.x=1; finish(true); S.redT=0; TG=9; endT=30; const f=figs.team[0]; for(let i=0;i<20;i++){ update(1/60); sync(1/60); } contraValla(f,1,0,2); let n=0; const o=f.tb.o, q=[]; for(let i=0;i<160;i++){ update(1/60); sync(1/60); if(o.rag) n++; if(i%25===0) q.push([o.t.toFixed(2),o.k,f.hip.getWorldPosition(V3(0,0,0)).toArray().map(v=>v.toFixed(2)).join()].join(' ')); } return n+' fotogramas con física · '+q.join(' | ')+' CAI '+!!CAI; }"""))
    print('dos cayendo, ms',await E("""()=>{ curCat=7; intro(6); $('bPlay').click(); mode='run'; for(let i=0;i<10;i++){ update(1/60); sync(1/60); } S.riv.slice(0,2).forEach((r,j)=>tumba(r,'culo',1,-1,1)); const a=[]; let c=0; for(let i=0;i<60;i++){ const t=performance.now(); sync(1/60); a.push(performance.now()-t); c+=CAI.m.ms; } a.sort((x,y)=>x-y); return 'sync mediana '+a[30].toFixed(2)+' p95 '+a[57].toFixed(2)+' · Jolt '+(c/60).toFixed(2); }"""))
    print(await E("""()=>{ CAI.avanza=()=>{ throw new Error('prueba'); }; curCat=7; intro(6); $('bPlay').click(); mode='run'; for(let i=0;i<10;i++){ update(1/60); sync(1/60); } tumba(S.riv[0],'culo',1,-1,1); for(let i=0;i<150;i++) sync(1/60); return 'si falla: CAI '+!!CAI+', altura de la cadera '+figs.riv[0].hip.getWorldPosition(V3(0,0,0)).y.toFixed(2); }"""))
    print([e for e in errs if 'flatShading' not in e][:5]); await b.close()
asyncio.run(main())
''')
