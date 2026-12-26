# hoja de contactos: python3 ka.py salida.png '[["gol","peluches",1.5,[13,6]],...]' (tipo, animación, t, posición del héroe)
import math
from PIL import Image,ImageDraw
import io
s=open('/home/claude/t/jt_base.py').read()
exec(s+'''
    L=json.loads(sys.argv[2]); cat=int(sys.argv[3]) if len(sys.argv)>3 else 7; W0=402; ims=[]; await pg.set_viewport_size({'width':300,'height':600})
    await E("()=>{ window.requestAnimationFrame=()=>0; window.RR=renderer.render.bind(renderer); renderer.render=()=>{}; SND.play=()=>{}; resize(); for(const s of ['big','read','banner','hint']) { const e=$(s); if(e) e.style.opacity=0; } }")
    await pg.wait_for_timeout(2500)
    for tipo,an,t,pos,*ex in L:
      m=await E("""([tipo,an,t,pos,cat,lv,riv])=>{ curCat=cat; intro(lv); $('bPlay').click(); mode='run'; for(let i=0;i<10;i++){ update(1/60); sync(1/60); }
        const c=S.team[0]; c.x=pos[0]; c.y=pos[1]; S.tx=c.x; const gol=tipo==='gol'||tipo==='kder'; S.riv.forEach((r,i)=>{ const q=(riv||[])[i]; if(q){ r.x=q[0]; r.y=q[1]; } });
        S.ball.x=gol?GX+.3:c.x; S.ball.y=gol?GY-.2:c.y-.5; S.goalX=GX; const k0=S.kicks.length; if(tipo!=='robo') S.kicks.push({x:9,y:7,sp:15}); finish(gol,tipo==='robo'?'Te roban la bola':gol?'':'El portero despeja el rechace'); if(!gol) S.redT=0;
        const ix=(A,n)=>{ const i=A.findIndex(a=>a[0]===n); if(i<0) throw 'no '+n; return i; }; S.anim.h=0; S.anim.p=0; S.anim.g=0; S.anim.d=0; if(tipo==='gol') S.anim.h=ix(FEST,an); if(tipo==='pena'||tipo==='robo'){ S.anim.p=ix(PENA,an); } if(tipo==='kder') S.anim.d=ix(DERROTA,an); if(tipo==='kgana') S.anim.g=ix(GANA,an);
        const a=S.anim; TG=an==='onda'?99:tipo==='kder'?1:9; TF=tipo==='pena'?.4:9; endT=30; if(tipo==='robo') S.caida=null; const T=tipo==='kder'?TG+t:tipo==='pena'?TF+t:tipo==='robo'?.3+t:t;
        for(let i=0;i<1500&&finS()<T;i++){ update(1/60); sync(1/60); emoTick(1/60); updCam(1/60); } RR(scene,camera); return mode+' '+finS().toFixed(2); }""",[tipo,an,t,pos,cat,ex[0] if ex else 1,ex[1] if len(ex)>1 else None])
      d=await E("()=>{ RR(scene,camera); return renderer.domElement.toDataURL('image/jpeg',.9); }"); import base64
      im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'); im=im.resize((300,600)); ImageDraw.Draw(im).text((6,6),f'{tipo} {an} {t} {pos}',fill=(255,40,40)); ims.append(im)
    n=int(sys.argv[4]) if len(sys.argv)>4 else 6; R=math.ceil(len(ims)/n); o=Image.new('RGB',(300*n,600*R)); [o.paste(i,(300*(k%n),600*(k//n))) for k,i in enumerate(ims)]; o.save(sys.argv[1]); print([e for e in errs if 'flatShading' not in e][:3]); await b.close()
asyncio.run(main())
''')
