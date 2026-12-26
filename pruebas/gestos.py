s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    A="(n)=>{ for(let i=0;i<n;i++){ window.TT+=16.7; update(1/60); sync(1/60); emoTick(1/60); updCam(1/60);} renderer.render(scene,camera); draw2d(); }"
    await E("()=>{ window.requestAnimationFrame=()=>0; window.TT=performance.now()+5000; c2d.setPointerCapture=()=>{}; window.PE=(k,x,y,id=1)=>{ const r=c2d.getBoundingClientRect(), e=new PointerEvent(k,{clientX:x+r.left,clientY:y+r.top,pointerId:id,bubbles:true}); Object.defineProperty(e,'timeStamp',{value:TT}); c2d.dispatchEvent(e); }; }")
    IN="""([c,l,n])=>{ curCat=c; intro(l); $('bPlay').click(); mode='run'; $('hint').style.display='none'; for(let i=0;i<n;i++){ update(1/60); sync(1/60); updCam(1/60); } }"""
    est="()=>[mode,!!S.pase,S.pase&&S.pase.alto,'np',S.np,'alto',S.nalto,'buf',!!S.buf,'prim',S.prim||0,'vol',S.vol||0,S.result?S.result.msg||'gol':''].join(' ')"
    pos="j=>{ const q=sitioMate(j); return [q.fuera?q.ex:q.x,q.fuera?q.ey:(q.top+q.pie)/2,q.fuera]; }"
    await E(IN,[1,0,10]); p=await E(pos,1); await E("([x,y])=>PE('pointerdown',x,y)",p); await E(A,3); await E("([x,y])=>PE('pointerup',x,y)",p); print('toque corto   ',await E(est),p)
    await E("()=>PE('pointerdown',200,600)"); 
    for i in range(1,5): await E("i=>{ TT+=18; PE('pointermove',200+i*6,600-i*45); }",i)
    await E("()=>{ TT+=8; PE('pointerup',224,420); }"); print('latigazo en vuelo',await E(est)); await E(A,60); print('   al llegar  ',await E(est))
    TB="([x,y,d])=>{ PE('pointerdown',x,y); for(const k of [6,12,20]){ TT+=16; PE('pointermove',x+(d||0),y-k); } }"
    await E(IN,[5,0,4]); p=await E(pos,1); await E(TB,[p[0],p[1],2]); print('deslizar arriba desde el compañero, 48 ms:',await E(est)); await pg.screenshot(path=T+'r0.png'); await E("([x,y])=>{ TT+=16; PE('pointermove',x,y-80); PE('pointerup',x,y-90); }",p); print('   al soltar no remata solo:',await E(est))
    await E("()=>{ PE('pointerdown',200,600); for(let i=1;i<6;i++){ TT+=16; PE('pointermove',204,600-i*40); } TT+=5; PE('pointerup',204,390); }"); print('   segundo latigazo = remate:',await E(est)); await E(A,150); print('   al llegar:',await E(est))
    await E(IN,[5,0,4]); p=await E(pos,1); await E("([x,y])=>{ PE('pointerdown',x-15,y,1); TT+=30; PE('pointerdown',x+50,y+10,2); }",p); print('dos dedos    ',await E(est)); await E("([x,y])=>{ PE('pointerup',x,y,1); PE('pointerup',x,y,2); }",p); print('   al soltar ',await E(est))
    await E(IN,[5,0,4]); p=await E(pos,1); await E("([x,y])=>{ PE('pointerdown',x-75,y+10,1); TT+=30; PE('pointerdown',x,y,2); }",p); print('dos dedos, el primero cae al lado',await E(est))
    await E(IN,[5,0,4]); p=await E(pos,1); await E("([x,y])=>{ PE('pointerdown',x,y); TT+=400; PE('pointermove',x+5,y-7); PE('pointerup',x+5,y-7); }",p); print('toque largo y tembloroso = raso',await E(est))
    await E(IN,[5,0,4]); p=await E(pos,1); await E("()=>PE('pointerdown',150,650,1)"); await E(A,20); await E("([x,y])=>{ TT+=300; PE('pointerdown',x,y,2); TT+=60; PE('pointerup',x,y,2); }",p); print('arrastrando y toque = raso',await E(est))
    await E(IN,[3,0,4]); p=await E(pos,1); await E(TB,[p[0],p[1],2]); print('Alevín: deslizar no da pase alto',await E(est))
    await E(IN,[3,0,4]); await E("()=>PE('pointerdown',150,650,1)"); await E(A,2); await E("()=>PE('pointermove',175,650,1)"); p=await E(pos,1); await E("([x,y])=>PE('pointerdown',x,y,2)",p); await E(A,2); await E("([x,y])=>PE('pointerup',x,y,2)",p); print('segundo dedo  ',await E(est),await E("()=>!!S.drag")); await E(A,45); await E("()=>PE('pointermove',200,650,1)"); await E(A,3); print('   sigue arrastrando',await E(est),await E("()=>S.drag&&S.drag.px.toFixed(1)+' tx '+S.tx.toFixed(1)"))
    await E(IN,[1,2,4]); await E("()=>{ S.riv=[]; for(const f of figs.riv) f.root.visible=false; S.team[0].y=7.2; S.team[0].x=9; S.team[1].x=11.4; S.team[1].y=6; }"); await E(A,12); p=await E(pos,1); print('   duelo',await E(est),p); await E("([x,y])=>PE('pointerdown',x,y)",p)
    for i in range(1,6): await E("([i,p])=>{ TT+=16; PE('pointermove',p[0]-i*3,p[1]-i*38); }",[i,p])
    await E("p=>{ TT+=6; PE('pointerup',p[0]-15,p[1]-190); }",p); print('latigazo desde encima del compañero (debe chutar)',await E(est))
    await E(IN,[3,1,0]); 
    for j in (1,2):
      p=await E(pos,j)
      if p[2]: await E("([x,y])=>{ PE('pointerdown',x,y); PE('pointerup',x,y); }",p); print('flecha del borde',await E(est)); break
    # coste y final con compañeros
    await E(IN,[7,11,30]); print('ms por fotograma (lógica y poses) con 2 compañeros y 4 defensas', await E("()=>{ const t=performance.now(); for(let i=0;i<60;i++){ sync(1/600); } return ((performance.now()-t)/60).toFixed(2); }"))
    await E("()=>{ S.ball.x=GX; S.ball.y=GY-.2; S.goalX=GX; S.kicks.push({x:9,y:7,sp:15}); finish(true); S.redT=0; S.anim.h=1; }"); await E(A,70); await pg.screenshot(path=T+'r1.png'); await E(A,60); await pg.screenshot(path=T+'r2.png')
    await E(IN,[4,4,20]); await E("()=>finish(false,'Te cortan el pase')"); await E(A,60); await pg.screenshot(path=T+'r3.png'); await E(A,70); await pg.screenshot(path=T+'r4.png')
    await E("()=>{ curCat=0; intro(5); $('bPlay').click(); }"); await E(A,5); await pg.screenshot(path=T+'r5.png'); await E("()=>{ curCat=3; career(); }"); await pg.wait_for_timeout(300); await pg.screenshot(path=T+'r6.png')
    from PIL import Image
    m=Image.new('RGB',(402*7,800)); [m.paste(Image.open(T+f'r{i}.png').convert('RGB'),(402*i,0)) for i in range(7)]; m.resize((1876,533)).save(T+'qm.png')
    print([e for e in errs if 'flatShading' not in e]); await b.close()
asyncio.run(main())
''')
