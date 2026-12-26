# mide cada nivel y busca el ajuste que lo deja en su sitio de la curva
src=open('/home/claude/t/jt13b.py').read(); i=src.index("exec(s+'''"); exec(src[:i])
exec(s+'''
    await E("()=>{ window.requestAnimationFrame=()=>0; }"); cats=json.loads(sys.argv[1]); N=40
    if len(sys.argv)>2: await E("a=>{ a.forEach((l,c)=>l.forEach((v,n)=>AJ[c][n]=v)); }",json.load(open(sys.argv[2])))
    async def mide(c,n,e):
      await E("([c,n,e])=>{ AJ[c][n]=e; }",[c,n,e]); o=json.loads(await E(BOT,{'sem':11,'n':N,'cats':[c],'lv':[n],'skill':1,'sync':3}))[0]; return o
    for c in cats:
      for n in range(12):
        k=await E("([c,n])=>CAL[c][n]",[c,n]); q0=.88-.02*c; q1=.66-.025*c; OBJ=q0+(q1-q0)*n/11; r=[]
        fijo=k in('F','P') or k.startswith('ch')
        lo=None
        for e in ([1] if fijo else [1,.85,.7,.55]):
          o=await mide(c,n,e); g=o['g']/N; r.append((e,g,o['malos'][:1])); 
          if g>=OBJ-.06: break
        if not fijo and len(r)==1 and g>OBJ+.2:
          for e in [1.12,1.25]:
            o=await mide(c,n,e); g=o['g']/N
            if g<OBJ-.03: break
            r.append((e,g,o['malos'][:1]))
        print(json.dumps(dict(c=c,n=n,k=k,T=round(OBJ,2),r=r)),flush=True)
    print([e for e in errs if 'flatShading' not in e][:5]); await b.close()
asyncio.run(main())
''')
