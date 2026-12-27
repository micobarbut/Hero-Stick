import sys; sys.path[:0]=['/home/claude/t/cab']; from reja import *; import ma
reja('R7a.png',150,0,280,150,7,'g_R7aF.png',ma.F[7]); reja('R7a.png',470,0,600,150,7,'g_R7aS.png',ma.S[7]+[ma.NA_[7]]); reja('R7a.png',700,0,830,150,7,'g_R7aB.png',[ma.B[7][:2]]); reja('R7a.png',860,0,1254,440,2,'g_R7aQ.png',ma.Q[7])
a=np.hstack([cv2.imread(f'g_R7a{v}.png') for v in 'FSB']); cv2.imwrite('g1.png',a)
