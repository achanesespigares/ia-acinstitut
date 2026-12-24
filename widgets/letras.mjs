// letras.mjs · Qué letra cree el modelo que viene después, y cómo se elige (libro de IA · AC Institut · anywidget para MyST / Jupyter Book 2)
// No hay nada grabado: el modelo (datos/modelo, 1,9 MB) piensa aquí, en el navegador. Lo que escribes no sale de tu ordenador.
// Directiva: {"principio":"El caballero entró en la vent","titulo":"…","etiqueta":"…","idea":"…","nota":"lo que se lee al empezar",
//             "azar":false,                        al empezar, gana siempre la más alta (si no, se sortea)
//             "temperatura":1, "quedan":0,         los valores al empezar (quedan 0: entran todas)
//             "controles":["azar","temperatura","quedan","principio"],     qué puede tocar el lector
//             "compara":[0.2,0.8,1.6]}             en vez de todo lo anterior: el mismo principio a tres temperaturas
import { trae, reparte, dado, sortea } from "./motor.mjs";
const ESTILOS = `
.lt{ --acento:#7A1F36; --suave:#F6F0EE; --oscuro:#5A1628; --banda:#666; --filete:#9A9A9A; --fila:#D4D4D4; --fondo:#F4F4F4; --sub:#333; --tinta:#111; --rosa:#DDB4BF;
  --titulo:"Montserrat","Helvetica Neue",Arial,sans-serif; --texto:"Arimo","Liberation Sans",Arial,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  font:400 15px/1.55 var(--texto); color:var(--tinta); background:#fff; display:flex; flex-direction:column; gap:14px; padding:16px; border:1px solid var(--fila); border-radius:10px; margin:1.25rem 0; container-type:inline-size; min-height:200px; }
.lt *{ box-sizing:border-box; } .lt p{ margin:0; }
.lt-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; } .lt-tit{ font:700 18px/1.2 var(--titulo); } .lt-etq{ font:600 12px/1 var(--titulo); color:var(--acento); border:1.5px solid var(--acento); border-radius:6px; padding:5px 8px; }
.lt-idea{ color:var(--sub); max-width:72ch; } .lt code{ font:500 13.5px var(--mono); background:#fff; padding:0 3px; border-radius:3px; white-space:pre-wrap; }
.lt-fila{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.lt-b{ font:600 14px/1 var(--titulo); color:var(--tinta); background:#fff; border:1px solid var(--tinta); border-radius:999px; padding:10px 15px; min-height:40px; cursor:pointer; } .lt-b:hover{ background:var(--suave); } .lt-b:focus-visible, .lt input:focus-visible, .lt-op:focus-visible{ outline:3px solid var(--acento); outline-offset:2px; }
.lt-b.prim{ background:var(--acento); border-color:var(--acento); color:#fff; min-width:112px; } .lt-b.prim:hover{ background:var(--oscuro); } .lt-b:disabled{ opacity:.35; cursor:default; } .lt-b[aria-pressed=true]{ background:var(--tinta); color:#fff; } .lt-fila.modo{ gap:6px; } .lt-fila.modo .lt-b{ border-radius:6px; }
.lt-narr{ padding:10px 12px; background:var(--suave); min-height:4.4em; } @container (max-width:560px){ .lt-narr{ min-height:6em; } }
.lt-mandos{ display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:10px 24px; } .lt-mandos label{ display:grid; grid-template-columns:1fr auto; gap:2px 10px; font:600 13.5px/1.3 var(--titulo); } .lt-mandos output{ font:600 14px/1.3 var(--mono); color:var(--acento); } .lt-mandos input[type=range]{ grid-column:1/-1; width:100%; height:32px; margin:0; accent-color:var(--acento); }
.lt-caja{ border:2px solid var(--tinta); background:#fff; min-width:0; } .lt-barra{ background:var(--tinta); color:#fff; padding:7px 12px; font:600 13px/1.25 var(--titulo); display:flex; justify-content:space-between; gap:8px; } .lt-barra.vino{ background:var(--acento); } .lt-barra span:last-child{ font-weight:500; text-align:right; }
.lt-dos{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:12px; align-items:start; } .lt-tres{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px; align-items:start; } @container (max-width:640px){ .lt-dos, .lt-tres{ grid-template-columns:minmax(0,1fr); } .lt-dos > :last-child{ order:-1; } .lt-dos .lt-tx{ min-height:7.2em; } .lt-tres .lt-tx{ min-height:11em; } }
.lt-tira{ position:relative; margin:30px 12px 4px; height:44px; display:flex; border:2px solid var(--tinta); } .lt-tira > span{ height:100%; min-width:0; overflow:hidden; display:grid; place-items:center; font:600 15px/1 var(--mono); background:var(--fondo); color:var(--tinta); border-right:1px solid #fff; } .lt-tira > span:nth-child(odd){ background:#E9DDE0; } .lt-tira > span.va{ background:var(--acento); color:#fff; }
.lt-aguja{ position:absolute; top:-24px; bottom:-2px; width:3px; margin-left:-1.5px; background:var(--tinta); border:0; } .lt-aguja::before{ content:""; position:absolute; top:0; left:50%; width:14px; height:14px; border-radius:50%; background:var(--tinta); transform:translateX(-50%); } .lt-aguja.cae{ animation:lt-cae .35s ease-in; } @keyframes lt-cae{ from{ transform:translateY(-26px); opacity:0; } }
.lt-lee{ padding:0 12px; font-size:13.5px; color:var(--banda); min-height:1.6em; }
.lt-gr{ display:grid; grid-template-columns:4.6em minmax(0,1fr) 4.2em; gap:5px 10px; align-items:center; padding:10px 12px; } .lt-gr b{ font:600 15px/26px var(--mono); text-align:center; background:var(--fondo); border-radius:4px; } .lt-gr b.pal{ font:600 12.5px/26px var(--titulo); } .lt-gr s{ display:block; height:18px; background:var(--acento); min-width:2px; text-decoration:none; transition:width .25s; } .lt-gr em{ font:500 13.5px var(--mono); text-align:right; } .lt-gr .va{ background:var(--acento); color:#fff; } .lt-gr .no{ opacity:.35; } .lt-gr .otras{ font:400 13px/1.2 var(--texto); background:none; color:var(--sub); } .lt-gr s.otras{ background:var(--filete); }
.lt-op{ font:600 16px/1 var(--mono); min-width:48px; min-height:44px; padding:0 10px; border:2px solid var(--acento); color:var(--acento); background:#fff; border-radius:5px; cursor:pointer; } .lt-op:hover{ background:var(--suave); } .lt-ops{ display:flex; flex-wrap:wrap; gap:8px; padding:14px 12px; }
.lt-tx{ font:400 15px/1.75 var(--mono); padding:12px; white-space:pre-wrap; overflow-wrap:anywhere; min-height:11em; } .lt-tx u{ text-decoration:none; border-bottom:2px solid var(--tinta); } .lt-tx i{ font-style:normal; } .lt-tres .lt-tx{ font-size:14px; line-height:1.65; min-height:14em; }
.lt-tx .cur{ display:inline-block; width:.55em; height:1.1em; background:var(--acento); vertical-align:-.15em; } .lt-ley{ padding:0 12px 10px; font-size:13.5px; color:var(--banda); }
.lt-ini{ display:flex; gap:8px; flex-wrap:wrap; } .lt-ini label{ flex:1 1 230px; font:600 13.5px/1.3 var(--titulo); display:grid; gap:4px; } .lt-ini input{ font:400 16px/1.3 var(--mono); padding:9px 11px; border:1.5px solid var(--tinta); border-radius:6px; width:100%; min-width:0; color:var(--tinta); background:#fff; } .lt-ini .lt-b{ align-self:end; }
.lt:fullscreen{ overflow:auto; margin:0; border-radius:0; font-size:20px; padding:24px 32px; } .lt:fullscreen .lt-tit{ font-size:26px; } .lt:fullscreen .lt-tx{ font-size:21px; } .lt:fullscreen .lt-gr b, .lt:fullscreen .lt-gr em{ font-size:19px; }
@media (prefers-reduced-motion:reduce){ .lt *{ transition:none !important; animation:none !important; } }
`;
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const md = t => String(t).split("`").map((s, i) => i % 2 ? "<code>" + esc(s).replace(/\*/g, "&#42;") + "</code>" : esc(s)).join("").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
const NOM = { " ": "espacio", "\n": "párrafo" }, nom = l => NOM[l] || l, dicho = l => NOM[l] ? (l === " " ? "un espacio" : "un párrafo nuevo") : "«" + l + "»";
const es = (x, d) => x.toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d }), pct = p => p === 0 ? "0 %" : p < .0005 ? "< 0,1 %" : es(p * 100, 1) + " %";
const mejor = p => p.indexOf(Math.max(...p)), PASO = 120;
// Lo que el modelo no conoce: se le quita la tilde o, si no, se deja fuera
const limpia = (M, t) => [...t.normalize("NFC")].map(c => c in M.num ? c : (c = c.normalize("NFD")[0], c in M.num ? c : "")).join("").slice(0, 90);
// Cuanto más dudaba el modelo al elegir esa letra, más oscuro el fondo
const pinta = (l, p) => '<i style="background:color-mix(in srgb,#C98A9B ' + Math.round(Math.max(0, Math.min(1, -Math.log2(Math.max(p, 1e-4)) / 5)) * 100) + '%,#fff)" title="' + esc(nom(l)) + ": " + pct(p) + '">' + esc(l) + "</i>";

function marco(el, C, dentro) {
  el.innerHTML = "<style>" + ESTILOS + '</style><div class="lt" tabindex="-1"><div class="lt-cab"><span class="lt-tit">' + esc(C.titulo || "") + '</span><span class="lt-etq">' + esc(C.etiqueta || "") + '</span></div><p class="lt-idea">' + md(C.idea || "") + "</p>" + dentro + "</div>";
  const raiz = el.querySelector(".lt"), proy = el.querySelector(".lt-proy");
  if (proy) if (!document.fullscreenEnabled || !raiz.requestFullscreen) proy.remove();
  else proy.addEventListener("click", () => { document.fullscreenElement || (raiz.getRootNode() || {}).fullscreenElement ? document.exitFullscreen() : raiz.requestFullscreen().then(() => raiz.focus()).catch(() => {}); });
  return s => el.querySelector(s);
}
const arranca = (M, t) => { const cinta = M.cinta(); let notas; for (const l of t) notas = cinta.lee(M.num[l]); return { cinta, notas }; };
let SEMILLA = 0;

function uno(M, C, el) {
  const puede = new Set(C.controles || []);
  const q = marco(el, C, (puede.has("azar") ? '<div class="lt-fila modo" role="group" aria-label="Cómo se elige"><button type="button" class="lt-b" data-m="0">Gana la más alta</button><button type="button" class="lt-b" data-m="1">Se sortea</button></div>' : "") +
    '<div class="lt-fila"><button type="button" class="lt-b prim lt-sigue"></button><button type="button" class="lt-b lt-muchas">Escribir ' + PASO + '</button><button type="button" class="lt-b lt-cero">Empezar de nuevo</button><button type="button" class="lt-b lt-pred" aria-pressed="false" title="Di tú qué letra viene antes de ver las barras">Predicción</button><button type="button" class="lt-b lt-proy" title="Pantalla completa, para clase">Proyectar</button></div>' +
    '<div class="lt-mandos">' + (puede.has("temperatura") ? '<label><span>Temperatura</span><output class="lt-vt"></output><input type="range" class="lt-t" min="0.1" max="2" step="0.1"></label>' : "") + (puede.has("quedan") ? '<label><span>Letras que entran en la rifa</span><output class="lt-vk"></output><input type="range" class="lt-k" min="1" max="12" step="1"></label>' : "") + "</div>" +
    '<p class="lt-narr" aria-live="polite"></p><div class="lt-dos"><div class="lt-caja"><div class="lt-barra vino"><span>La siguiente letra</span><span class="lt-que"></span></div><div class="lt-lista"></div></div><div class="lt-caja"><div class="lt-barra"><span>Lo que hay escrito</span><span class="lt-cu"></span></div><div class="lt-tx" tabindex="0"></div><p class="lt-ley">Subrayado, tu principio. Cuanto más oscura una letra, más dudaba el modelo.</p></div></div>' +
    (puede.has("principio") ? '<form class="lt-ini"><label>Escribe tú el principio<input type="text" maxlength="90" autocomplete="off" autocapitalize="off" spellcheck="false"></label><button class="lt-b">Usarlo</button></form>' : ""));
  if (!puede.has("temperatura") && !puede.has("quedan")) q(".lt-mandos").remove();
  let ini = limpia(M, C.principio), azar = C.azar !== false, T = C.temperatura || 1, K = C.quedan || 0, pred = false, tapado = false, dicha = null, S, escrito, salida, corre = 0, d;
  const KS = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 40, 0], probs = () => reparte(S.notas, T, K);
  function empieza() { corre++; S = arranca(M, ini); escrito = []; salida = null; dicha = null; tapado = pred; d = dado(SEMILLA++ * 7919 + 4); ve(C.nota && ini === limpia(M, C.principio) && SEMILLA < 99 ? C.nota : ""); }
  const lleno = () => S.cinta.largo >= M.contexto;
  const tramos = p => p.map((x, i) => [x, i]).sort((a, b) => b[0] - a[0]);                       // la tira, de la más alta a la más baja
  function elige(p) { const u = d(), t = tramos(p), i = azar ? t[sortea(t.map(x => x[0]), u)][1] : t[0][1]; return { i, u, p, duda: reparte(S.notas)[i] }; }
  function pon(e) { escrito.push([M.abc[e.i], e.duda]); if (!lleno()) S.notas = S.cinta.lee(e.i); }
  function lista(p, sale) {
    if (tapado) { const seis = p.map((x, i) => [x, i]).sort((a, b) => b[0] - a[0]).slice(0, 6).map(x => x[1]).sort((a, b) => a - b); q(".lt-lista").innerHTML = '<div class="lt-ops">' + seis.map(i => '<button type="button" class="lt-op" data-l="' + i + '">' + esc(nom(M.abc[i])) + "</button>").join("") + "</div>"; return; }
    const orden = p.map((x, i) => [x, i]).sort((a, b) => b[0] - a[0]), n = 8, altas = orden.slice(0, n); if (sale && !altas.some(x => x[1] === sale.i)) altas[n - 1] = [p[sale.i], sale.i];
    const resto = 1 - altas.reduce((a, x) => a + x[0], 0), quedan = p.filter(x => x > 0).length; let tira = "";
    if (azar) { const tr = tramos(p); let suma = 0; tr.slice(0, 14).forEach(([x, i]) => { tira += '<span class="' + (sale && sale.i === i ? "va" : "") + '" style="flex:' + Math.max(x, 1e-5) + ' 1 0">' + (x > .055 ? esc(M.abc[i] === " " ? "␣" : M.abc[i] === "\n" ? "¶" : M.abc[i]) : "") + "</span>"; suma += x; });
      if (suma < .999) tira += '<span style="flex:' + (1 - suma) + ' 1 0"></span>';
      tira = '<div class="lt-tira" role="img" aria-label="La tira de la rifa: cada letra ocupa según su probabilidad">' + tira + (sale ? '<em class="lt-aguja cae" style="left:' + (sale.u * 100).toFixed(2) + '%"></em>' : "") + '</div><p class="lt-lee">' + (sale ? "Ha caído en " + dicho(M.abc[sale.i]) + ", que ocupaba el " + pct(p[sale.i]) + "." : "Cada letra ocupa su probabilidad.") + "</p>"; }
    q(".lt-lista").innerHTML = tira + '<div class="lt-gr">' + altas.map(([x, i]) => { const c = (sale && sale.i === i ? "va" : "") + (x === 0 ? " no" : ""); return '<b class="' + c + (NOM[M.abc[i]] ? " pal" : "") + '">' + esc(nom(M.abc[i])) + '</b><s class="' + (x === 0 ? "no" : "") + '" style="width:' + x * 100 + '%"></s><em>' + pct(x) + "</em>"; }).join("") + (resto > 1e-6 ? '<b class="otras">las otras ' + (quedan - altas.filter(x => x[0] > 0).length) + '</b><s class="otras" style="width:' + resto * 100 + '%"></s><em>' + pct(resto) + "</em>" : "") + "</div>";
  }
  function ve(t, sale) {
    const p = sale ? sale.p : probs(); lista(p, sale);
    q(".lt-tx").innerHTML = "<u>" + esc(ini) + "</u>" + escrito.map(([l, x]) => pinta(l, x)).join("") + '<span class="cur"></span>'; const tx = q(".lt-tx"); tx.scrollTop = tx.scrollHeight;
    q(".lt-cu").textContent = escrito.length ? escrito.length + (escrito.length === 1 ? " letra" : " letras") : "";
    q(".lt-que").textContent = tapado ? "¿cuál crees?" : azar ? "se sortea" : "gana la más alta";
    const b = q(".lt-sigue"); b.textContent = salida ? "Seguir ▶" : azar ? "Sortear" : "Elegir"; b.disabled = tapado || !salida && lleno(); q(".lt-muchas").disabled = lleno();
    if (t !== undefined) q(".lt-narr").innerHTML = md(t || (tapado ? "**Dilo tú.** ¿Qué letra crees que es la más probable? Tócala." : azar ? "Pulsa «Sortear»." : "Pulsa «Elegir»."));
    if (q(".lt-vt")) { q(".lt-vt").textContent = es(T, 1); q(".lt-t").value = T; } if (q(".lt-vk")) { q(".lt-vk").textContent = K ? K === 1 ? "solo 1" : "las " + K + " primeras" : "todas"; q(".lt-k").value = KS.indexOf(K) + 1; }
    el.querySelectorAll("[data-m]").forEach(x => x.setAttribute("aria-pressed", String(+x.dataset.m === +azar)));
  }
  const cuenta = p => { const i = mejor(p), x = p[i]; return "La favorita es " + dicho(M.abc[i]) + ", con el " + pct(x) + ". " + (x > .95 ? "Casi no tiene dudas." : x > .6 ? "Lo tiene bastante claro." : x > .35 ? "Duda." : "Duda mucho: le valen varias."); };
  function avanza() {
    if (salida) { salida = null; tapado = pred; dicha = null; if (lleno()) return ve("Hasta aquí. Este modelo solo puede mirar " + M.contexto + " letras, y ya no caben más."); return ve(tapado ? "" : cuenta(probs())); }
    const e = elige(probs()), fav = mejor(e.p); pon(e); salida = e;
    ve(azar ? "Ha salido " + dicho(M.abc[e.i]) + (e.i === fav ? ", la favorita." : ". No era la favorita: tenía el " + pct(e.p[e.i]) + ", y le ha tocado.") : "Gana " + dicho(M.abc[e.i]) + ", con el " + pct(e.p[e.i]) + ".", e);
  }
  function muchas() {
    const yo = ++corre; salida = null; tapado = false; let n = 0;
    const dale = () => { if (yo !== corre || !el.isConnected) return; for (let i = 0; i < 2 && n < PASO && !lleno(); i++, n++) pon(elige(probs())); const fin = n >= PASO || lleno(); ve(fin ? lleno() ? "Hasta aquí. Este modelo solo puede mirar " + M.contexto + " letras, y ya no caben más." : resumen() : undefined); if (!fin) requestAnimationFrame(dale); };
    dale();
  }
  function resumen() { const t = escrito.map(x => x[0]).join(""), r = t.match(/(.{4,60}?)\1\1/s); return r ? "Da vueltas: repite `" + r[1].trim() + "` una y otra vez." : "Léelo en voz alta. Después pulsa «Empezar de nuevo» y repítelo: " + (azar ? "saldrá otro texto." : "saldrá exactamente el mismo."); }
  q(".lt-sigue").addEventListener("click", () => { corre++; avanza(); }); q(".lt-muchas").addEventListener("click", muchas); q(".lt-cero").addEventListener("click", empieza);
  q(".lt-pred").addEventListener("click", () => { pred = !pred; q(".lt-pred").setAttribute("aria-pressed", String(pred)); corre++; salida = null; tapado = pred && !lleno(); ve(tapado ? "" : cuenta(probs())); });
  q(".lt-lista").addEventListener("click", e => { const b = e.target.closest("[data-l]"); if (!b) return; const p = probs(), i = +b.dataset.l; tapado = false; ve((i === mejor(p) ? "**Justo.** " : "**Casi.** Tu " + dicho(M.abc[i]) + " tenía el " + pct(p[i]) + ". ") + cuenta(p)); q(".lt-sigue").focus(); });
  const toca = () => { salida = null; tapado = false; corre++; ve(cuenta(probs())); };
  if (q(".lt-t")) q(".lt-t").addEventListener("input", e => { T = +e.target.value; toca(); }); if (q(".lt-k")) q(".lt-k").addEventListener("input", e => { K = KS[e.target.value - 1]; toca(); });
  el.querySelectorAll("[data-m]").forEach(b => b.addEventListener("click", () => { azar = b.dataset.m === "1"; toca(); }));
  if (q(".lt-ini")) q(".lt-ini").addEventListener("submit", e => { e.preventDefault(); const t = limpia(M, q(".lt-ini input").value); if (!t) return; ini = t; empieza(); ve(pred ? "" : cuenta(probs())); });
  empieza();
}

function tres(M, C, el) {
  const Ts = C.compara, ini = limpia(M, C.principio), nombre = T => T < .5 ? "Fría" : T <= 1.1 ? "Templada" : "Caliente";
  const q = marco(el, C, '<div class="lt-fila"><button type="button" class="lt-b prim lt-ya">Escribir</button><button type="button" class="lt-b lt-proy" title="Pantalla completa, para clase">Proyectar</button></div><div class="lt-tres">' + Ts.map(T => '<div class="lt-caja"><div class="lt-barra vino"><span>' + nombre(T) + "</span><span>temperatura " + es(T, 1) + '</span></div><div class="lt-tx"></div></div>').join("") + '</div><p class="lt-ley" style="padding:0">Subrayado, el principio, que es el mismo en los tres. Cuanto más oscura una letra, más dudaba el modelo.</p>');
  const cajas = [...el.querySelectorAll(".lt-tx")]; let corre = 0;
  const vacio = () => cajas.forEach(c => c.innerHTML = "<u>" + esc(ini) + '</u><span class="cur"></span>');
  q(".lt-ya").addEventListener("click", () => {
    const yo = ++corre, S = Ts.map(T => ({ T, ...arranca(M, ini), h: "", d: dado(SEMILLA++ * 7919 + 4) })); let n = 0; vacio(); q(".lt-ya").textContent = "Otra vez";
    const dale = () => { if (yo !== corre || !el.isConnected) return; S.forEach((s, i) => { const base = reparte(s.notas), l = sortea(reparte(s.notas, s.T), s.d()); s.h += pinta(M.abc[l], base[l]); s.notas = s.cinta.lee(l); cajas[i].innerHTML = "<u>" + esc(ini) + "</u>" + s.h + '<span class="cur"></span>'; }); if (++n < 170) requestAnimationFrame(dale); };
    dale();
  });
  vacio();
}
function render({ model, el }) {
  const C = Object.fromEntries(["principio", "titulo", "etiqueta", "idea", "nota", "azar", "temperatura", "quedan", "controles", "compara"].map(n => [n, model.get(n)]));
  const va = () => { marco(el, C, '<p class="lt-narr">Trayendo el modelo (1,9 MB). Solo baja una vez…</p>'); trae().then(M => (C.compara ? tres : uno)(M, C, el)).catch(e => { el.querySelector(".lt-narr").textContent = "No se ha podido traer el modelo: " + e.message; }); };
  marco(el, C, '<p class="lt-narr">El modelo aparecerá aquí.</p>');
  if (!("IntersectionObserver" in window)) return va();
  const o = new IntersectionObserver(v => { if (v.some(x => x.isIntersecting)) { o.disconnect(); va(); } }, { rootMargin: "600px" }); o.observe(el.querySelector(".lt")); return () => o.disconnect();
}
export default { render };
