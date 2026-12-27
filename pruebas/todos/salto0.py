# portero: lámina y juego en los cuatro ángulos, y además giros intermedios y gestos
import asyncio,base64,sys; from PIL import Image
sys.path.insert(0,'/home/claude/t/todos'); import portero as PO, cv2
s=open('/home/claude/t/fiel/fiesta_.py').read().replace('localhost:8124','localhost:8125').replace('/home/claude/hero-stick/next/index.html','/tmp/viejo118/next/index.html'); i=s.index("    import base64")
s=s[:i]+'''    import base64; filas=[]
    await E("window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.style.visibility='hidden')")
    for e,c in (('a',7),):
      f=[]; d=PO.medk('1'+e); im=cv2.imread(PO.U+PO.KF[e]+'-image.png')[...,::-1]
      for v in 'FQSB':
        k=d['k'][v]; co=PO.K[e][v]['co'] if v!='B' else PO.K[e]['B']; x={'F':co[0],'S':PO.K[e]['S']['co'][0]+8/k,'B':co[0]}.get(v,co[0]+15/k); r=175/k; y=co[1]+140/k; z=cv2.copyMakeBorder(im,300,300,300,300,cv2.BORDER_REPLICATE)[int(y-r)+300:int(y+r)+300,int(x-r)+300:int(x+r)+300]; f.append(Image.fromarray(z).resize((260,260),Image.LANCZOS))
      await E("(()=>{ curCat=%d; intro(2); $('bPlay').click(); if(TUT) saltaTut(); for(let i=0;i<20;i++){ update(1/60); sync(1/60);} })()"%c)
      for an,ge in [(-a*3.14159/180,'n') for a in range(0,90)]:
        await E("""(()=>{ const f=figs.gk,an=%f; f.fiel.material=fielMat(f.fid,'%s'); for(const o of [...figs.team,...figs.riv]) o.root.visible=false; const q=f.head.getWorldQuaternion(new THREE.Quaternion()), K=f.head.getWorldScale(V3()).x, w=f.head.getWorldPosition(V3()).add(V3(0,.018*K,0)), dir=V3(Math.sin(an),0,Math.cos(an)).applyQuaternion(q); camera.clearViewOffset(); setFov(12); camera.aspect=1; camera.updateProjectionMatrix(); camera.position.copy(w).addScaledVector(dir,1.67*K); camera.up.set(0,1,0).applyQuaternion(q); camera.lookAt(w); camera.updateMatrixWorld(); scene.traverse(o=>{ if(o!==f.root&&o.type==='Group'&&o.userData.porteria) o.visible=false; }); renderer.render(scene,camera); camera.up.set(0,1,0); })()"""%(an,ge)); u=await E("(()=>{ renderer.render(scene,camera); return renderer.domElement.toDataURL('image/png'); })()"); open('/tmp/_k.png','wb').write(base64.b64decode(u.split(',')[1])); f.append(Image.open('/tmp/_k.png').convert('RGB').resize((260,260),Image.LANCZOS))
      import numpy as np; G=[np.asarray(x.convert('L')).astype(float)[60:185,80:235] for x in f[4:]]; D=[np.abs(a-b).mean() for a,b in zip(G,G[1:])]; print('grado: típico %.2f, peor %.2f en %d'%(np.median(D),max(D),int(np.argmax(D))))
    print([e for e in errs if 'flat' not in e][:4]); await b.close()
asyncio.run(main())
'''
exec(compile(s,'kcmp','exec'))
