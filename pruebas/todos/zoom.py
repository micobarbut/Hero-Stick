from corta import *
o=[]
for a in sys.argv[2:]:
    id,v,x,y,r=a.split(','); x,y,r=float(x),float(y),float(r); A,L,m,X,Y,Z,k,q=corta(id,v); T=int(sys.argv[1]); z=A.copy(); z[~m]=(z[~m]*.5+np.array([60,170,60])*.5).astype(np.uint8); M=np.float32([[T/(2*r)/Z,0,-(x-r-X[0,0])*T/(2*r)],[0,T/(2*r)/Z,-(y-r-Y[0,0])*T/(2*r)]]); w=cv2.warpAffine(z,M,(T,T),flags=cv2.INTER_AREA)
    st=max(1,int(r/5)); 
    for g in range(int(x-r)//st*st,int(x+r),st):
        p=int((g-(x-r))*T/(2*r)); cv2.line(w,(p,0),(p,6 if g%(5*st) else 14),(0,255,255),1); (g%(5*st)==0) and cv2.putText(w,str(g),(p-10,26),0,.4,(0,255,255),1)
    for g in range(int(y-r)//st*st,int(y+r),st):
        p=int((g-(y-r))*T/(2*r)); cv2.line(w,(0,p),(6 if g%(5*st) else 14,p),(0,255,255),1); (g%(5*st)==0) and cv2.putText(w,str(g),(16,p+4),0,.4,(0,255,255),1)
    cv2.putText(w,id+v,(T-70,T-8),0,.6,(255,255,255),2); o.append(w)
n=4; o+=[o[0]*0]*(-len(o)%n); cv2.imwrite('/tmp/zo.png',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]))
