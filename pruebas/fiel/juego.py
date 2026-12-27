import re
s=open('/home/claude/t/p26/ver2.py').read(); i=s.index("    import base64\n")
s=s[:i]+'''    import base64
    for n,cat in (('a',0),('b',3),('c',5),('d',6),('e',7)):
      await E("(()=>{ curCat=%d; sexo=0; later=true; show('ovHero'); heroUI(); if(demo){scene.remove(demo.root);demo=null;} })()"%cat); await pg.wait_for_timeout(3500); await pg.screenshot(path=f'/tmp/s_{n}.png')
    for n,cat,k,acc in (('f',1,60,''),('g',3,95,''),('h',5,60,"S.shot={tx:GX+.5,th:.7,pw:.5}; kick(shotFrom(S.shot));"),('i',7,60,"S.shot={tx:GX+.5,th:.7,pw:.5}; kick(shotFrom(S.shot));"),('j',7,40,"S.team[0].ko=1; finish(false,'Te roban la bola');")):
      await E("(()=>{ window.requestAnimationFrame=()=>0; document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); curCat=%d; intro(2); $('bPlay').click(); if(TUT) saltaTut(); for(let i=0;i<%d;i++){ update(1/60); sync(1/60); updCam(1/60);} %s for(let i=0;i<150;i++){ update(1/60); sync(1/60); updCam(1/60);} document.querySelectorAll('.ov').forEach(o=>o.classList.remove('show')); renderer.render(scene,camera); draw2d(); })()"%(cat,k if not acc else 30,acc)); await pg.screenshot(path=f'/tmp/s_{n}.png'); print(await E("mode+' '+(S.result?S.result.goal:'')"))
    print(errs[:4]); await b.close()
asyncio.run(main())
'''
open('/home/claude/t/fiel/juego_.py','w').write(s)
