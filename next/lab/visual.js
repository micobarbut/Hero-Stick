// Visual Lab de OkHero!: medir, comparar antes/después y ajustar los gráficos en tiempo real. Solo se carga en la prueba (/next/): la beta pública no lo descarga.
// Solo dibuja: no lee ni escribe nada de la física, las reglas ni los controles.
// Fases siguientes: lab.efecto({id, nombre, fase, pon(activo, valor), min, max, paso, valor}) añade su interruptor (y su deslizador) al panel, y entra solo en la comparación A/B.
const CLAVE = 'okhero-visual-lab-12';
const ORIGINAL = { perfil: 'HIGH', auto: false, sombras: true, tinta: true, publico: true, ligera: false, sol: .42, ambiente: .6, ef: {} };   // el juego antes de la mejora (0.3.10)
const NUEVO = { ...ORIGINAL, auto: true, ligera: true, ef: { sombreado: { on: true, v: 1 }, linea: { on: true, v: 1 }, contacto: { on: true, v: 1 }, suave: { on: true, v: 1 }, focos: { on: true, v: 1 }, momento: { on: true, v: 1 }, agarre: { on: true, v: 1 }, aparta: { on: true, v: 1 }, freno: { on: true, v: 1 }, estirada: { on: true, v: 1 }, giro: { on: true, v: 1 }, patin: { on: true, v: 1 }, pala: { on: true, v: 1 }, manos: { on: true, v: 1 }, reflejo: { on: true, v: .5 }, losas: { on: true, v: 1 }, valla: { on: true, v: 1 }, haces: { on: true, v: 1 }, grada: { on: true, v: 1 }, metal: { on: true, v: 1 }, brillo: { on: true, v: 1 }, color: { on: true, v: 1 }, vineta: { on: true, v: 1 }, golpes: { on: true, v: 1 }, marcos: { on: true, v: 1 }, entrada: { on: true, v: 1 }, repe: { on: true, v: 1 }, avance: { on: true, v: 1 } } };   // lo que lleva ahora
const media = a => a.reduce((x, y) => x + y, 0) / (a.length || 1), pct = (a, p) => { const b = [...a].sort((x, y) => x - y); return b[Math.min(b.length - 1, Math.floor(b.length * p))] || 0; };

export function montar(X) {
  const { THREE, renderer, scene, camera, sun, almacen } = X, amb = scene.children.find(o => o.isAmbientLight), copia = o => JSON.parse(JSON.stringify(o));
  let B = copia(NUEVO), puesto = null, vista = 'B', corte = .5, dprPuesto = 0, efectos = [], t0 = 0, dts = [], cpu = [], gpuL = [], graba = null, margen = null, n = 0, info = {}, repite = 1, reanuda = false, hijos = '';
  try { const g = JSON.parse(almacen.getItem(CLAVE)); if (g) B = Object.assign(copia(NUEVO), g); } catch (e) {}
  const PERFILES = X.GRAF.P, perfil = q => q.auto ? X.GRAF.nombre : q.perfil;   // los perfiles son los del juego (GRAF): aquí solo se eligen
  const guarda = () => { try { almacen.setItem(CLAVE, JSON.stringify(B)); } catch (e) {} };
  renderer.info.autoReset = false;

  // ---- qué hay en la escena: se busca cada medio segundo, porque los jugadores se crean en cada jugada
  const tinta = new Set(), gente = new Set(), huecas = new Map();
  function busca() {
    scene.traverse(o => { if (!o.isMesh) return; const m = [].concat(o.material)[0];
      if (m.side === THREE.BackSide && !m.map && o.geometry.type !== 'SphereGeometry') tinta.add(m);
      if (o.geometry.isInstancedBufferGeometry) gente.add(o);
      if (m.colorWrite === false && !huecas.has(o)) huecas.set(o, o.userData.g0 || o.geometry); });
    for (const o of huecas.keys()) { let r = o; while (r.parent) r = r.parent; if (r !== scene) huecas.delete(o); }
  }

  // ---- poner una configuración (A = el juego de hoy, B = la tuya). Devuelve a su sitio todo lo que no toca
  function pon(c, forzar) {
    const pf = perfil(c), Q = PERFILES[pf], k = pf + JSON.stringify(c); X.GRAF.lab = pf; if (k === puesto && !forzar) return; puesto = k;
    sun.castShadow = c.sombras; X.VG.sol = c.sol; X.VG.amb = c.ambiente;
    for (const m of tinta) m.visible = c.tinta;
    for (const o of gente) o.material.visible = c.publico;
    for (const [o, g] of huecas) { if (c.ligera) { if (o.castShadow) o.geometry = o.userData.g1; else o.visible = false; } else { o.geometry = g; if (!o.castShadow) o.visible = true; } }
    for (const e of efectos) e.pon(!!(c.ef[e.id] && c.ef[e.id].on) && Q[e.id] !== 0, c.ef[e.id] ? c.ef[e.id].v : e.valor);
    X.VG.luz();
  }
  // resolución y tamaño de sombra: son del lienzo entero, así que no cambian a mitad de la pantalla partida
  function calidad() {
    X.GRAF.lab = margen ? margen.c.perfil : vista === 'A' ? 'HIGH' : perfil(B); X.GRAF.aplica(); dprPuesto = renderer.getPixelRatio();
  }

  // ---- dibujar: sustituye a renderer.render(scene, camera) en el bucle del juego
  function pinta(t, dt) {
    const h = scene.children, k = h.length + (h.length ? h[h.length - 1].uuid : ''); if (n++ % 30 === 0 || k !== hijos) { hijos = k; busca(); puesto = null; }
    calidad(); renderer.info.reset(); const c0 = performance.now();
    if (margen) { pon(margen.c); for (let i = 0; i < repite; i++) X.POST.pinta(); }
    else if (vista === '2') { const w = innerWidth, el = renderer.domElement, W = el.clientWidth, H = el.clientHeight, x = Math.round(W * corte); renderer.setScissorTest(true);
      renderer.setScissor(0, 0, x, H); pon(ORIGINAL); X.POST.pinta(); renderer.setScissor(x, 0, W - x, H); pon(B); X.POST.pinta(); renderer.setScissorTest(false); }
    else { pon(vista === 'A' ? ORIGINAL : B); X.POST.pinta(); }
    const c1 = performance.now(); info = { ll: renderer.info.render.calls, tri: renderer.info.render.triangles };
    if (t0) { const f = t - t0; if (f < 250) { dts.push(f); cpu.push(c1 - c0); if (dts.length > 120) { dts.shift(); cpu.shift(); } if (graba && !X.enPausa()) anota(f, c1 - c0); } if (margen) prueba(Math.min(f, 1000), c1 - c0); } t0 = t;
    if (n % 20 === 0) refresca();
  }

  // ---- medir en el móvil de verdad
  const aparato = () => { let g = ''; try { const gl = renderer.getContext(), e = gl.getExtension('WEBGL_debug_renderer_info'); g = e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : ''; } catch (e) {} return { navegador: navigator.userAgent, grafica: g, pantalla: innerWidth + 'x' + innerHeight, densidad: devicePixelRatio, webgl2: renderer.capabilities.isWebGL2, webgpu: !!navigator.gpu }; };
  function anota(f, c) { const m = X.mode(), q = graba.m[m] || (graba.m[m] = { f: [], c: [], ll: 0, tri: 0 }); q.f.push(f); q.c.push(c); q.ll = Math.max(q.ll, info.ll); q.tri = Math.max(q.tri, info.tri); graba.t += f; if (graba.t > 30000) { const R = informe(graba.m); graba = null; muestra(R); } }
  const NOM = { menu: 'menú', ready: 'salida', run: 'carrera', duel: 'uno contra uno', play: 'jugada', ended: 'final' };
  const informe = M => { const o = { version: X.version, perfil: perfil(B), automatico: B.auto, cambios: X.GRAF.log, ajustes: copia(B), ...aparato(), resolucion: renderer.domElement.width + 'x' + renderer.domElement.height, partes: {} }; for (const m in M) { const q = M[m]; if (q.f.length > 20) o.partes[NOM[m] || m] = { fotogramas: q.f.length, fps: +(1000 / media(q.f)).toFixed(1), peor5: +(1000 / pct(q.f, .95)).toFixed(1), tirones: q.f.filter(f => f > 34).length, cpuDibujo: +media(q.c).toFixed(1), llamadas: q.ll, triangulos: q.tri }; } return o; };
  // medir a fondo: con la jugada en pausa dibuja la misma escena varias veces por fotograma, para salir del tope de 60, y apaga los efectos de uno en uno. Siempre en HIGH, que es lo que lleva el juego
  const todo = p => ({ ...copia(NUEVO), auto: false, perfil: p || 'HIGH' }), sin = (...L) => { const q = todo(); for (const k of L) q.ef[k].on = false; return q; }, FASE5 = ['reflejo', 'losas', 'valla', 'haces', 'grada', 'metal'];
  const PASOS = () => { const H = X.GRAF.P.HIGH; Object.assign(X.GRAF.P, { r175: { ...H, res: 1.75 }, s1024: { ...H, sombra: 1024 }, refl1: { ...H, refc: 1 }, bordes2: { ...H, ms: 2 } });   // variantes solo para medir
    return [['todo', todo()], ['MEDIUM', todo('MEDIUM')], ['LOW', todo('LOW')], ['MIN', todo('MIN')], ['resolucion 1.75', todo('r175')], ['sombras 1024', todo('s1024')], ['reflejo en cada fotograma', todo('refl1')], ['bordes a la mitad', todo('bordes2')], ['sin reflejo', sin('reflejo')], ['sin sombra difusa', sin('suave')], ['sin posprocesado', sin('brillo', 'color', 'vineta')], ['sin la fase 5', sin(...FASE5)], ['como en la 0.3.10', copia(ORIGINAL)], ['todo otra vez', todo()]]; };
  function mide() { if (margen) return; const P = PASOS(); margen = { P, i: 0, c: P[0][1], f: [], u: [], n: 0, cal: true, r: [], t: 0 }; repite = 1; reanuda = !X.enPausa(); X.pausa(true); puesto = null; abre(); el.scrollTop = 0; aviso(); }
  function aviso() { const r = document.getElementById('vlr'); if (r && margen) r.innerHTML = `<b style="font-size:15px;color:#f3a45e">Midiendo ${margen.i + 1} de ${margen.P.length}. No toques la pantalla.</b>`; }
  function prueba(f, u) { const M = margen; M.t += f; if (++M.n <= 10) return; M.f.push(f); M.u.push(u);
    if (M.cal) { if (M.f.length < 14) return; if (media(M.f) < 32 && repite < 24) { repite = Math.min(24, repite < 4 ? repite + 1 : Math.ceil(repite * 1.35)); M.f = []; M.u = []; M.n = 0; return; } M.cal = false; M.f = []; M.u = []; M.n = 0; return; }   // primero, cuántas veces hay que dibujarla para llenar el fotograma
    if (M.f.length < 40 && !(M.f.length > 12 && M.f.reduce((a, b) => a + b, 0) > 5000)) return;
    M.r.push([M.P[M.i][0], +(media(M.f) / repite).toFixed(2), +(media(M.u) / repite).toFixed(2), info.ll / repite | 0]); M.f = []; M.u = []; M.n = 0;
    if (++M.i < M.P.length) { M.c = M.P[M.i][1]; return aviso(); }
    const t = M.r[0][1], R = { version: X.version, prueba: 'a fondo', perfilDelJuego: X.GRAF.nombre, cambios: X.GRAF.log, parte: NOM[X.mode()] || X.mode(), veces: repite, tope: repite >= 24 && t * 24 < 32, msPorDibujo: Object.fromEntries(M.r.map(r => [r[0], r[1]])), cpuMs: Object.fromEntries(M.r.slice(0, 4).map(r => [r[0], r[2]])), llamadas: Object.fromEntries(M.r.slice(0, 4).map(r => [r[0], r[3]])), fpsPosibles: Math.round(1000 / t), ...aparato(), segundos: Math.round(M.t / 1000) };
    margen = null; repite = 1; puesto = null; muestra(R); }

  // ---- panel
  const css = document.createElement('style'); css.textContent = `#vl{position:fixed;left:8px;right:8px;bottom:8px;max-width:430px;max-height:56vh;overflow:auto;z-index:9999;background:#14211bf2;color:#f4efdc;font:500 13px/1.35 Kanit,system-ui,sans-serif;border-radius:12px;padding:10px 12px;display:none;-webkit-user-select:text;user-select:text}#vl.ver{display:block}#vl h4{margin:10px 0 5px;font:800 13px Kanit,system-ui;color:#f3a45e}#vl .f{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:5px 0}#vl button{font:600 13px Kanit,system-ui;color:#f4efdc;background:#2c4438;border:0;border-radius:8px;padding:9px 11px;min-height:38px}#vl button.on{background:#f3701e;color:#17130e}#vl label{display:grid;grid-template-columns:96px 1fr 42px;gap:8px;align-items:center;width:100%}#vl input[type=range]{width:100%}#vl .n{font-variant-numeric:tabular-nums}#vl textarea{width:100%;height:120px;background:#0d1612;color:#f4efdc;border:0;border-radius:8px;padding:8px;font:12px/1.35 ui-monospace,monospace;box-sizing:border-box}#vlb{position:fixed;right:8px;top:44%;z-index:9998;display:none;font:800 13px Kanit,system-ui;background:#f3701e;color:#17130e;border:0;border-radius:10px;padding:10px 12px}#vlb.ver{display:block}#vlc{position:fixed;top:0;bottom:0;width:3px;background:#f3701e;z-index:9997;display:none;pointer-events:none}#vlc::before{content:"ANTES";position:absolute;right:8px;top:64px;color:#fff;font:800 12px Kanit;text-shadow:0 0 4px #000}#vlc::after{content:"AHORA";position:absolute;left:10px;top:64px;color:#fff;font:800 12px Kanit;text-shadow:0 0 4px #000}`; document.head.append(css);
  const el = document.createElement('div'); el.id = 'vl'; const bt = document.createElement('button'); bt.id = 'vlb'; bt.textContent = 'Lab'; const ln = document.createElement('div'); ln.id = 'vlc'; document.body.append(el, bt, ln);
  const boton = (k, v, txt, on) => `<button data-k="${k}" data-v="${v}" class="${on ? 'on' : ''}" aria-pressed="${!!on}">${txt}</button>`, desliza = (k, txt, v, a, b, s) => `<label><span>${txt}</span><input type="range" data-r="${k}" min="${a}" max="${b}" step="${s}" value="${v}" aria-label="${txt}"><span class="n">${(+v).toFixed(2)}</span></label>`;
  function dibujaPanel() {
    el.innerHTML = `<div class="f" style="justify-content:space-between;margin-top:0"><b style="font-size:15px">Visual Lab</b>${boton('cierra', 1, 'Ocultar')}</div><div class="n" id="vln"></div><div id="vlr"></div>
    <div class="f">${boton('margen', 1, 'Medir a fondo (30 s, solo)')}${boton('graba', 1, 'Grabar 30 s jugando')}</div>
    <h4>Comparar</h4><div class="f">${boton('vista', 'A', 'Antes', vista === 'A')}${boton('vista', '2', 'Pantalla partida', vista === '2')}${boton('vista', 'B', 'Ahora', vista === 'B')}</div>${vista === '2' ? desliza('corte', 'Corte', corte, .1, .9, .01) : ''}
    <h4>Perfil gráfico</h4><div class="f">${Object.keys(PERFILES).filter(p => /^[A-Z]/.test(p)).map(p => boton('perfil', p, p, !B.auto && B.perfil === p)).join('')}${boton('auto', 1, 'Automático' + (B.auto ? ': ' + X.GRAF.nombre : ''), B.auto)}</div>
    <h4>Elementos</h4><div class="f">${boton('sombras', 1, 'Sombras', B.sombras)}${boton('tinta', 1, 'Contornos', B.tinta)}${boton('publico', 1, 'Público', B.publico)}${boton('ligera', 1, 'Quitar cabezas ocultas', B.ligera)}</div>
    ${efectos.length ? '<h4>Efectos nuevos</h4><div class="f">' + efectos.map(e => boton('ef', e.id, e.nombre, B.ef[e.id] && B.ef[e.id].on)).join('') + '</div>' + efectos.filter(e => e.max !== undefined).map(e => desliza('ef:' + e.id, e.nombre, B.ef[e.id] ? B.ef[e.id].v : e.valor, e.min, e.max, e.paso || .01)).join('') : ''}
    <h4>Luz</h4>${desliza('sol', 'Foco', B.sol, 0, 1.2, .01)}${desliza('ambiente', 'Ambiente', B.ambiente, 0, 1.2, .01)}
    <div class="f">${boton('copia0', 1, 'Restablecer')}</div>`; refresca();
  }
  function refresca() { const v = document.getElementById('vln'); if (!v || !el.classList.contains('ver')) return; const f = media(dts); v.textContent = `${f ? (1000 / f).toFixed(0) : '–'} FPS · peor 5 % ${dts.length ? (1000 / pct(dts, .95)).toFixed(0) : '–'} · dibujo ${media(cpu).toFixed(1)} ms · ${info.ll} llamadas · ${Math.round(info.tri / 1000)} mil triángulos · ${renderer.domElement.width}x${renderer.domElement.height}` + (graba ? ` · grabando ${Math.round(graba.t / 1000)} de 30 s` : margen ? ` · x${repite}` : '') + ` · ${X.GRAF.lab}`; }
  function muestra(R) { abre(); const r = document.getElementById('vlr'), t = JSON.stringify(R, null, 1); r.innerHTML = '<b style="color:#f3a45e">Resultado. Cópialo y pégalo en el chat:</b><textarea readonly aria-label="Resultado"></textarea><div class="f"><button data-k="copia" data-v="1">Copiar resultado</button></div>'; r.querySelector('textarea').value = t; el.scrollTop = 0; lab.ultimo = R; }
  const linea = () => { ln.style.display = vista === '2' ? 'block' : 'none'; ln.style.left = 'calc(' + corte * 100 + '% - 1px)'; };
  el.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const { k, v } = b.dataset;
    if (margen) return; if (k === 'cierra') return cierra();
    if (k === 'copia') { const a = el.querySelector('textarea'); a.select(); const ok = () => { b.textContent = 'Copiado'; }; navigator.clipboard ? navigator.clipboard.writeText(a.value).then(ok, () => document.execCommand('copy') && ok()) : document.execCommand('copy') && ok(); return; }
    if (k === 'vista') vista = v; else if (k === 'perfil') { B.perfil = v; B.auto = false; } else if (k === 'auto') B.auto = true; else if (k === 'ef') { const x = efectos.find(q => q.id === v), a = B.ef[v] || (B.ef[v] = { on: false, v: x.valor }); a.on = !a.on; }
    else if (k === 'copia0') { B = copia(NUEVO); vista = 'B'; } else if (k === 'graba') { graba = { t: 0, m: {} }; el.classList.remove('ver'); return; }
    else if (k === 'margen') return mide(); else B[k] = !B[k];
    guarda(); linea(); dibujaPanel(); });
  el.addEventListener('input', e => { const k = e.target.dataset.r; if (!k) return; const v = +e.target.value; e.target.nextElementSibling.textContent = v.toFixed(2); if (k === 'corte') { corte = v; linea(); } else if (k.startsWith('ef:')) { const i = k.slice(3); (B.ef[i] || (B.ef[i] = { on: true, v })).v = v; } else B[k] = v; guarda(); });
  bt.onclick = () => { if (margen) return; el.classList.contains('ver') ? cierra() : abre(); };
  const cierra = () => { el.classList.remove('ver'); if (reanuda) { reanuda = false; X.pausa(false); } };   // la jugada espera en pausa hasta que se cierra el panel
  const abre = () => { bt.classList.add('ver'); el.classList.add('ver'); dibujaPanel(); };
  const lab = { get libre() { return B.auto && vista === 'B' && !margen; }, pinta, abre, efecto(e) { efectos.push(e); puesto = null; }, get config() { return B; }, set config(v) { B = Object.assign(copia(NUEVO), v); puesto = null; }, vista(v) { vista = v; linea(); }, info: () => ({ ...info, dpr: dprPuesto, sombra: sun.shadow.mapSize.x }), graba: () => { graba = { t: 0, m: {} }; }, ultimo: null, mide };
  lab.efecto({ id: 'sombreado', nombre: 'Sombreado por material', fase: 2, valor: 1, min: 0, max: 2, pon(on, v) { X.VG.s.value = on ? 1 : 0; X.VG.f.value = v; } });
  lab.efecto({ id: 'linea', nombre: 'Contorno variable', fase: 2, valor: 1, min: 0, max: 1.6, pon(on, v) { X.VG.l.value = on ? v : 0; } });
  const P = X.VG.p.value;
  lab.efecto({ id: 'contacto', nombre: 'Sombra de contacto', fase: 3, valor: 1, min: 0, max: 1.5, pon(on, v) { X.contacto(on ? v * (X.GRAF.k.contacto || 1) : 0); P.z = on ? v : 0; } });
  lab.efecto({ id: 'suave', nombre: 'Sombra difusa', fase: 3, valor: 1, min: 0, max: 2, pon(on, v) { P.x = on ? v : 0; } });
  lab.efecto({ id: 'focos', nombre: 'Focos en la pista', fase: 3, valor: 1, min: 0, max: 2, pon(on, v) { P.y = on ? v : 0; } });
  lab.efecto({ id: 'momento', nombre: 'Luz del momento', fase: 3, valor: 1, min: 0, max: 1.6, pon(on, v) { X.VG.mom = on ? v : 0; } });
  // escenario
  const E = X.VG.e.value;
  lab.efecto({ id: 'reflejo', nombre: 'Reflejo en la pista', fase: 5, valor: .5, min: 0, max: 1.8, pon(on, v) { E.x = on ? v : 0; } });
  lab.efecto({ id: 'losas', nombre: 'Losas y marcas', fase: 5, valor: 1, min: 0, max: 2, pon(on, v) { E.y = on ? v : 0; } });
  lab.efecto({ id: 'valla', nombre: 'Valla acabada', fase: 5, valor: 1, pon(on) { const v = on ? 1 : 0; if (E.z !== v) { E.z = v; X.VG.valla(); } for (const m of X.VG.zoc) m.visible = on; } });
  lab.efecto({ id: 'haces', nombre: 'Haces de luz', fase: 5, valor: 1, min: 0, max: 2.5, pon(on, v) { X.VG.h.value = on ? v : 0; X.VG.haz.visible = on; } });
  lab.efecto({ id: 'grada', nombre: 'Luz de la grada', fase: 5, valor: 1, min: 0, max: 1.6, pon(on, v) { E.w = on ? v : 0; } });
  lab.efecto({ id: 'metal', nombre: 'Portería de metal', fase: 5, valor: 1, min: 0, max: 1.8, pon(on, v) { X.VG.po.value = on ? v : 0; } });
  // posprocesado
  for (const [id, nombre, max] of [['brillo', 'Resplandor', 2.5], ['color', 'Color según el momento', 2], ['vineta', 'Viñeta', 3]]) lab.efecto({ id, nombre, fase: 6, valor: 1, min: 0, max, pon(on, v) { X.POST.f[id] = on ? v : 0; } });
  // efectos anime
  for (const [id, nombre, max] of [['golpes', 'Impactos y humo'], ['marcos', 'Fotograma de impacto (palo)']]) lab.efecto({ id, nombre, fase: 7, valor: 1, min: 0, max, pon(on, v) { X.VFX.c[id] = on ? (max ? v : 1) : 0; } });
  // cámaras: solo antes de la jugada y después del final. Al volver a encender la entrada, se vuelve a ver en todos los niveles
  for (const [id, nombre] of [['entrada', 'Entrada a pista'], ['repe', 'Repetición de golazos'], ['avance', 'Acercamiento en los finales']]) lab.efecto({ id, nombre, fase: 8, valor: 1, pon(on) { const v = on ? 1 : 0; if (id === 'entrada' && v && !X.DIR.c.entrada) X.DIR.vistas.clear(); X.DIR.c[id] = v; } });
  // movimiento: se nota al jugar. En la pantalla partida las dos mitades llevan el mismo, porque la postura se calcula una vez por fotograma
  for (const [id, nombre] of [['agarre', 'Dos manos en el stick'], ['aparta', 'Stick fuera de la pierna'], ['freno', 'Frenada'], ['estirada', 'Zancada a la bola'], ['giro', 'Giro anticipado'], ['patin', 'Patinaje con impulso'], ['pala', 'Bola en la pala'], ['manos', 'Agarre']]) lab.efecto({ id, nombre, fase: 4, valor: 1, pon(on) { if (X.ANI) X.ANI[id === 'pala' ? 'contacto' : id] = on; } });
  return lab;
}
