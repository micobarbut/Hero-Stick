# ninguna arista de la piel se estira de más, en todos los jugadores, categorías y manos
s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    r=await E("""()=>{ window.requestAnimationFrame=()=>0; const out=[], v=V3(0,0,0), w=V3(0,0,0); let n=0; for(const on of [true,false]){ BIO.on=on; for(const id of Object.keys(LOOKS).map(Number).filter(i=>i!==1)) for(const c of [0,3,5,7]) for(const mz of [1,-1]){ const f=makeHero(id,c,0,mz); let peor=0; for(const P of [HP.stand(),HP.crouch(),HP.guardia()]){ f.p=P; f.t=(f.t||0)+1; applyHero(f); f.root.updateMatrixWorld(true); f.rig.traverse(o=>{ if(!o.isSkinnedMesh) return; o.skeleton.update(); const I=o.geometry.index, A=o.geometry.attributes.position; const g=(i,t)=>{ t.fromBufferAttribute(A,i); o.boneTransform(i,t); return t; }; const m=I?I.count:A.count; for(let i=0;i<m;i+=9){ const a=I?I.getX(i):i, b=I?I.getX(i+1):i+1; const l0=v.fromBufferAttribute(A,a).distanceTo(w.fromBufferAttribute(A,b)); const l=g(a,v).distanceTo(g(b,w)); peor=Math.max(peor,l-l0*1.0); } }); } n++; if(peor>.06) out.push([on?'nuevo':'anterior',id,c,mz,+peor.toFixed(3)].join(' ')); scene.remove(f.root); } } return JSON.stringify({n,mal:out.length,out:out.slice(0,20)}); }""")
    print(r,[e for e in errs if 'flatShading' not in e][:3]); await b.close()
asyncio.run(main())
''')
