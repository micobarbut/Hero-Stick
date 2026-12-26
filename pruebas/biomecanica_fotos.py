import io,base64
from PIL import Image,ImageDraw
s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    A=json.load(open('/tmp/aud.json'))['O']; L=[]
    for k,q,t in (('tobillo: bota respecto a la espinilla','héroe','tobillo'),('codo: apunta hacia dentro del cuerpo','héroe','codo adentro'),('patín: ruedas bajo la pista (cm)','héroe','rueda bajo pista'),('codo: flexión máxima','héroe','codo flexión'),('hombro: brazo cruzado sobre el pecho','héroe','brazo cruzado'),('antebrazo: metido en el tronco (cm)','héroe','antebrazo en tronco'),('cuello: giro respecto a los hombros','compañero','cuello'),('codo: apunta hacia dentro del cuerpo','defensa','codo adentro def'),('columna: hombros respecto a la pelvis','celebración','columna')):
      o=A[k][q]
      if o.get('p'): L.append((t+' %.0f'%o['max']+' '+o['id'],o['p']))
    await E("()=>{ window.requestAnimationFrame=()=>0; }"); await pg.wait_for_timeout(3000); ims=[]
    for t,p in L+[('reposo de carrera',None)]:
      for a in (0.0,1.57):
        d=await E("""([p,a])=>{ leave(); if(demo) demo.root.visible=false; const f=makeHero(7,7,0,1); f.p=p||HP.crouch(); f.off=0; f.t=1; applyHero(f); applyHero(f); f.root.position.set(10,0,9); f.root.updateMatrixWorld(true); demo&&(demo.root.visible=false); camera.clearViewOffset(); camera.fov=30; camera.aspect=.75; camera.updateProjectionMatrix(); camera.position.set(10+4*Math.sin(a+.25),1.1,9+4*Math.cos(a+.25)); camera.lookAt(10,.85,9.1); renderer.setSize(360,480,false); renderer.setViewport(0,0,360,480); renderer.render(scene,camera); const u=renderer.domElement.toDataURL('image/jpeg',.92); scene.remove(f.root); return u; }""",[p,a])
        im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((360,480)); ImageDraw.Draw(im).text((5,5),t+(' lado' if a else ' frente'),fill=(200,0,0)); ims.append(im)
    n=8; R=-(-len(ims)//n); o=Image.new('RGB',(240*n,320*R)); [o.paste(i.resize((240,320)),(240*(k%n),320*(k//n))) for k,i in enumerate(ims)]; o.save('/tmp/af.png'); await b.close()
asyncio.run(main())
''')
