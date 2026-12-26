s=open('/home/claude/t/jt_base.py').read()
BOT=r"""(CFG)=>{ let sm=CFG.sem; const R0=Math.random; Math.random=()=>{ sm=(sm+0x6D2B79F5)|0; let t=Math.imul(sm^sm>>>15,1|sm); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; }; const real=renderer.render; renderer.render=()=>{}; SND.play=()=>{};
 const out=[]; for(const c of CFG.cats) for(const l of CFG.lv){ const o={c,l:l+1,n:lvInfo(c,l).name,g:0,e2:0,e3:0,f:{},malos:[],pases:0,seg:0}; for(let n=0;n<CFG.n;n++){ curCat=c; intro(l); if(CAL[c][l]==='F'&&n%2) $('bJugada').click(); else $('bPlay').click(); if(mode==='ready') mode='run';
   let fr=0, lado=Math.random()<.5?-1:1, tz=0, esp=0; const skill=CFG.skill, reac=.10+.15*Math.random(); let ta=0, obj=S.tx, quiso=0;
   for(;fr<2400;fr++){ if(mode==='ended') break; const c0=S.team[0]; ta-=1/60;
     if(mode==='run'&&!S.pase){ if(ta<=0){ ta=reac; const ob=S.lv.ob, need=S.lv.mates.length&&(ob==='pared'?S.np<2:ob==='tri'?S.toca.size<3:ob==='primera'||ob==='aire'?false:ob==='alto'?S.nalto<1:ob==='pic'?S.npic<1:ob?S.np<1:false);
          const A=S.riv.filter(r=>!r.gone&&!r.ko&&r.y<c0.y+.3).sort((a,b)=>b.y-a.y), r=A[0], g=r?c0.y-r.y:99; let ps=0; if(S.team.length>1&&(need||g<3.2)&&(g<4.6||c0.y<11)){ for(let j=1;j<S.team.length;j++){ const m=S.team[j]; if(ob==='tri'&&S.toca.has(m.id)&&S.toca.size<3) continue; if(ob==='pic'&&S.npic<1&&!tapadoPic(j)){ pasa(j,'pic'); ps=1; break; } if(!tapado(j)&&m.y<c0.y+1.4&&ob!=='pic'){ pasa(j,false); ps=1; quiso=0; break; } if(ob!=='pic'&&picas()&&!tapadoPic(j)&&g<3.5){ pasa(j,'pic'); ps=1; break; } if(altos()&&(ob==='alto'||g<3)){ pasa(j,true); ps=1; break; } } }
          if(!ps){ if(!r) obj=clamp(c0.x,8,12); else { let M=-1; for(let x=6.4;x<=13.6;x+=.4){ let q=9; for(const k of A.slice(0,3)){ const t=clamp((c0.y-k.y)/6,0,1.2), w=1/(1+Math.max(0,c0.y-k.y-1)*.35); let kx=k.x; if(k.k==='barre'){ const vv=(3.4+1.8*S.lv.diff)*S.lv.dk, tt=Math.max(0,(c0.y-k.y)/(6.4*S.lv.pk*(1-S.lv.rec*.4)+.7)); kx=k.x+k.v*vv*tt; for(let z=0;z<3;z++){ if(kx>13.4) kx=26.8-kx; if(kx<6.6) kx=13.2-kx; } } q=Math.min(q,Math.abs(kx-x)/w+ (1-w)*1.2); } q-=Math.abs(x-c0.x)*.10; { const k=A[0], gp=c0.y-k.y; if(gp<3.4&&(x-k.x)*(c0.x-k.x)<0) q-=(3.4-gp)*2.2; } q+=(Math.random()-.5)*1.1; if(q>M){ M=q; obj=x; } } } } }
        S.tx+=clamp(obj-S.tx,-9/60*skill,9/60*skill); }
     else if(S.pase){ if(!S.buf&&S.pase.t>S.pase.T*.45&&(S.lv.ob==='primera'||(S.lv.ob==='aire'&&S.pase.alto)||(S.team[0].y<GY+5&&Math.random()<.1))){ S.buf={tx:hueco2(),th:.6+.3*Math.random(),pw:.7}; } }
     else if(mode==='duel'){ tz+=1/60; const ob=S.lv.ob; if(S.tiro){ if(tz>.4){ S.shot={tx:GX+(Math.random()<.5?-1:1)*(.45+.35*Math.random()),th:.2+.75*Math.random(),pw:.4+.5*Math.random()}; kick(shotFrom(S.shot)); } }
        else { const need=S.lv.mates.length&&(ob==='pase'?S.np<1:ob==='pared'?S.np<2:ob==='tri'?S.toca.size<3:ob==='primera'?!S.prim:ob==='alto'?S.nalto<1:ob==='aire'?!S.vol:false); let ps=0; if(need&&tz>.25) for(let j=1;j<S.team.length;j++){ const m=S.team[j]; if(ob==='tri'&&S.toca.has(m.id)) continue; const al=altos()&&(ob==='alto'||ob==='aire'); if(al||!tapado(j)){ pasa(j,al); ps=1; tz=0; break; } }
          if(!ps){ if(tz>.3&&!S.feints) feint(Math.random()<.5?1:-1,1); if(tz>(need?1.3:.7)){ S.shot={tx:hueco2(),th:.5+.5*Math.random(),pw:.5+.4*Math.random()}; kick(shotFrom(S.shot)); } } } }
     else if(mode==='play'&&S.loose&&S.ctrl&&!S.buf&&S.team[0].y<GY+.6&&equipo()&&S.gan<4){ S.espera=0; esp+=1/60; let ps=0; if(esp>.3) for(let j=1;j<S.team.length;j++) if(!tapado(j)){ pasa(j,false); if(Math.random()<.7) S.buf={tx:hueco2(),th:.3+.5*Math.random(),pw:.7}; ps=1; esp=0; break; } if(!ps&&!S.tr){ const c=S.team[0], s=c.x>GX?1:-1; S.tr={p:[[0,0],[GX+s*2-c.x,GY-.5-c.y]],base:[c.x,c.y],i:0}; } }
     else if(mode==='play'&&S.loose&&S.ctrl&&!S.buf){ esp+=1/60; if(esp>.25){ S.buf={tx:hueco2(),th:.55+.3*Math.random(),pw:.7}; esp=0; } }
     update(1/60); if(fr%CFG.sync===0) sync(CFG.sync/60);
     const q=[S.ball.x,S.ball.y,S.ball.z,...S.team.flatMap(m=>[m.x,m.y]),...S.riv.flatMap(r=>[r.x,r.y]),S.gk.x]; if(q.some(v=>!isFinite(v))){ o.malos.push('NaN '+mode); break; } if(S.team.some(m=>m.x<0||m.x>W||m.y<0||m.y>L+1)){ o.malos.push('fuera'); break; } }
   if(fr>=2400) o.malos.push(JSON.stringify({b:S.ball,lt:S.looseT,gan:S.gan,pase:S.pase,desp:S.desp,crono:S.crono,buf:S.buf,sale:S.sale,ts:S.ts})+'atascado '+mode+' loose '+S.loose+' ctrl '+S.ctrl+' y '+S.team[0].y.toFixed(1)); o.seg+=fr/60/CFG.n; o.pases+=S.np/CFG.n; if(S.result&&S.result.goal){ const st=stars(true); o.g++; o.e2+=st[1]?1:0; o.e3+=st[2]?1:0; } else if(S.result) o.f[S.result.msg]=(o.f[S.result.msg]||0)+1; }
  out.push(o); } renderer.render=real; Math.random=R0; return JSON.stringify(out); }"""
exec(s+'''
    await E("()=>{ window.requestAnimationFrame=()=>0; }"); N=int(sys.argv[1]); cats=json.loads(sys.argv[2]); LVS=json.loads(sys.argv[4]); mot=sys.argv[3] if len(sys.argv)>3 else 'jolt'
    if mot!='jolt': await E("()=>{ LAB.abre(); document.querySelector('#lab [data-motor=original]').click(); document.querySelector('#lab [data-fin]').click(); }")
    for c in cats:
      r=json.loads(await E(BOT,{'sem':5,'n':N,'cats':[c],'lv':LVS,'skill':1,'sync':2}))
      for o in r: print(o['c'],o['l'],o['n'].ljust(25),'gol %3d%%  2ª %3d%%  3ª %3d%%'%(100*o['g']/N,100*o['e2']/N,100*o['e3']/N),'pases %.1f s %.1f'%(o['pases'],o['seg']),o['f'],o['malos'][:2],flush=True)
    print([e for e in errs if 'flatShading' not in e][:5]); await b.close()
asyncio.run(main())
''')
