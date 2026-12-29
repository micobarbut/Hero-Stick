# cuánto cambia la cabeza en cada paso de 2 grados: python3 saltos.py html salida.json
import re; s=open('/tmp/giro.py').read()
i=s.index("    o=Image.new("); s=s[:i]+"""    import numpy as np,json
    ids=await E_(pg,"[...FIEL_IDS].filter(i=>!/^1[nmja]$/.test(i))"); R={}
    for d in ids[::7]:
      L=[]; 
      for a in range(0,181,2): L.append(np.asarray(Image.open(io.BytesIO(base64.b64decode((await pg.evaluate("a=>window.__cab(...a)",[d,a,0])).split(',')[1]))).convert('RGB')).astype(int))
      D=[float((np.abs(L[k+1]-L[k]).max(-1)>40).sum()) for k in range(len(L)-1)]; m=(np.abs(L[0]-np.array([207,216,211])).max(-1)>40).sum(); R[d]=[x/m for x in D]; json.dump(R,open(sys.argv[3],'w')); print(d,round(max(R[d]),2),flush=True)
    json.dump(R,open(sys.argv[3],'w')); await b.close()
asyncio.run(main())
"""
exec(s)
