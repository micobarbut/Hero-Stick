# foto de selección: el retrato original entero, con cuello y camiseta (la camiseta se tiñe en el juego con la equipación elegida)
import sys; sys.path[:0]=['/home/claude/t/p26','/home/claude/t/p26/A/c4']; import h5; from h5 import *; import med as MED; IDS=['n','m','k','j','a']; C='/home/claude/t/p26/'
os.makedirs(C+'f6',exist_ok=True); hs=[]; UP='/mnt/user-data/uploads/'
DBG={}
CIN={'n':[(893,358),(910,361),(920,367),(935,381),(950,394),(965,408),(974,417),(977,407),(979,395),(976,385),(968,374)],
'm':[(867,341),(878,344),(890,349),(905,357),(925,372),(945,386),(965,402),(980,413),(982,400),(982,387),(976,376),(966,366)],
'k':[(857,335),(870,336.5),(887,344.5),(907,358),(932,377),(957,397),(984,421),(986,399.5),(982,387),(970,372)],
'j':[(851.5,334.5),(860,336),(878,343),(900,358),(925,377),(950,396),(975,414.5),(992,432.5),(993,409.5),(988,394.5),(974,377)],
'a':[(973,344),(980,346.5),(1001,356.5),(1031,378),(1065,405),(1088,428),(1110.5,451),(1120,436.5),(1126,420),(1125,403),(1115,390)]}
SE={'n':[(880,372),(895,379),(915,392),(935,407),(955,424),(979,443),(987,428),(990,410),(990,398),(987,388)],
'm':[(854.5,361),(870,363.5),(890,373),(910,384),(930,398),(950,412),(970,428),(989.5,448),(996,432),(999,412),(998,398),(994,384)],
'k':[(844,354),(852,356),(870,363),(895,379.5),(920,399.5),(945,418),(970,438),(993,453),(999,439.5),(1002,419.5),(999,397),(992,383)],
'j':[(840,357),(853,361),(875,372),(900,388),(925,407),(950,424.5),(975,443),(1001.5,461.5),(1008,447),(1011,424.5),(1008,404.5),(1000,392)],
'a':[(956,362),(978,368),(1008,386.5),(1038,410),(1065,436.5),(1088,458),(1114,484),(1128,460),(1140,435),(1143,420),(1140,405)]}
IZ={'n':[(880,371),(887,360)],'m':[(854.5,360),(861,346)],'k':[(844,353),(851,338)],'j':[(840,357),(845,339.5)],'a':[(956,361),(966,345)]}
DE={'n':[(968,371),(976,375),(983,382)],'m':[(965,357),(975,362),(984,371)],'k':[(969,358),(980,367)],'j':[(973,363),(985,372)],'a':[(1116,384),(1128,391.5)]}
CUE={e:(IZ[e]+CIN[e]+DE[e]+SE[e][::-1],SE[e]) for e in SE}
def hacer(id):
    q=[tuple(v) for v in MED.D_[id]['Q']]; im=np.asarray(Image.open(C+'L'+id+'.png').convert('RGB')); ey=(q[0][1]+q[1][1])/2; D=q[4][1]-ey; b='26'
    # recorte de trabajo
    x0=int(q[5][0]-D*1.55); x1=int(q[1][0]+D*1.0); y0=int(ey-D*2.2); y1=int(q[4][1]+D*1.25); x0,y0=max(0,x0),max(0,y0); x1,y1=min(im.shape[1] if id=='a' else 1086,x1),min(im.shape[0],y1); k=140/D
    A=cv2.resize(im[y0:y1,x0:x1],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA).astype(np.float32); H,W=A.shape[:2]; P=lambda p:np.array([(p[0]-x0)*k,(p[1]-y0)*k]); L_=labf(A); yy,xx=np.mgrid[0:H,0:W]
    # fondo: lo que se parece al gris local y toca el borde, más los huecos claros
    far=np.ones((H,W),bool); e1=P(q[5]); ch=P(q[4]); bgc=np.median(A[int(H*.02):int(H*.12),int(W*.02):int(W*.12)].reshape(-1,3),0); e_r=P(q[1]); lad=A[int(e_r[1]):int(e_r[1])+20,-12:]; bgc=bg2=np.median(im[0:30,700:760].reshape(-1,3),0)
    d=np.minimum(np.linalg.norm(A-bgc,axis=-1),np.linalg.norm(A-bg2,axis=-1)); g=(d<30)&(np.ptp(A,-1)<34); l,n=nd.label(nd.binary_opening(g,iterations=4 if id in('107m',) else 1)); borde=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}; area=np.bincount(l.ravel(),minlength=n+1); c_=nd.mean(d,l,range(n+1)); cara=((xx-(P(q[0])[0]+P(q[1])[0])/2)/(D*k*.85))**2+((yy-P(q[2])[1])/(D*k*.75))**2<1; ojs=(((xx-P(q[0])[0])/(D*k*.34))**2+((yy-P(q[0])[1])/(D*k*.26))**2<1)|(((xx-P(q[1])[0])/(D*k*.24))**2+((yy-P(q[1])[1])/(D*k*.26))**2<1)
    fo=np.zeros((H,W),bool)
    for i in range(1,n+1):
        if i in borde or (area[i]>25 and c_[i]<(30 if id=='8a' else 18 if id not in('107m','107n') else 8) and not (ojs&(l==i)).any()): fo|=l==i
    if id!='a': Xs,Ys=x0+xx/k,y0+yy/k; fo|=((Xs>1052)&(Ys<100))|((Xs>1053)&(Ys>338))
    m=~nd.binary_dilation(fo,iterations=2 if id!='107m' else 4,mask=g|(np.linalg.norm(A-bgc,axis=-1)<60) if id=='107m' else None)
    if id=='3m': m&=xx>P(q[5])[0]-D*k*.755
    m=m; l,n=nd.label(nd.binary_opening(m,iterations=2)); s=l[int(P(q[2])[1]),int(P(q[2])[0]-20)]; m=nd.binary_dilation(l==s,iterations=2,mask=m); 
    # camiseta de la lámina fuera: se vuelve a dibujar lisa, con su cuello y su tinta, para teñirla con la equipación del jugador
    cu,se=CUE[id]; esc=lambda p:np.round(np.array([P(v) for v in p])*8).astype(np.int32); lisas=np.zeros((H,W),np.uint8); cv2.fillPoly(lisas,[esc(cu)],255,cv2.LINE_AA,3); col_=lisas>127
    ch_=np.hypot(L_[...,1]-128,L_[...,2]-128); hue=np.degrees(np.arctan2(L_[...,2]-128,L_[...,1]-128)); tela=(ch_>62)|((hue<38)&(ch_>45)&(L_[...,0]<140)); seam=np.array([P(v) for v in se]); ys=np.interp(xx[0],seam[:,0],seam[:,1]) if 0 else None
    bajo=np.zeros((H,W),np.uint8); cv2.fillPoly(bajo,[np.round(np.array([P(v) for v in [(cu[0][0]-140,cu[0][1]-2)]+list(se)+[(se[-1][0]+140,se[-1][1]-2),(se[-1][0]+140,im.shape[0]),(cu[0][0]-140,im.shape[0])]])*8).astype(np.int32)],255,cv2.LINE_AA,3)
    dm=nd.distance_transform_edt(np.pad(m,((0,40),(0,0)),mode='edge'))[:H]; dm=np.minimum(dm,nd.distance_transform_edt(m|(yy>ch[1]+D*k*1.0))) ; cam=(bajo>127)&~col_&m; viv=col_&m; low=cam|viv
    tinta=np.clip(1-(dm-3.2*k)/1.4,0,1)*low*((x0+xx/k>(829 if id!='a' else 0))&(x0+xx/k<(1041 if id!='a' else 9999)))
    li=np.zeros((H,W),np.uint8); g_=max(2,int(round(3.0*k)))
    for lin in (se,CIN[id]): cv2.polylines(li,[esc(lin)],False,255,g_,cv2.LINE_AA,3)
    tinta=np.maximum(tinta,(li/255.)*low); T=A.copy(); T=np.where(low[...,None],200.,T); wc=cv2.GaussianBlur(cam.astype(np.float32),(0,0),.8); wv=cv2.GaussianBlur(viv.astype(np.float32),(0,0),.8); so=np.maximum(1,wc+wv); wc/=so; wv/=so; T=T*(1-tinta[...,None])+np.array([14,12,12.])*tinta[...,None]
    # el 11 lleva el pelo castaño en el juego
    if b=='11':
        pel=(ch_<17)&(L_[...,0]<150)&m&~low&(yy<ch[1]+D*k*.5); oj=(((xx-P(q[0])[0])/(D*k*.30))**2+((yy-P(q[0])[1])/(D*k*.20))**2<1)|(((xx-P(q[1])[0])/(D*k*.22))**2+((yy-P(q[1])[1])/(D*k*.20))**2<1); ce=cara&(yy<P(q[0])[1])&(yy>P(q[0])[1]-D*k*.42); l,n=nd.label(pel&~oj); a_=np.bincount(l.ravel(),minlength=n+1); a_[0]=0; pel=(a_[l]>900)&pel&~oj; med=np.median(L_[nd.binary_erosion(pel,iterations=4)],0); B=np.asarray(Image.open(VJ+'q'+id+'.webp').convert('RGBA')).astype(np.float32)[:512]; mv=np.median(labf(B[...,:3])[B[...,3]>200],0); w=cv2.GaussianBlur(pel.astype(np.float32),(0,0),.8)[...,None]; N=L_.copy(); dark=ss(L_[...,0],med[0]*.35,med[0]*.8); N[...,0]=np.where(L_[...,0]>med[0]*.6,mv[0]+(L_[...,0]-med[0])*1.35,L_[...,0]); N[...,1:]=128+(mv[1:]-128)*dark[...,None]; T=T*(1-w)+rgbf(N)*w
    # encuadre: del pelo al escote
    hy=np.where((m&(yy<ch[1])).any(1))[0]; hx=np.where((m&(yy<ch[1])).any(0))[0]; top=hy.min(); hx=np.where((m&(yy<ch[1])).sum(0)>4)[0]; bot=ch[1]+D*k*(.86 if id=='n' else .97); S=bot-top+12; cola=b in('3','10'); cx=(P(q[0])[0]*.5+P(q[5])[0]*.5)+D*k*.02 if cola or b=='8' else (hx.min()+hx.max())/2; S=max(S,min(1.0*(hx.max()-hx.min())+14,S*1.12)); z=360/S; Mt=np.float32([[z,0,-(cx-S/2)*z],[0,z,-(bot-S)*z]]); wa=lambda a,c=0:cv2.warpAffine(a.astype(np.float32),Mt,(360,360),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE if c else cv2.BORDER_CONSTANT)
    T=cerca(T,nd.binary_erosion(m,iterations=2)|(m&low)); a=np.clip(wa(cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)),0,1); T=wa(T,1); wc,wv=wa(wc,1),wa(wv,1)
    e=np.clip(cv2.GaussianBlur(nd.binary_dilation(np.pad(a>.5,8,mode='edge'),structure=disco(6))[8:-8,8:-8].astype(np.float32),(0,0),.8),0,1); o=T*a[...,None]+np.array([239,232,203.])*(1-a[...,None]); al=np.maximum(e,a); wc*=a; wv*=a
    z3=np.zeros((360,360)); R=np.vstack([np.dstack([o,al*255]),np.dstack([np.dstack([wc,wv,z3])*255,np.full((360,360),255)])]); R[:360,:,:3]=np.where(al[...,None]>0,R[:360,:,:3],0)
    # máscaras en gris para que la compresión no las manche
    M2=np.hstack([cv2.resize((wc*255).astype(np.float32),(180,360)),cv2.resize((wv*255).astype(np.float32),(180,360))]); R=np.vstack([np.dstack([o,al*255]),np.dstack([M2,M2,M2,np.full((360,360),255)])])
    Image.fromarray(np.clip(R,0,255).astype(np.uint8)).save(C+'f6/f26'+id+'.webp',quality=90,method=6,exact=True)
    kit=np.array([47,79,66.]); viv_=np.array([239,232,203.]); lum=o.mean(-1,keepdims=True)/200; c=o*(1-wc-wv)[...,None]+np.clip(lum*kit,0,255)*wc[...,None]+np.clip(lum*viv_,0,255)*wv[...,None]; return np.clip(c*al[...,None]+np.array([60,64,58])*(1-al[...,None]),0,255).astype(np.uint8)
if __name__=='__main__':
    for id in IDS: hs.append(cv2.resize(hacer(id),(400,400),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.vstack([np.hstack(hs[i:i+10]) for i in range(0,5,10)])).save(C+'fo.png')
