# casa el casco y la reja entre dibujos vecinos, sobre la superficie desplegada (columnas: vuelta; filas: altura)
import os; os.chdir('/home/claude/t/todos')
import numpy as np,cv2,json,base64; from PIL import Image
CAB='/home/claude/hero-stick/next/cab/'; KX,KY=12,16; OF={'F':(0,0),'G':(0,0),'Q':(512,0),'S':(0,512),'B':(512,512),'C':(512,512)}; COL={'F':8,'G':10,'Q':12,'S':14,'B':16,'C':18}
def abre(id,j=None):
    j=j or json.load(open(CAB+'fiel.json')); d=j[id]; h=d['h3']; ny,nx=h['n']; V=np.frombuffer(base64.b64decode(h['d']),'<i2').astype(np.float32).reshape(ny,nx,-1); return d,h,V,ny,nx
def malla_(M,ny,nx): gx,gy=np.meshgrid(np.arange((nx-1)*KX+1)/KX,np.arange((ny-1)*KY+1)/KY); return cv2.remap(M,gx.astype(np.float32),gy.astype(np.float32),cv2.INTER_LINEAR)
def despliega(id,v,K,cel,UVm):
    u=v if v in 'FQSB' else {'G':'F','C':'B'}[v]; cx,cy=cel[u]; ox,oy=OF[v]; x=(UVm[...,0]-cx)*1.6+256+ox-.5; y=(cy-UVm[...,1])*1.6+256+oy-.5; return cv2.remap(K,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR)
def uv(V,v): i={'F':6,'G':8,'Q':10,'S':12,'B':14,'C':16}[v]; return V[...,i:i+2]/50.
if __name__=='__main__':
    for id in ('1a','1n'):
        d,h,V,ny,nx=abre(id); K=np.asarray(Image.open(CAB+f'k{id}.webp').convert('RGBA')).astype(np.float32); K[...,:3]=K[...,:3]*(K[...,3:]/255)+np.array([255,120,200.])*(1-K[...,3:]/255); o=[]
        for v in 'FGQSB': im=despliega(id,v,K,d['cel'],malla_(uv(V,v),ny,nx))[::-1,:,:3].astype(np.uint8).copy(); cv2.putText(im,v,(8,40),0,1.2,(255,0,0),3); o.append(im)
        Image.fromarray(np.hstack(o)).save(f'/tmp/des{id}.png'); print(o[0].shape)
