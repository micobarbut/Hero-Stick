# alta de un club:  python3 club.py <clave> "<Nombre>" "<Lugar>" k=#tela t=#dibujo [rib=#ribete num= cer= p= pn= m= mr= esc=]
# en <clave>/ tiene que haber permiso.md, escudo.svg (o .png grande sin fondo) y tela.jpg (foto) o patron.svg (dibujo repetible)
import json,sys,os,subprocess
K,N,L=sys.argv[1:4]; o=dict(a.split('=',1) for a in sys.argv[4:]); C=json.load(open('clubs.json')); i=next((k for k,v in C.items() if v['clave']==K),str(max([99]+[int(k) for k in C])+1))
f=C.get(i,{}); f.update(clave=K,n=N,l=L); f.update({k:(float(v) if k=='esc' else v) for k,v in o.items()})
for a in 'kt':
    if a not in f: sys.exit('falta el color '+a)
for a,b in (('num','t'),('cer','k'),('p','t'),('pn','k'),('m','p')): f.setdefault(a,f[b])
f.setdefault('mr',f['m']); f.setdefault('esc',2); f['esc']=int(f['esc']) if float(f['esc']).is_integer() else f['esc']
if float(f['esc'])!=int(f['esc']): sys.exit('esc tiene que ser entero: si no, el dibujo no casa en la espalda')
C[i]={k:f[k] for k in ('clave','n','l','k','t','num','cer','p','pn','m','mr','esc','rib') if f.get(k)}
if not os.path.exists(K+'/patron.svg') and not os.path.exists(K+'/patron.png'): subprocess.run([sys.executable,'tela.py',K],check=True)
json.dump(C,open('clubs.json','w'),ensure_ascii=False,indent=1); subprocess.run([sys.executable,'monta.py'],check=True); print('club',i,C[i])
