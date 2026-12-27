# deja que el propio juego calcule la malla de partida (rostro)
import asyncio,json
from playwright.async_api import async_playwright
T='/home/claude/t/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); pg=await b.new_page(service_workers='block')
    async def rt(r):
      u=r.request.url
      if 'three.min.js' in u: await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      elif u.endswith('8124/'):
        h=open('/home/claude/hero-stick/index.html',encoding='utf8').read(); a="requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')"; await r.fulfill(body=h.replace(a,"window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')"),content_type='text/html; charset=utf-8')
      elif 'localhost' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.goto('http://localhost:8124/')
    for t in 'AB':
      C=json.load(open(T+f'p26/{t}/cab/cab3d.json')); R=json.load(open('/dev/stdin')) if 0 else {}
      import glob
      for f in glob.glob(T+f'p26/{t}/cab/r26*.json'): R.update(json.load(open(f)))
      r=await pg.evaluate("([C,R])=>window.__e('(([C,R])=>{ const O={}; for(const k in C){ Object.assign(RASGOS,{[k]:R[k]}); O[k]=rostro(C[k].p,k); } return O; })')([C,R])",[C,R])
      json.dump([{},R,C,r],open(T+f'p26/{t}/c4/malla.json','w')); print(t,list(r),len(r['7j']))
    await b.close()
asyncio.run(main())
