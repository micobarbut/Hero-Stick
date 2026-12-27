import subprocess,sys; from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); AN={'n':'7 años','m':'12 años','j':'16-17 años','a':'25 años'}
for nom,ids in (('chicos',(7,14,4,9,11)),('chicas',(107,3,8,10,5))):
    L=[f'{i}{e}' for i in ids for e in 'nmja']; subprocess.run(['python3','/home/claude/t/todos/cmp.py',','.join(L),'-','/tmp/fi.png']); im=Image.open('/tmp/fi.png'); c=im.resize((im.width//2,im.height//2),Image.LANCZOS); W,H=c.size; h=152; o=Image.new('RGB',(2*(W+130)+20,10*h+50),(28,28,27)); d=ImageDraw.Draw(o)
    for q in range(2):
        x=q*(W+150); d.text((x+130,12),'LÁMINA',font=F,fill=(243,112,30)); d.text((x+130+W//2,12),'JUEGO',font=F,fill=(243,112,30))
    for n,id in enumerate(L):
        q,r=n//10,n%10; x=q*(W+150); o.paste(c.crop((0,n*h,W,n*h+h)),(x+130,50+r*h)); d.text((x+8,50+r*h+40),'7' if id[:-1]=='107' else id[:-1],font=F,fill=(239,232,203)); d.text((x+8,50+r*h+72),AN[id[-1]].replace(' años',''),font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17),fill=(180,176,160)); d.text((x+8,50+r*h+94),'años',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17),fill=(180,176,160))
    o.save(f'/home/claude/t/{nom}-lamina-y-juego.png'); print(o.size)
