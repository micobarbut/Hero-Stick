# ¿algo de atrezo se mete dentro de un jugador o de la portería? muchas posiciones, todas las animaciones con objetos
s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    await E("()=>{ window.requestAnimationFrame=()=>0; renderer.render=()=>{}; SND.play=()=>{}; }"); await pg.wait_for_timeout(2000)
    J=r"""([cat,tipo,an,N,sem])=>{ let sm=sem; const R=()=>{ sm=(sm*16807)%2147483647; return sm/2147483647; }; const OB=['podio','copa','osos','platillo','matojo','muro','corona','nube','capa'], out={}, M=new THREE.Matrix4(), v=V3(), w=V3(); let casos=0;
      const ix=(A,n)=>A.findIndex(a=>a[0]===n);
      for(let n=0;n<N;n++){ curCat=cat; intro(cat>2?(cat===4?1:4):0); $('bPlay').click(); mode='run'; for(let i=0;i<6;i++){ update(1/60); sync(1/60); } const gol=tipo==='gol', c=S.team[0]; c.x=2+16*R(); c.y=GY+1.2+6*R(); if(n%4===0){ c.x=GX+(R()-.5)*3; c.y=GY+1.4; } S.tx=c.x; const all=[...S.riv,...S.team.slice(1)]; all.forEach(r=>{ const a=R()*6.3, d=.8+1.6*R(); r.x=clamp(c.x+Math.cos(a)*d,.7,W-.7); r.y=Math.max(GY+1.2,c.y+Math.sin(a)*d); });
        S.ball.x=gol?GX+.3:c.x; S.ball.y=gol?GY-.2:c.y; S.goalX=GX; S.kicks.push({x:9,y:7,sp:15}); finish(gol,gol?'':'El portero despeja el rechace'); S.anim.h=0; S.anim.p=0; S.anim.g=0; S.anim.d=0; if(gol) S.anim.h=ix(FEST,an); else if(tipo==='pena') S.anim.p=ix(PENA,an); else S.anim.g=ix(GANA,an);
        TG=gol?(DURA[an]||3):9; TF=gol?0:tipo==='pena'?2.1:(DURA[an]||3); endT=30; const T=gol?TG:tipo==='pena'?TF+(DURA[an]||3):TF+2; casos++;
        for(let i=0;i<900&&finS()<T;i++){ update(1/60); sync(1/60); if(i%4) continue; scene.updateMatrixWorld(true); const F=[['héroe',figs.team[0]],['portero',figs.gk],...OTROS().map(f=>['otro',f])].filter(x=>x[1].root.visible); F.forEach(x=>capsulas(x[1],x[1]===figs.gk));
          for(const o of OB){ const g=atrezo&&atrezo[o]; if(!g||!g.visible) continue; g.traverse(m=>{ if(!m.isMesh||m.material.side===THREE.BackSide) return; for(let p=m;p&&p!==scene;p=p.parent) if(!p.visible) return; if(!m.geometry.boundingBox) m.geometry.computeBoundingBox(); let bb=m.geometry.boundingBox; if(o==='capa'){ m.geometry.computeBoundingSphere(); }
              M.copy(m.matrixWorld).invert(); const e=m.matrixWorld.elements, k=Math.hypot(e[0],e[1],e[2]);
              const mira=(x,y,z,r,q)=>{ v.set(x,y,z).applyMatrix4(M); let d; if(o==='capa'){ const P=m.geometry.attributes.position; d=9; for(let j=0;j<P.count;j+=2) d=Math.min(d,Math.hypot(P.getX(j)-v.x,P.getY(j)-v.y,P.getZ(j)-v.z)); } else { const esf=/Sphere|Icosa/.test(m.geometry.type)||o==='osos'; bb.clampPoint(v,w); d=v.distanceTo(w); if(d===0) d=-Math.min(v.x-bb.min.x,bb.max.x-v.x,v.y-bb.min.y,bb.max.y-v.y,v.z-bb.min.z,bb.max.z-v.z); if(esf||o==='matojo'){ const C=bb.getCenter(new THREE.Vector3()), S2=(bb.max.x-bb.min.x)/2; d=v.distanceTo(C)-S2; } } const pr=r-d*k; if(pr>.035){ const id=o+' / '+q; const s=out[id]||(out[id]={n:new Set(),max:0,t:finS().toFixed(1)}); if(!s.n.has(n)) s.q=(s.q||'')+' ['+c.x.toFixed(1)+','+c.y.toFixed(1)+' '+finS().toFixed(1)+']'; s.n.add(n); if(pr>s.max){ s.max=pr; s.t=finS().toFixed(2); } } };
              for(const [q,f] of F){ if(q==='héroe'&&(o==='capa'||o==='copa'||o==='corona')) continue; if(q==='portero'&&o==='corona') continue; for(let j=0;j<f.cn;j++){ const C=f.cp[j]; for(let u=0;u<=2;u++) mira(C[0]+(C[3]-C[0])*u/2,C[1]+(C[4]-C[1])*u/2,C[2]+(C[5]-C[2])*u/2,C[6]-.014,q); }
                if(f.stick&&o!=='copa'){ for(let u=0;u<=6;u++){ const p=f.stick.localToWorld(V3(0,-u/6,u===6?.12:0)); mira(p.x,p.y,p.z,.012,q+' stick'); } } }
              if(o!=='corona') for(const [px,py,pz] of [[P1,.5,GY],[P2,.5,GY],[P1,1.05,GY],[P2,1.05,GY],[GX,1.05,GY],[P1,.05,GY-.5],[P2,.05,GY-.5]]) mira(px,py,pz,.04,'portería'); }); } } limpia(); }
      return JSON.stringify(Object.entries(out).map(([k,o])=>k+' '+o.n.size+'/'+casos+' '+(o.max*100).toFixed(0)+'cm t'+o.t+o.q)); }"""
    P=json.loads(sys.argv[1]) if len(sys.argv)>1 else [["gol","podio"],["gol","peluches"],["gol","capa"],["pena","ovni"],["pena","oeste"],["pena","nube"],["pena","capafalla"],["gana","muro"],["gana","corona"]]
    for cat in json.loads(sys.argv[3] if len(sys.argv)>3 else "[1,4,7]"):
      for t,a in P: print(cat,t,a,await E(J,[cat,t,a,int(sys.argv[2]) if len(sys.argv)>2 else 10,77+cat]),flush=True)
    print([e for e in errs if 'flatShading' not in e][:4]); await b.close()
asyncio.run(main())
''')
