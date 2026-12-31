# Pide a la API de OpenAI las 4 hojas de cada cabeza, las revisa contra su plantilla y repite solo las que salen mal.
# laminas/pedido.txt: una línea «tope <dólares>» y una línea por cabeza (id del juego: 26n, 107m, 126a...).
import os,sys,io,json,base64,time,threading,subprocess,uuid,urllib.request,urllib.error,concurrent.futures as cf
import numpy as np,cv2
from PIL import Image
from scipy import ndimage as N
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'../docs/giro')); import plantillas as pl
KEY=os.environ.get('OPENAI_API_KEY','').strip(); URL=os.environ.get('OKH_URL','https://api.openai.com/v1/images/edits'); MOD=os.environ.get('OKH_MODELO') or 'gpt-image-2.6-sunburst'; CAL=os.environ.get('OKH_CALIDAD') or 'high'; REP=3
L=[l.split('#')[0].strip() for l in open(D+'/pedido.txt')]; TOPE=min(30.,next((float(l.split()[1]) for l in L if l.startswith('tope')),2.)); IDS=[l for l in L if l and not l.startswith('tope')]
PR={1:open(D+'/prompt-giro.txt').read(),2:open(D+'/prompt-gestos.txt').read()}; gasto=0.; curso=0; cer=threading.Lock(); para=threading.Event(); INF=[]
def plantilla(id,k):
    f=f'{D}/fijas/{id}-{k}.png'
    if os.path.exists(f): return Image.open(f).convert('RGB')
    o,_=pl.giro(id) if k==1 else pl.rej(id,'FQS'[k-2]); return Image.fromarray(np.clip(o+.5,0,255).astype(np.uint8))
def pide(im,k):
    global gasto,curso
    tam=(2160,720) if k==1 else (1536,1024); b=io.BytesIO(); im.resize(tam,Image.LANCZOS).save(b,'PNG'); lim='okh'+uuid.uuid4().hex; c=b''
    for n,v in dict(model=MOD,prompt=PR[1 if k==1 else 2],size=f'{tam[0]}x{tam[1]}',quality=CAL,output_format='png',background='opaque',n='1').items(): c+=f'--{lim}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n'.encode()
    c+=f'--{lim}\r\nContent-Disposition: form-data; name="image[]"; filename="plantilla.png"\r\nContent-Type: image/png\r\n\r\n'.encode()+b.getvalue()+f'\r\n--{lim}--\r\n'.encode()
    for i in range(6):
        if para.is_set(): raise RuntimeError('parado')
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(URL,c,{'Authorization':'Bearer '+KEY,'Content-Type':'multipart/form-data; boundary='+lim}),timeout=420)); break
        except urllib.error.HTTPError as e:
            t=e.read().decode(errors='replace')[:600]
            try: er=json.loads(t).get('error') or {}
            except Exception: er={}
            t=str(er.get('message') or t).replace(KEY or '\0','***')
            if e.code in(400,401,403,404) or er.get('code') in('insufficient_quota','billing_hard_limit_reached'): para.set(); raise RuntimeError(f'OpenAI responde {e.code}: {t}')
            time.sleep(min(90,12*2**i))
        except (urllib.error.URLError,TimeoutError,ConnectionError): time.sleep(15)
    else: raise RuntimeError('OpenAI no responde')
    u=r.get('usage') or {}; ti=(u.get('input_tokens_details') or {}); g=(u.get('output_tokens',7000)*30+ti.get('image_tokens',u.get('input_tokens',3000))*8+ti.get('text_tokens',0)*5)/1e6
    with cer: gasto+=g; curso-=1
    return Image.open(io.BytesIO(base64.b64decode(r['data'][0]['b64_json']))).convert('RGB'),g
gr=lambda a:cv2.GaussianBlur(cv2.cvtColor(np.asarray(a),cv2.COLOR_RGB2GRAY),(0,0),1.5).astype(np.float32)
def casa(t,h,x0,y0,x1,y1,m=22):   # parecido y desplazamiento de un trozo de la plantilla en la hoja
    a,b=max(0,y0-m),max(0,x0-m); q=cv2.matchTemplate(h[a:y1+m,b:x1+m],t[y0:y1,x0:x1],cv2.TM_CCOEFF_NORMED); _,c,_,p=cv2.minMaxLoc(q); return c,max(abs(p[0]+b-x0),abs(p[1]+a-y0))
def cajas(a,n):
    f=np.asarray(a).astype(int); m=(f[...,1]-np.maximum(f[...,0],f[...,2]))<45; l,k=N.label(m); z=N.sum(m,l,range(1,k+1)); o=N.find_objects(l); return sorted([(o[i][1].start,o[i][0].start,o[i][1].stop,o[i][0].stop) for i in np.argsort(z)[-n:] if z[i]>4000])
def revisa(p,h,k):   # lista de fallos; vacía = buena
    h=h.resize(p.size,Image.LANCZOS); t,g=gr(p),gr(h); F=[]
    if k==1:
        cs=cajas(p,4)
        for n,c in zip(('frente','tres cuartos','perfil','espalda'),cs):
            y1=c[1]+int((c[3]-c[1])*(.55 if c[3]-c[1]>c[2]-c[0]+40 else .9)); r,d=casa(t,g,c[0],c[1],c[2],y1)
            if r<.86 or d>18: F.append(f'{n}: parecido {r:.2f}, movida {d} px')
        z=g[:, cs[2][2]+15:cs[3][0]-15]; f=np.asarray(h).astype(int)[:, cs[2][2]+15:cs[3][0]-15]; oc=((f[...,1]-np.maximum(f[...,0],f[...,2]))<45).mean()
        if oc<.08: F.append('falta la cabeza de 135°')
        return F
    W,H=p.size; CE=[(int(j%4*W/4),int(j//4*H/3)) for j in range(12)]; b=[c for c in cajas(p.crop((0,0,W//4,H//3)),1)][0]; hp=b[1]+int((b[3]-b[1])*.42); dif=0; ca=[]
    for j,(x,y) in enumerate(CE):
        r,d=casa(t,g,x+b[0],y+b[1],x+b[2],y+hp)
        if r<.86 or d>18: F.append(f'casilla {j+1}: parecido {r:.2f}, movida {d} px')
        ca.append(cv2.resize(g[y+hp:y+b[3],x+b[0]:x+b[2]],(120,90)))
    ig=[j+1 for j in range(1,12) if (np.abs(ca[j]-ca[0])>30).mean()<.004]
    if len(ig)>2: F.append(f'gestos iguales al neutro: {ig}')
    return F
def hoja(id,k):
    global curso
    f=f'{D}/hechas/{id}-{k}.webp'
    if os.path.exists(f): return
    p=plantilla(id,k); mejor=None
    for i in range(REP):
        with cer:
            if gasto+(curso+1)*.12>TOPE: para.set()   # cuenta también las que están en marcha
            else: curso+=1
        if para.is_set(): break
        t=time.time(); h,g=pide(p,k); F=revisa(p,h,k); print(f'{id}-{k} intento {i+1}: {"bien" if not F else "; ".join(F)[:300]} · {g:.3f} $ · {time.time()-t:.0f} s · total {gasto:.2f} $',flush=True)
        if mejor is None or len(F)<len(mejor[1]): mejor=(h,F)
        if not F: break
    if mejor:
        mejor[0].save(f,lossless=True,method=4); INF.append(f'{id}-{k}: '+('bien' if not mejor[1] else 'REVISAR: '+'; '.join(mejor[1])))
def sube(m):
    if os.environ.get('OKH_LOCAL'): return
    subprocess.run(['git','add','laminas/hechas','laminas/informe.txt'],check=True)
    if subprocess.run(['git','diff','--cached','--quiet']).returncode: subprocess.run(['git','commit','-qm',m+' [skip ci]'],check=True); subprocess.run(['git','pull','-q','--rebase'],check=True); subprocess.run(['git','push','-q'],check=True)
def informe(e): open(D+'/informe.txt','w').write(f'{e}\nmodelo {MOD}, calidad {CAL}, gastado {gasto:.2f} $ de {TOPE:.2f} $\n'+'\n'.join(sorted(INF))+'\n')
malos=[i for i in IDS if i not in pl.J and not os.path.exists(f'{D}/fijas/{i}-1.png')]
if malos: sys.exit(f'no existen: {malos}')
if not KEY:
    for i in IDS[:1]: [plantilla(i,k) for k in (1,2,3,4)]
    informe('FALTA LA CLAVE: secreto OPENAI_API_KEY. Lo demás funciona: '+', '.join(IDS)); sube('Láminas: falta la clave'); print('::warning::Falta el secreto OPENAI_API_KEY'); sys.exit(0)
est='TERMINADO'
for a in range(0,len(IDS),2):   # de dos en dos cabezas: se guarda según salen
    with cf.ThreadPoolExecutor(4) as ex:
        for q in cf.as_completed([ex.submit(hoja,i,k) for i in IDS[a:a+2] for k in (1,2,3,4)]):
            try: q.result()
            except Exception as e: est='PARADO: '+(str(e) if str(e)!='parado' else 'tope de gasto') if est=='TERMINADO' else est; print(est,flush=True)
    if para.is_set() and est=='TERMINADO': est='PARADO: tope de gasto'
    informe(est if para.is_set() or a+2>=len(IDS) else 'EN MARCHA'); sube('Láminas '+' '.join(IDS[a:a+2]))
    if para.is_set(): break
print(est,f'{gasto:.2f} $')
