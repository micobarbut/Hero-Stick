# tira del director de cámara: python3 visual/camaras.py <html> salida.png entrada[:cat[:nivel]] | repe:v[:pw:th:cat]
import sys,json,asyncio,io,base64; from PIL import Image
HT,FOTO=sys.argv[1:3]; QC=sys.argv[3:]; sys.argv=['x',HT]; s=open('/home/claude/t/visual/mide.py').read(); i=s.index("    for n,js in CASOS:")
s=s[:i]+'''    f=[]; NF=36
    for _ in range(60):
        if await E("typeof VLAB!=='undefined'&&!!VLAB&&!!FIS"): break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(1000); await E("(()=>{ GRAF.lab=null; GRAF.i=0; GRAF.aplica(); renderer.setPixelRatio(2.4); window.zzl=n=>{ for(let i=0;i<n;i++){ if(!DIR.repite(1/60)){ update(1/60); sync(1/60); DIR.graba(1/60); } emoTick(1/60); updCam(1/60); DIR.tick(1/60); POST.animo(1/60); } }; })()")
    for c in QC:
        k=c.split(':')
        if k[0]=='entrada':
            ct=k[1] if len(k)>1 else '5'; js="document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); heroId=+("+__import__('os').environ.get('HE','7')+"); heroEl=0; curCat="+ct+"; DIR.vistas.clear(); intro("+(k[2] if len(k)>2 else '2')+"); $('bPlay').click(); if(TUT) saltaTut(); zzl(2);"; paso=6
        else:
            v=k[1]; pw=k[2] if len(k)>2 else '1'; th=k[3] if len(k)>3 else '.6'; ct=k[4] if len(k)>4 else '5'; js="juega("+ct+",2); S.riv.forEach((r,i)=>{r.x=GX+2+i;r.y=GY+5}); S.team[0].y=GY+5; S.team[0].x=GX+.9; mode='run'; placeBall(); enterDuel(null); S.espera=0; zzl(45); S.lv.gk.q=0; S.lv.gk.spd=0; S.gk.x=GX+1.2; S.shot={tx:GX-.55,th:"+th+",pw:"+pw+"}; kick(shotFrom(S.shot)); let n=0; while(!DIR.R&&n++<400) { S.gk.x+=.0; zzl(1); } if(DIR.R){ DIR.R.v="+v+"; }"; paso=16
        await E("(()=>{ "+js+" })()"); inf=[]
        for n in range(NF):
            d=json.loads(await E("(()=>{ renderer.info.reset(); POST.pinta(); const F=figs.team[0], h=F.head.getWorldPosition(V3()), p=h.clone().project(camera), q=h.clone(); q.y+=.30*(S.lv.sc||1); q.project(camera); const C=renderer.domElement, X=(p.x+1)/2*C.width, Y=(1-p.y)/2*C.height, z=Math.max(30,Math.abs(q.y-p.y)/2*C.height*1.15), cv=document.createElement('canvas'); cv.width=cv.height=240; cv.getContext('2d').drawImage(C,X-z,Y-z*.95,z*2,z*2,0,0,240,240); const u=cv.toDataURL('image/jpeg',.92), o=[mode,!!DIR.E,DIR.R?+(DIR.R.t-DIR.tk).toFixed(2):null,DIR.T.length,S.result&&S.result.goal,+finS().toFixed(2)]; zzl("+str(paso)+"); return JSON.stringify([u,o]); })()")); f.append(Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1]))).convert('RGB')); inf.append(d[1])
        print(c,len(inf),sum(1 for q in inf if q[1]))
    o=Image.new('RGB',(12*200,200*((len(f)+11)//12))); [o.paste(q.resize((200,200),3),(k%12*200,k//12*200)) for k,q in enumerate(f)]; o.save(FOTO); print(o.size,[e for e in errs if 'flatShading' not in e][:3]); await b.close()
\'\'\')
asyncio.run(main('',[],1,1))
'''
exec(compile(s,'p','exec'))
