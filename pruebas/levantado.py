s=open('/home/claude/t/jt_base.py').read()
exec(s+r'''
    from PIL import Image
    A="(n)=>{ for(let i=0;i<n;i++){ update(1/60); sync(1/60); emoTick(1/60); updCam(1/60);} renderer.render(scene,camera); draw2d(); }"
    await E("()=>{ window.requestAnimationFrame=()=>0; window.TT=performance.now()+5000; c2d.setPointerCapture=()=>{}; window.PE=(k,x,y,id=1)=>{ const r=c2d.getBoundingClientRect(), e=new PointerEvent(k,{clientX:x+r.left,clientY:y+r.top,pointerId:id,bubbles:true}); Object.defineProperty(e,'timeStamp',{value:TT}); c2d.dispatchEvent(e); }; }")
    print(await E("""()=>{ curCat=2; intro(1); $('bPlay').click(); mode='run'; const o=[]; for(let i=0;i<100&&mode==='run';i++){ if(i%12===0) o.push(i+':'+({'#8fe07f':'verde','#f3701e':'naranja','#d0391b':'rojo'})[estadoPase(1)[0]]); update(1/60); sync(1/60); updCam(1/60); } return o.join(' ')+' '+mode; }"""))
    await E("()=>{ intro(1); $('bPlay').click(); mode='run'; $('hint').style.display='none'; }"); await E(A,24); await pg.screenshot(path=T+'y0.png')
    await E("()=>{ const q=sitioMate(1), x=q.x, y=(q.top+q.pie)/2; PE('pointerdown',x,y); for(let i=1;i<5;i++){ TT+=16; PE('pointermove',x,y+i*16); } PE('pointerup',x,y+70); }"); print('deslizar atrás:',await E("()=>S.pase&&[S.pase.pic,S.pase.alto,S.npic,S.pase.T.toFixed(2)].join(' ')"))
    print(await E("()=>{ const o=[]; let k=0, m=9, r=S.riv.find(r=>r.k==='tapa'); while(S.pase&&k++<200&&mode!=='ended'){ update(1/60); sync(1/60); updCam(1/60); if(S.pase&&S.pase.t>S.pase.T*.4&&!window.FO){ window.FO=1; break; } } return 'bola a '+(S.ball.z*100).toFixed(0)+' cm, defensa a '+Math.hypot(S.ball.x-r.x,S.ball.y-r.y).toFixed(2)+' m '+mode; }")); await E("()=>{ const b=S.ball; camera.position.set(b.x-1.6,.7,b.z+b.y+2.2); camera.lookAt(b.x,.35,b.y); camera.updateMatrixWorld(); renderer.render(scene,camera); g2.clearRect(0,0,999,999); }"); await pg.screenshot(path=T+'y1.png')
    print(await E("()=>{ let k=0; while(S.pase&&k++<200){ update(1/60); sync(1/60); updCam(1/60); } return 'recibe: '+mode+' cortes '+(S.result?S.result.msg:'no')+' estrella '+obOk(); }"))
    # los tres pases contra el mismo stick
    print(await E("""()=>{ const R={}; for(const t of [false,'pic']) { let c=0,n=0; for(let i=0;i<40;i++){ curCat=2; intro(1); $('bPlay').click(); mode='run'; for(let k=0;k<10+i;k++) update(1/60); if(mode!=='run') continue; const e=estadoPase(1)[0]; if(e!=='#f3701e') continue; n++; pasa(1,t); let k=0; while(S.pase&&k++<300) update(1/60); if(S.result&&/cortan/.test(S.result.msg)) c++; } R[t||'raso']='cortados '+c+' de '+n; } return JSON.stringify(R); }"""))
    m=Image.new('RGB',(804,800)); [m.paste(Image.open(T+f'y{i}.png').convert('RGB'),(402*i,0)) for i in (0,1)]; m.save(T+'qy.png'); print([e for e in errs if 'flatShading' not in e][:4]); await b.close()
asyncio.run(main())
''')
