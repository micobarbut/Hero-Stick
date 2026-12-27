import asyncio,os,mimetypes,json
os.environ['PW_EXPERIMENTAL_SERVICE_WORKER_NETWORK_EVENTS']='1'
from playwright.async_api import async_playwright
T='/home/claude/t/'; H={'v':'/tmp/v114/'}; N='/home/claude/hero-stick/'; U='https://micobarbut.github.io/Hero-Stick/'
import http.server,ssl,threading
VIVO=[True]; PED=[]
class M(http.server.BaseHTTPRequestHandler):
  def log_message(s,*a): pass
  def do_GET(s):
    if not VIVO[0]: s.connection.close(); return
    f=s.path.split('?')[0].replace('/Hero-Stick/','',1) or 'index.html'; PED.append(f); q=H['v']+f
    if not os.path.isfile(q): s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); return
    d=open(q,'rb').read()
    if f=='index.html': d=d.replace(b"requestAnimationFrame(loop);\ndocument.querySelectorAll('.yr')",b"requestAnimationFrame(loop); window.__e=x=>eval(x);\ndocument.querySelectorAll('.yr')")
    s.send_response(200); s.send_header('Content-Type',{'js':'application/javascript','json':'application/json','html':'text/html; charset=utf-8','webp':'image/webp','svg':'image/svg+xml','webmanifest':'application/manifest+json'}.get(f.split('.')[-1],'application/octet-stream')); s.send_header('Content-Length',str(len(d))); s.end_headers(); s.wfile.write(d)
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8443),M); cs=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); cs.load_cert_chain('/tmp/c.pem','/tmp/k.pem'); sv.socket=cs.wrap_socket(sv.socket,server_side=True); threading.Thread(target=sv.serve_forever,daemon=True).start()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(proxy={'server':'http://127.0.0.1:9','bypass':'micobarbut.github.io'},args=['--ignore-certificate-errors','--host-resolver-rules=MAP micobarbut.github.io 127.0.0.1:8443','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); cx=await b.new_context(ignore_https_errors=True,viewport={'width':402,'height':800},locale='es-ES'); st={'on':True}; ped=[]; errs=[]; rpc=[]
    async def rt(r):
      u=r.request.url
      if not st['on']: return await r.abort('internetdisconnected')
      if 'three.min.js' in u: return await r.fulfill(path=T+'three.min.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'})
      if u.startswith(U): return await r.continue_()
      if 'supabase' in u:
        d=r.request.post_data or ''; n=u.split('/')[-1]; h={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
        if n=='hs_sync_player' and d:
          q=json.loads(d)['p']; rpc.append((n,sum(q['best']),q['streak'],q.get('t'))); return await r.fulfill(status=200,body=json.dumps({'name':'Prueba','code':'ABCDEF','best':[0]*96,'streak':q['streak']}),content_type='application/json',headers=h)
        return await r.fulfill(status=200,body='null',content_type='application/json',headers=h)
      await r.abort()
    await cx.route('**/*',rt); pg=await cx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    await pg.add_init_script("if(!localStorage.getItem('stickhero-player')){ localStorage.setItem('stickhero-player',JSON.stringify({id:'11111111-1111-4111-8111-111111111111',secret:'22222222-2222-4222-8222-222222222222',name:'Prueba',code:'ABCDEF'})); localStorage.setItem('stickhero-cat-best',JSON.stringify({'0-0':3,'0-11':2,'1-3':1})); localStorage.setItem('stickhero-contra-racha','7'); }")
    E=lambda c:pg.evaluate("c=>window.__e(c)",c)
    ver="JSON.stringify({VER,estrellas:Object.values(best).reduce((a,b)=>a+b,0),racha:bestStreak,FIS:typeof FIS!=='undefined'&&!!FIS,CAI:typeof CAI!=='undefined'&&!!CAI,pop:!!($('nov')&&$('nov').classList.contains('show'))})"
    await pg.goto(U); await pg.wait_for_timeout(20000); print('114:',await E(ver), await pg.evaluate("caches.keys()"),rpc); rpc.clear(); await pg.click('#novOk'); await E("best['0-0']=3;best['0-1']=2;typeof saveBest==='function'&&saveBest()"); await pg.evaluate("localStorage.setItem('stickhero-cat-best',JSON.stringify({'0-0':3,'0-1':2}))")
    H['v']=N; PED.clear(); await pg.reload(); await pg.wait_for_timeout(30000); print('118:',await E(ver),await pg.evaluate("caches.keys()"),'listo',await pg.evaluate("async()=>!!(await caches.match('./listo-118'))"),rpc); print('jolt pedido',[x for x in PED if 'jolt' in x])
    PED.clear(); await pg.reload(); await pg.wait_for_timeout(9000); print('otra vez con red: jolt pedido',[x for x in PED if 'jolt' in x])
    st['on']=False; VIVO[0]=False; await pg.reload(); await pg.wait_for_timeout(16000); print('SIN CONEXIÓN:',await E(ver)); print('caras',await E("JSON.stringify([cabezas.ok,Object.keys(FIEL).length,Object.keys(fiIm).length,CAB_DIR])")); await E("(()=>{ heroId=26; curCat=3; later=true; show('ovHero'); heroUI(); })()"); await pg.wait_for_timeout(5000); await pg.screenshot(path='/tmp/off.png'); print('errores',errs)
asyncio.run(main())
