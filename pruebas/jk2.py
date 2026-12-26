s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    r=await E("""()=>{ window.requestAnimationFrame=()=>0; renderer.render=()=>{}; SND.play=()=>{}; const out={}; const mide=(f,n)=>{ f.legs.forEach((l,i)=>{ const a=l.th.position, k=l.sh.position, e=l.ft.position.clone(); e.y+=.17; const d=e.clone().sub(a), L=d.length(); d.normalize(); const yaw=f.p.F[i][3], fr=V3(Math.sin(yaw),0,Math.cos(yaw)), ant=fr.clone().multiplyScalar(-d.y).add(V3(0,d.dot(fr),0)); if(ant.length()<.25) return; ant.normalize(); const m=k.clone().sub(a), q=m.addScaledVector(d,-m.dot(d)).dot(ant); const o=out[n]||(out[n]={min:9,mal:0,n:0,dF:0}); o.n++; if(q<-.012){ o.mal++; } if(q<o.min){ o.min=q; o.dF=d.dot(fr); } }); };
      const cap=(n,g)=>{ curCat=7; intro(1); $('bPlay').click(); mode='run'; for(let i=0;i<20;i++){ update(1/60); sync(1/60); } g(); for(let k=0;k<420;k++){ update(1/60); sync(1/60); const t=S.result.goal?finS():tH(); if(t>.3||S.caida) mide(figs.team[0],n+(S.caida&&finS()<S.caida.T?' (caída)':'')); figs.riv.forEach((f,i)=>mide(f,'rivales con '+n)); } };
      PENA.forEach((p,i)=>cap('pena '+p[0],()=>{ finish(false,'Te roban la bola'); S.anim.p=i; S.caida=null; S.anim.r=i; }));
      cap('caída',()=>{ finish(false,'Choque de frente: los dos al suelo'); });
      FEST.forEach((p,i)=>cap('gol '+p[0],()=>{ S.ball.x=GX; S.ball.y=GY-.2; S.goalX=GX; S.kicks.push({x:9,y:7,sp:15}); finish(true); S.redT=0; S.anim.h=i; TG=9; endT=12; }));
      // jugando
      curCat=7; for(const l of [0,1,4,9]){ intro(l); $('bPlay').click(); mode='run'; for(let i=0;i<240&&mode!=='ended';i++){ S.tx=10+3*Math.sin(i/14); if(i===60&&S.team.length>1) pasa(1,false); update(1/60); sync(1/60); figs.team.forEach(f=>mide(f,'jugando')); figs.riv.forEach(f=>mide(f,'jugando rivales')); } }
      return Object.entries(out).map(([k,o])=>k+': mal '+o.mal+'/'+o.n+' min '+(o.min*100).toFixed(1)+' cm, dF '+o.dF.toFixed(2)).join('##'); }""")
    for x in r.split('##'):
      if 'mal 0/' not in x: print(x)
    print(len(r.split('##')),[e for e in errs if 'flatShading' not in e][:3]); await b.close()
asyncio.run(main())
''')
