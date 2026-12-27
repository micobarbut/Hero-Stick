from corta import *
o=[]
for id,v in (('8a','Q'),('8a','F')):
    A,L,m,X,Y,Z,k,q=corta(id,v); print(q['piel'],q['pelo']); p=med(id)[v]
    for P in ([(945,300)] if v=='Q' else [(173,140),(170,145)]): 
        j,i=np.unravel_index(((X-P[0])**2+(Y-P[1])**2).argmin(),X.shape); print(P,L[j,i],np.degrees(np.arctan2(L[j,i,2]-128,L[j,i,1]-128)),q['es_pelo'][j,i],q['pm'][j,i],q['pol'][j,i])
    B=A.copy(); B[q['es_pelo']]=(255,0,0); B[q['pol']]=B[q['pol']]//2+(0,60,0); s=700/B.shape[0]; o+=[cv2.resize(A,None,fx=s,fy=s),cv2.resize(B,None,fx=s,fy=s)]
cv2.imwrite('/tmp/d.png',np.hstack(o))
