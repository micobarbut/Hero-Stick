// geometría y motor original, sacados tal cual del juego
import fs from 'fs'; const s=fs.readFileSync(new URL('../next/index.html',import.meta.url),'utf8');
const cut=(a,b)=>{ const i=s.indexOf(a), j=s.indexOf(b,i); if(i<0||j<0) throw a; return s.slice(i,j); };
const src=cut('const W=20, L=22','// ---------- niveles')+'\n'+cut('function stepBall(b,dt,ev){','function predict(')+'\n'+cut('// piezas en metros de pista','function gkIdeal(');
export const G=new Function('ctx','var S=ctx, gkScale=()=>.86*(S.lv.sc||1);'+src+';return {W,L,GX,GY,PW,GD,BR,CB,NET,TUBE,RCO,NP,P1,P2,MAT,rest,rebound,anchoP,fondoR,plantaP,stepBall,gkParts,gkHit,S};')({lv:{sc:1}});
