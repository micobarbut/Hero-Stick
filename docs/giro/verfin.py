# todos los finales con la cámara del juego: python3 visual/verfin.py <html> <salida.jpg> <cat> <fest|pena|gana|derrota> <desde-hasta>
import sys,os
HTML,SAL,CATX,TIPO,RG=sys.argv[1:6]; DE,HA=map(int,RG.split('-')); HE=os.environ.get('HEROE','7'); NF=int(os.environ.get('NF','9'))
s=open('/home/claude/t/visual/anim.py').read(); s=s.replace("HTML,SAL=sys.argv[1:3]; CATS=(sys.argv[3] if len(sys.argv)>3 else '0,2,4,5,7').split(',')","")
i=s.index("    r=await E(\"(()=>{ montaR(5); pasoX(3)"); 
s=s[:i]+'''    import io,base64; from PIL import Image,ImageDraw; W=230; filas=[]; await pg.wait_for_timeout(1500)
    await E("heroId="+HE+"; 0") if HE!='7' else 0
    for h in range(DE,HA+1):
        gol=TIPO in('fest','derrota'); L={'fest':'FEST','pena':'PENA','gana':'GANA','derrota':'DERROTA'}[TIPO]; port=TIPO in('gana','derrota')
        nom=await E("(()=>{ let q=99; Math.random=()=>(q=(q*16807)%2147483647)/2147483647; montaR("+CATX+"); pasoX(20); finish("+('true' if gol else 'false')+",'"+('' if gol else 'Parada del portero')+"'); S.anim."+('h' if gol else 'p')+"="+(str(h)+"%"+('FEST' if gol else 'PENA')+".length" if not port else ('3' if gol else '1'))+"; S.anim."+('d' if gol else 'g')+"="+(str(h) if port else '0')+"; window.zzS=JSON.stringify(S.anim); return "+L+"["+str(h)+"][0]; })()")
        FR=[]; t0=0; dur=await E("(window.zzI=0, S.anim.tj||S.anim.T||0)")
        paso=int(os.environ.get('PASO','26')); ini=int(os.environ.get('INI','28'))
        await E("pasoX("+str(ini)+")")
        for k in range(NF):
            u=await E("(()=>{ renderer.info.autoReset=true; if(typeof updCam==='function') updCam(1/60); POST.pinta(); return renderer.domElement.toDataURL('image/jpeg',.85); })()"); im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); hh=im.height*W//im.width; im=im.resize((W,hh)).crop((0,int(hh*.12),W,int(hh*.80))); FR.append(im); await E("pasoX("+str(paso)+")")
        filas.append((h,nom,FR)); 
    H=filas[0][2][0].height; o=Image.new('RGB',(NF*(W+3),len(filas)*(H+18)),(20,33,27)); d=ImageDraw.Draw(o)
    for r,(h,n,L) in enumerate(filas):
        d.text((6,r*(H+18)+3),f'{TIPO} {h} {n}  cat {CATX}',fill=(255,200,120))
        for k,im in enumerate(L): o.paste(im,(k*(W+3),r*(H+18)+16))
    o.save(SAL,quality=88); print(o.size,[e for e in errs if 'flatShading' not in e][:3]); await b.close()
\'\'\')
asyncio.run(main('',[],1,1))
'''
exec(compile(s,'v','exec'))
