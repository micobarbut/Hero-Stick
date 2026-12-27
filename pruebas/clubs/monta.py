# escudos y estampados -> cab/k<id>e.webp y cab/k<id>t.webp:  python3 monta.py
import json,subprocess,os,sys
from PIL import Image
D='/home/claude/hero-stick/next/cab/'; svg=lambda a,h,b:subprocess.run(['rsvg-convert','-h',str(h),a,'-o',b],check=True)
for i,c in json.load(open('clubs.json')).items():
    p=c['clave']
    if not os.path.exists(p+'/permiso.md'): sys.exit(f'{c["n"]}: falta {p}/permiso.md. Sin permiso del club no se monta')
    if os.path.exists(p+'/escudo.svg'): svg(p+'/escudo.svg',384,'/tmp/esc_.png'); e=Image.open('/tmp/esc_.png').convert('RGBA')
    else:
        e=Image.open(p+'/escudo.png').convert('RGBA')
        if e.height<300: print('AVISO: escudo de solo',e.height,'px; redibujarlo en escudo.svg')
        if e.getchannel('A').getextrema()[0]>250: print('AVISO: el escudo no tiene fondo transparente')
    e=e.crop(e.getbbox()); e.thumbnail((384,384),Image.LANCZOS); e.save(D+f'k{i}e.webp',quality=92,method=6)
    if os.path.exists(p+'/patron.svg'): svg(p+'/patron.svg',1024,'/tmp/pat_.png'); o=Image.open('/tmp/pat_.png').convert('RGBA')   # dibujado: conserva sus colores
    else:   # de foto: una tinta, con el color t de la ficha
        t=Image.open(p+'/patron.png'); h=c['t'].lstrip('#'); o=Image.new('RGBA',t.size,tuple(int(h[j:j+2],16) for j in (0,2,4))+(0,)); o.putalpha(t.getchannel('A'))
    o.save(D+f'k{i}t.webp',quality=70,alpha_quality=60,method=6); print(i,c['n'],'escudo',os.path.getsize(D+f'k{i}e.webp')//1024,'KB · tela',os.path.getsize(D+f'k{i}t.webp')//1024,'KB')
