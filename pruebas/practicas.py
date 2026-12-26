s=open('/home/claude/t/jt_base.py').read()
exec(s+r'''
    await E("""()=>{ window.requestAnimationFrame=()=>0; window.TT=performance.now()+5000; c2d.setPointerCapture=()=>{}; window.PE=(k,x,y,id=1)=>{ const r=c2d.getBoundingClientRect(), e=new PointerEvent(k,{clientX:x+r.left,clientY:y+r.top,pointerId:id,bubbles:true}); Object.defineProperty(e,'timeStamp',{value:TT}); c2d.dispatchEvent(e); };
      window.F=(n)=>{ for(let i=0;i<n;i++){ TT+=16.7; update(1/60); sync(1/60); emoTick(1/60); updCam(1/60); } }; window.DIB=()=>{ renderer.render(scene,camera); draw2d(); }; }""")
    keys=await E("()=>Object.keys(LEC)"); k=0; im=[]
    from PIL import Image
    for q in keys:
      await E("q=>{ TVISTO.clear(); curCat=5; lvIdx=0; empiezaTut([q],false,1); window.HECHO=[]; }",q); res=''; foto=0
      for it in range(1500):
        st=await E("""()=>{ if(!TUT) return ['fin']; if(TUT.fin) { F(2); return ['r',!!(TUT&&TUT.fin&&TUT.fin.ok)]; } F(2); if(!TUT||TUT.fin) return ['-']; const c=TUT.act; if(c&&c.lee) return ['lee',200,500,TUT.n,(TUT.esp=(TUT.esp||0)+1)]; const m=c&&c.m&&c.m(); return m?[m[0],m[1],m[2],TUT.n,(TUT.esp=(TUT.esp||0)+1)]:['-']; }""")
        if st[0]=='fin': res='completada'; break
        if st[0]=='r': res='ok' if st[1] else 'fallo'; continue
        if st[0]=='-' or st[4]<12: continue
        if foto<5 and q in ('picada','alto','aros') and st[4]==12:
          await E("()=>DIB()"); await pg.screenshot(path=T+'x.png'); im.append(Image.open(T+'x.png').convert('RGB')); foto+=1
        g,x,y=st[0],st[1],st[2]
        await E("""([g,x,y])=>{ TUT.esp=0; if(g==='lee'){ PE('pointerdown',x,y); PE('pointerup',x,y); } else if(g==='baja'){ PE('pointerdown',x,y); for(let i=1;i<6;i++){ TT+=16; PE('pointermove',x,y+i*18); } PE('pointerup',x,y+95); } else if(g==='toca'){ PE('pointerdown',x,y); TT+=60; PE('pointerup',x,y); } else if(g==='sube'){ PE('pointerdown',x,y); for(let i=1;i<6;i++){ TT+=16; PE('pointermove',x,y-i*18); } PE('pointerup',x,y-95); }
          else if(g==='tiro'){ const X=x+(S.bit?(S.gk.x>GX?-60:60)*sideX():40); PE('pointerdown',x,y); for(let i=1;i<7;i++){ TT+=16; PE('pointermove',x+(X-x)*i/6,y-i*38); } TT+=5; PE('pointerup',X,y-235); }
          else { PE('pointerdown',x,y); if(g==='zig'){ for(let r=0;r<10&&TUT&&!TUT.fin&&TUT.act&&TUT.act.m&&TUT.act.m()[0]==='zig';r++){ const s=r%2?-1:1; for(let i=0;i<5;i++){ F(1); PE('pointermove',x-s*70+s*140*(i+1)/5,y); } } if(TUT&&TUT.k==='recula'){ for(let i=0;i<8;i++){ F(1); PE('pointermove',x+20*i,y); } F(50); } }
            else { for(let i=0;i<14;i++){ F(1); PE('pointermove',x+13*i,y-(TUT&&TUT.k==='rechace'?i*3:0)); } F(20); } PE('pointerup',x+100,y); } }""",[g,x,y])
      
      if q in ('picada','alto'): print('   colores al empezar:',await E("q=>{ TVISTO.clear(); empiezaTut([q],false,1); const r=[1,2,3].map(j=>'id'+S.team[j].id+' '+({'#8fe07f':'verde','#f3701e':'naranja','#d0391b':'rojo'})[estadoPase(j)[0]]+' '+estadoPase(j)[1]).join(', '); dejaTut(); TVISTO.add(q); return r; }",q))
      print(q.ljust(10),res,'fallos',await E("()=>TUT?TUT.fallos:0"),'aprendida',await E("q=>TVISTO.has(q)",q),'vueltas',it,flush=True)
      if res!='completada': await E("()=>DIB()"); await pg.screenshot(path=T+'mal_'+q+'.png'); await E("()=>dejaTut()")
    n=len(im); m=Image.new('RGB',(201*12,400*((n+11)//12))); [m.paste(x.resize((201,400)),(201*(i%12),400*(i//12))) for i,x in enumerate(im)]; m.save(T+'qt.png')
    print(n,[e for e in errs if 'flatShading' not in e][:5]); await b.close()
asyncio.run(main())
''')
