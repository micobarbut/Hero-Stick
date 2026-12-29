# el moño del 10 venía cortado recto por arriba en la lámina: se redondea y se le repone la línea de tinta. Solo una vez por archivo
from PIL import Image; import numpy as np, subprocess, io
for id in ('10m','10j','10n','10a'):
    f=f'/home/claude/hero-stick/next/cab/h{id}.webp'; im=np.asarray(Image.open(io.BytesIO(subprocess.run(['git','-C','/home/claude/hero-stick','show',f'HEAD:next/cab/h{id}.webp'],capture_output=True).stdout)).convert('RGBA')).astype(float).copy(); hecho=[]
    for n,(x0,y0) in {'F':(0,0),'Q':(512,0),'S':(0,512),'B':(512,512)}.items():
        c=im[y0:y0+512,x0:x0+512]; ins=c[...,3]>128; t=int(np.argmax(ins.any(1))); q=np.where(ins[t+1])[0]; w=q[-1]-q[0] if len(q) else 0
        if w<70: continue
        cx=(q[0]+q[-1])/2; R=w/2+14; X,Y=np.meshgrid(np.arange(512),np.arange(512)); H=min(34,w*.2); yb=t+1+H*(1-np.sqrt(np.clip(1-((X-cx)/R)**2,0,1))); d=(Y-yb)*.95; zona=(np.abs(X-cx)<R)&(Y<t+H+14); a=128+8*d; tin=np.clip((6.5-d)/2.5,0,1)*zona; c[...,:3]=c[...,:3]*(1-tin[...,None])+np.array([38,24,20])*tin[...,None]; c[...,3]=np.where(zona,np.minimum(c[...,3],np.clip(a,0,255)),c[...,3]); hecho.append((n,w))
    if hecho: Image.fromarray(im.clip(0,255).astype('uint8')).save(f,'WEBP',quality=94,alpha_quality=100,method=6,exact=True)
    print(id,hecho)
