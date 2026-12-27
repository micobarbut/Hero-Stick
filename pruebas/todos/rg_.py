# caídas físicas: python3 rg.py salida.png cat caso [ang]
import io,base64
from PIL import Image,ImageDraw
s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    cat=int(sys.argv[2]); K=sys.argv[3]; ang=float(sys.argv[4]) if len(sys.argv)>4 else .9
    await E("()=>{ window.requestAnimationFrame=()=>0; window.RR=renderer.render.bind(renderer); renderer.render=()=>{}; SND.play=()=>{}; }"); 
    await pg.wait_for_function("()=>window.__e('!!FIS')",timeout=30000,polling=200); print('CAI',await E("()=>!!CAI"))
    R=await E("""([cat,K,ang])=>{ const o=[]; window.LG=[]; heroId=14; curCat=cat; intro(6); $('bPlay').click(); S.espera=0; mode='run'; for(let i=0;i<20;i++){ update(1/60); sync(1/60); } const r=S.riv[0], f=figs.riv[0]; const [hx,hy]=cuerpoH(); const c0=S.team[0]; 
      let who=f, ob; if(K==='frontal'){ r.x=hx; r.y=hy-.5; S.frontal=r; finish(false,'Choque de frente: los dos al suelo'); ob=()=>S.caida; who=figs.team[0]; } else if(K==='robo'){ r.x=hx+.5; r.y=hy-.3; finish(false,'Te roban la bola'); ob=()=>S.caida; who=figs.team[0]; } else { tumba(r,K,1.9,-.9,1); ob=()=>r.ko; }
      const W=300,H=400, foto=(t)=>{ const p=who.hip.getWorldPosition(V3(0,0,0)), sc=Math.abs(who.root.scale.y), d=3.7*sc, vis=[]; for(const q of [...figs.team,...figs.riv,figs.gk]) if(q!==who&&K!=='frontal'){ vis.push([q,q.root.visible]); q.root.visible=false; } const a=ang; camera.clearViewOffset(); camera.fov=32; camera.aspect=W/H; camera.updateProjectionMatrix(); camera.position.set(p.x+d*Math.sin(a),1.25*sc,p.z+d*Math.cos(a)); camera.lookAt(p.x,.45*sc,p.z); renderer.setSize(W,H,false); renderer.setViewport(0,0,W,H); scene.updateMatrixWorld(true); RR(scene,camera); const u=renderer.domElement.toDataURL('image/jpeg',.92); for(const [q,v] of vis) q.root.visible=v; return u; };
      const T=[.02,.15,.3,.45,.65,.9,1.1,1.25,1.4,1.6,1.9]; let j=0; for(let i=0;i<260&&j<T.length;i++){ sync(1/60); if(mode==='ended') S.fin+=1/60; const q=ob(); if(!q) break; const g=q.rag; if(g) LG.push([+q.t.toFixed(2),...Object.values(CAI.mide(g)).flat().map(v=>+v.toFixed(2)),q.k]); if(q.t>=T[j]){ o.push([K+' '+q.t.toFixed(2)+(g?' F':''),foto()]); j++; } } return {o,L:LG}; }""",[cat,K,ang]); ims=[]
    for t,d in R['o']:
      im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'); ImageDraw.Draw(im).text((5,5),t,fill=(200,0,0)); ims.append(im.resize((210,280)))
    o=Image.new('RGB',(210*len(ims),280)); [o.paste(i,(210*k,0)) for k,i in enumerate(ims)]; o.save(sys.argv[1]); [print(x) for x in R['L'][::6]]; print([e for e in errs if 'flatShading' not in e][:3]); await b.close()
asyncio.run(main())
''')
