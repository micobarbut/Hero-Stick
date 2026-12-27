# copia de trabajo: sin boca abierta (7) y sin barba (23); la barba se pinta después encima de la cara
import cv2,numpy as np,shutil
import med
def tapa(im,P,c,exp=0):
    z=np.zeros(im.shape[:2],np.uint8); S=8; big=np.zeros((im.shape[0]*2,im.shape[1]*2),np.uint8); cv2.fillPoly(big,[np.round(np.array(P)*2).astype(np.int32)],255); z=cv2.resize(big,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA)
    if exp: z=cv2.dilate(z,np.ones((exp,exp),np.uint8))
    x,y=c; col=np.median(im[y-3:y+4,x-3:x+4].reshape(-1,3),0); a=(z/255.)[...,None]; return np.uint8(np.round(im*(1-a)+col*a))
def cejas(e):   # piel por encima de las cejas, sin tocar el ojo
    im=cv2.imread(f'L{e}.png'); o=im.copy(); C=dict(n=((190,190),(935,240)),m=((191,113),(960,215)),k=((192,93),(965,210)),j=((190,84),(960,205)),a=((191,83),(1080,195)))[e]
    for P in med.CEJAS[e]: im=tapa(im,P,C[0] if P[0][0]<600 else C[1])
    z=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(z,[np.round(np.array(med.OJO[e])).astype(np.int32)],255); z=cv2.dilate(z,np.ones((2,2),np.uint8))>0; im[z]=o[z]; return im
for e in 'mkj': cv2.imwrite(f'{e}-image.png',cejas(e))
im=cejas('n'); im=tapa(im,[(950,262),(958,254),(985,257),(1012,266),(1008,285),(990,306),(970,306),(952,285)],(935,270),7); cv2.imwrite('n-image.png',im)
im=cejas('a')
im=tapa(im,[(175,84),(175.5,92),(178.5,101),(183,107.5),(191,114.3),(199,117.3),(207,114.5),(215.5,107),(219.5,100),(221.7,92),(222.3,84),(218,86),(206,91),(199,91.8),(192,91),(180,86)],(190,83))
im=tapa(im,[(507.5,80),(507.5,93),(512.5,102.3),(521,108.7),(530,112),(538,113.5),(540.5,111.5),(540,103),(541,98),(540,95),(541.5,90),(538,88.5),(526,92),(514,90),(513,80)],(522,82))
im=tapa(im,[(1041,185),(1035,215),(1036,250),(1052,266),(1075,281),(1102,296),(1126,306.5),(1147,309.5),(1163,303),(1167.5,288),(1167.5,272),(1172,255),(1174.5,243),(1172,232),(1165,220),(1150,215),(1130,215),(1106,222),(1080,215),(1062,205),(1052,185)],(1080,205)); cv2.imwrite('a-image.png',im)
