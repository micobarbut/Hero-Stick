# separa la reja y el casco (k1*.webp, con alfa) de la cara de dentro (c1*.webp, sin barras)
import sys,os; os.chdir('/home/claude/t/todos')
import numpy as np, cv2; from PIL import Image; from scipy import ndimage as nd
CAB='/home/claude/hero-stick/next/cab/'; C=512
def capa(id,VI,D):
    H=np.asarray(Image.open(f'/home/claude/t/todos/out/h{id}.webp' if os.path.exists(f'/home/claude/t/todos/out/h{id}.webp') else CAB+f'h{id}.webp').convert('RGBA')).copy(); K=np.zeros_like(H); K[...]=H; K[...,3]=255; F=H.copy(); F[...,3]=255; info={}
    for q,v in enumerate('FQS'):
        y,x=(q//2)*C,(q%2)*C; a=H[y:y+C,x:x+C,:3]; V=VI[v]; pt=lambda n:(lambda p:((p[0]-V.cx)*1.6+256,(V.cy-p[1])*1.6+256))(V.mm(D[v][n])); L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB).astype(np.float32); ch=np.hypot(L[...,1]-128,L[...,2]-128)
        q4=[pt(n) for n in {'F':('TL','TR','BR','BL'),'Q':('tn','tf','bn'),'S':('tb','tf','bb')}[v]]; bo=pt('ch'); y0=min(p[1] for p in q4); caja=np.zeros((C,C),bool); xs=[p[0] for p in q4]; caja[int(y0-12):int(bo[1]-12*1.6),int(min(xs)-10):int(max(xs)+14)]=True
        cl=(L[...,0]>(128 if id=='1n' and v=='F' else 150))&(ch<(18 if id=='1n' and v=='F' else 14)); cl&=caja; l,n=nd.label(cl,structure=np.ones((3,3))); fl=nd.find_objects(l); W=max(xs)-min(xs); ok=[i+1 for i,s in enumerate(fl) if (s[1].stop-s[1].start)>.5*W or (s[0].stop-s[0].start)>.42*(bo[1]-y0)]; ba=np.isin(l,ok)
        J=np.array(pt('ja')); pol=[pt('TL'),pt('TR'),pt('BR'),J+[40,2],J-[40,-2],pt('BL')] if v=='F' else [pt('tn'),pt('tf'),J+[6,4],J+[-22,6],pt('bn')] if v=='Q' else [pt('tb'),pt('tf'),J+[8,-2],J+[-14,8],pt('bb')]
        lleno=np.zeros((C,C),np.uint8); cv2.fillPoly(lleno,[np.round(pol).astype(np.int32)],1); lleno=nd.binary_dilation(lleno>0,iterations=3); osc=(L[...,0]<(120 if id=='1n' else 100))&(ch<17); ba2=ba|(nd.binary_dilation(ba,iterations=5)&osc)|(nd.binary_dilation(ba,iterations=2))
        hue=lleno&~ba2; hue=nd.binary_opening(hue,iterations=1); l,n=nd.label(hue); b=np.bincount(l.ravel()); b[0]=0; hue=np.isin(l,np.where(b>40)[0]); zb=lleno&~nd.binary_erosion(lleno,iterations=15); cb=(L[...,0]>128)&(ch<18)&zb; hue&=~(cb|(nd.binary_dilation(cb,iterations=4)&osc)); l,n=nd.label(hue); b=np.bincount(l.ravel()); b[0]=0; toca=np.unique(l[lleno&~nd.binary_erosion(lleno,iterations=2)]); hue=np.isin(l,[i for i in range(1,n+1) if b[i]>40 and not (i in toca and b[i]<900)]);  info[v]=(int(hue.sum()),int(ba.sum()))
        al=cv2.GaussianBlur((~hue).astype(np.float32)*255,(0,0),.7); K[y:y+C,x:x+C,3]=al.astype(np.uint8)
        # cara: se rellena lo que tapan las barras con lo que hay a los lados, y por fuera se prolonga
        dentro=nd.binary_erosion(hue,iterations=2); ix=nd.distance_transform_edt(~dentro,return_distances=False,return_indices=True); z=a[ix[0],ix[1]]; z=cv2.inpaint(z,(nd.binary_erosion(lleno,iterations=7)&~dentro).astype(np.uint8)*255,5,cv2.INPAINT_TELEA); F[y:y+C,x:x+C,:3]=np.where(hue[...,None]&dentro[...,None],a,z)
    Image.fromarray(K).save(CAB+f'k{id}.webp',quality=88,method=6); Image.fromarray(F).save(CAB+f'c{id}.webp',quality=88,method=6); print(id,info,os.path.getsize(CAB+f'k{id}.webp')//1024,os.path.getsize(CAB+f'c{id}.webp')//1024); return K,F
if __name__=='__main__':
    from constr import Vista,KP; o=[]
    for e in 'nmja':
        id='1'+e; Fv=Vista(id,'F'); VI={'F':Fv}; [VI.__setitem__(v,Vista(id,v,Fv)) for v in 'QS']; K,F=capa(id,VI,KP[e]); b=np.zeros((1024,1024,3),np.uint8)+np.uint8([255,0,255]); a=K[...,3:]/255.; o.append(np.hstack([(K[...,:3]*a+b*(1-a)).astype(np.uint8),F[...,:3]]))
    Image.fromarray(np.vstack([np.hstack([z[:,:1024][:512],np.hstack([z[512:,:512]])]) for z in o])).save('/tmp/reja2.png')
    Image.fromarray(np.vstack([np.hstack(o[:2]),np.hstack(o[2:])])).resize((2048,1024)).save('/tmp/reja.png')
