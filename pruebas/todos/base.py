import sys; sys.path[:0]=['/home/claude/t/cab']; import ninos,m12,mj,ma,mg,cv2,numpy as np
U='/mnt/user-data/uploads/'; IDS=[7,14,4,9,11,107,3,8,10,5]; ED='nmja'
def med(id):   # id '7n' -> medidas en px de la lámina
    e=id[-1]; i=int(id[:-1])
    if e=='n': v=ninos.N[i]; return dict(f=v['f'],F=v['pF'],Q=v['pQ'],S=v['pS'],B=v['B'][:3],cF=v['F'][3],cQ=v['Q'][3],cS=v['S'][3],cB=v['B'][3],k=dict(F=v['F'][2],Q=v['Q'][2],S=v['S'][2],B=v['B'][2]))
    M={'m':m12,'j':mj,'a':ma if i in ma.F_ else mg}[e]; L=M.L[i]; return dict(f=M.F_[i],F=M.F[i],Q=M.Q[i],S=M.S[i],B=M.B[i],cF=L['F'][3],cQ=L['Q'][3],cS=L['S'][3],cB=L['B'][3],k=dict(F=L['F'][2],Q=L['Q'][2],S=L['S'][2],B=L['B'][2]))
def lam(id):
    im=cv2.imread(U+med(id)['f']+'-image.png')
    if id=='7m':   # la lámina trae un mechón de perfil a medio pintar: se rellena y se quita el resto suelto
        Z=8; c=im[5:35,505:560]; B=cv2.resize(c,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); a=lambda P:np.round((np.array(P,float)-[505,5]+.5)*Z).astype(np.int32); bg=im[8,520].tolist(); pe=im[30,523].tolist()
        cv2.fillPoly(B,[a([(534,14),(551,14),(551,27),(546,26.4),(538,25.5),(534,22)])],bg,cv2.LINE_AA); cv2.fillPoly(B,[a([(511,26),(516,22),(523.4,14.8),(531,21),(539,27),(549,27.6),(549,31),(511,31)])],pe,cv2.LINE_AA)
        for L_ in ([(510,26),(516,22),(523.4,14.6),(531,20.6),(538.5,26),(549,27.8)],): cv2.polylines(B,[a(L_)],False,(18,14,16),10,cv2.LINE_AA)
        im[5:35,505:560]=cv2.resize(B,None,fx=1/Z,fy=1/Z,interpolation=cv2.INTER_AREA)
    return im
