# compara Actual (arriba) y Nuevo (abajo): python3 f7.py salida.png cat juego|fiesta [lista]
import io,base64
from PIL import Image,ImageDraw
s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    cat=int(sys.argv[2]); tipo=sys.argv[3]; LI=json.loads(sys.argv[4]); ang=float(sys.argv[5]) if len(sys.argv)>5 else .5; ims=[]
    await E("()=>{ window.requestAnimationFrame=()=>0; window.RR=renderer.render.bind(renderer); renderer.render=()=>{}; SND.play=()=>{}; heroId=7; window.CLIC=(ang,W,H)=>{ const f=figs.team.find(f=>f.id===7), o=[]; for(const r of [...figs.team,...figs.riv]) if(r!==f){ o.push([r,r.root.visible]); r.root.visible=false; } const p=f.root.position, a=f.root.rotation.y+ang, d=3.6*f.root.scale.y; camera.clearViewOffset(); camera.fov=32; camera.aspect=W/H; camera.updateProjectionMatrix(); camera.position.set(p.x+d*Math.sin(a),p.y+.9*f.root.scale.y,p.z+d*Math.cos(a)); camera.lookAt(p.x,p.y+.72*f.root.scale.y,p.z); renderer.setSize(W,H,false); renderer.setViewport(0,0,W,H); f.root.updateMatrixWorld(true); RR(scene,camera); const u=renderer.domElement.toDataURL('image/jpeg',.93); for(const [r,v] of o) r.root.visible=v; return u; }; }"); await pg.wait_for_timeout(2500)
    for m in (False,True):
      await E("m=>{ BIO.on=m; }",m)
      if tipo=='juego': R=await E("""([cat,LI,ang])=>{ curCat=cat; intro(4); $('bPlay').click(); S.espera=0; if(mode==='ready') mode='run'; const o=[]; for(let i=0;i<=Math.max(...LI)&&mode!=='ended';i++){ S.tx=10+1.7*Math.sin(i/26); update(1/60); sync(1/60); if(LI.includes(i)) o.push([i+' '+mode,CLIC(ang,360,480)]); } return o; }""",[cat,LI,ang])
      else: R=await E("""([cat,LI,ang])=>{ const o=[]; for(const [g,n,t] of LI){ const A=g?FEST:PENA, ix=A.findIndex(a=>a[0]===n); curCat=cat; intro(1); $('bPlay').click(); mode='run'; for(let k=0;k<8;k++){ update(1/60); sync(1/60); } S.ball.x=g?GX:9; S.ball.y=g?GY-.2:7; S.goalX=GX; S.kicks.push({x:9,y:7,sp:15}); finish(!!g,g?'':'El portero despeja el rechace'); S.redT=0; S.anim.h=g?ix:0; S.anim.p=g?0:ix; TG=g?9:0; TF=g?0:.01; endT=30; for(let k=0;k<t*60;k++){ update(1/60); sync(1/60); } o.push([n+' '+t,CLIC(ang,360,480)]); } return o; }""",[cat,LI,ang])
      for t,d in R:
        im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'); ImageDraw.Draw(im).text((5,5),('NUEVO ' if m else 'ACTUAL ')+t,fill=(200,0,0)); ims.append(im)
    n=len(ims)//2; o=Image.new('RGB',(300*n,800)); [o.paste(i.resize((300,400)),(300*(k%n),400*(k//n))) for k,i in enumerate(ims)]; o.save(sys.argv[1]); print(n,[e for e in errs if 'flatShading' not in e][:3]); await b.close()
asyncio.run(main())
''')
