// base.mjs · Lo que comparten los visualizadores (libro de IA · AC Institut): el estilo, los textos y los ejes.
// MyST solo copia los visualizadores que se citan en los capítulos: este lo copia .github/workflows/publicar.yml.
export const ESTILOS = `
.mv{ --acento:#7A1F36; --suave:#F6F0EE; --oscuro:#5A1628; --banda:#666; --filete:#9A9A9A; --fila:#D4D4D4; --fondo:#F4F4F4; --sub:#333; --tinta:#111; --verde:#1E6B52; --verdef:#E3F1EB; --rosa:#F1DFE3;
  --titulo:"Montserrat","Helvetica Neue",Arial,sans-serif; --texto:"Arimo","Liberation Sans",Arial,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
  font:400 15px/1.55 var(--texto); color:var(--tinta); background:#fff; display:flex; flex-direction:column; gap:14px; padding:16px; border:1px solid var(--fila); border-radius:10px; margin:1.25rem 0; container-type:inline-size; }
.mv *{ box-sizing:border-box; } .mv p{ margin:0; }
.mv-cab{ display:flex; justify-content:space-between; align-items:baseline; gap:10px; flex-wrap:wrap; } .mv-tit{ font:700 18px/1.2 var(--titulo); } .mv-etq{ font:600 12px/1 var(--titulo); color:var(--acento); border:1.5px solid var(--acento); border-radius:6px; padding:5px 8px; }
.mv-idea{ color:var(--sub); max-width:72ch; } .mv code{ font:500 13.5px var(--mono); background:#fff; padding:0 3px; border-radius:3px; }
.mv-fila{ display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.mv-b{ font:600 14px/1 var(--titulo); color:var(--tinta); background:#fff; border:1px solid var(--tinta); border-radius:999px; padding:10px 15px; min-height:40px; cursor:pointer; } .mv-b:hover{ background:var(--suave); } .mv :focus-visible{ outline:3px solid var(--acento); outline-offset:2px; }
.mv-b.prim{ background:var(--acento); border-color:var(--acento); color:#fff; } .mv-b.prim:hover{ background:var(--oscuro); } .mv-b:disabled{ opacity:.35; cursor:default; } .mv-b[aria-pressed=true]{ background:var(--tinta); color:#fff; } .mv-opc .mv-b, .mv-tabs .mv-b{ border-radius:6px; font-size:13.5px; }
.mv-cuenta{ font:600 13px var(--titulo); color:var(--banda); }
.mv-narr{ padding:10px 12px; background:var(--suave); min-height:4.6em; } @container (max-width:560px){ .mv-narr{ min-height:7.6em; } }
.mv-opc{ display:flex; flex-wrap:wrap; gap:8px; } .mv-opc[hidden]{ display:none; }
.mv-caja{ border:2px solid var(--tinta); background:#fff; min-width:0; } .mv-barra{ background:var(--tinta); color:#fff; padding:7px 12px; font:600 13px/1.25 var(--titulo); display:flex; justify-content:space-between; gap:8px; } .mv-barra.vino{ background:var(--acento); } .mv-barra span:last-child:not(:first-child){ font-weight:500; text-align:right; }
.mv-mandos{ display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:10px 24px; } .mv-mandos label{ display:grid; grid-template-columns:1fr auto; gap:2px 10px; font:600 13.5px/1.3 var(--titulo); } .mv-mandos output{ font:600 14px/1.3 var(--mono); color:var(--acento); } .mv-mandos input[type=range]{ grid-column:1/-1; width:100%; height:32px; margin:0; accent-color:var(--acento); }
.mv-dos{ display:grid; grid-template-columns:minmax(0,1.25fr) minmax(0,1fr); gap:12px; align-items:start; } .mv-dos.igual{ grid-template-columns:minmax(0,1fr) minmax(0,1fr); } @container (max-width:640px){ .mv-dos, .mv-dos.igual{ grid-template-columns:minmax(0,1fr); } }
.mv-plano{ position:relative; width:100%; } .mv-plano svg{ display:block; width:100%; font:400 12.5px var(--texto); } .mv-plano .eje{ fill:var(--banda); } .mv-plano .raya{ stroke:#E6E6E6; stroke-width:1; } .mv-plano .nom{ fill:var(--sub); font-weight:700; }
.mv-datos{ display:flex; flex-wrap:wrap; gap:6px 22px; padding:9px 12px; border-top:1px solid var(--fila); font-size:14px; color:var(--sub); } .mv-datos b{ font:600 16px var(--mono); color:var(--tinta); } .mv-datos b.vino{ color:var(--acento); }
.mv-sello{ font-size:13.5px; color:var(--sub); } .mv-sello b{ color:var(--acento); } .mv a{ color:var(--acento); text-underline-offset:2px; }
.mv:fullscreen{ overflow:auto; margin:0; border-radius:0; font-size:20px; padding:24px 32px; } .mv:fullscreen .mv-tit{ font-size:26px; }
@media (prefers-reduced-motion:reduce){ .mv *{ transition:none !important; animation:none !important; } }
`;
export const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
export const md = t => String(t).split("`").map((s, i) => i % 2 ? "<code>" + esc(s).replace(/\*/g, "&#42;") + "</code>" : esc(s)).join("").replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/\*([^*\s][^*]*)\*/g, "<em>$1</em>");
const DATOS = new Map();
export async function trae(f) { if (!DATOS.has(f)) DATOS.set(f, fetch(new URL("../" + f, import.meta.url)).then(r => { if (!r.ok) throw new Error(f + ": " + r.status); return r.json(); })); try { return await DATOS.get(f); } catch (e) { DATOS.delete(f); throw e; } }
export function lee(model, nombres) { return Object.fromEntries([...nombres, "titulo", "etiqueta", "idea", "nota"].map(n => [n, model.get(n)])); }
export function marco(el, C, css, dentro, botones = "") {
  el.innerHTML = "<style>" + ESTILOS + css + '</style><div class="mv" tabindex="-1"><div class="mv-cab"><span class="mv-tit">' + esc(C.titulo || "") + '</span><span class="mv-etq">' + esc(C.etiqueta || "") + '</span></div><p class="mv-idea">' + md(C.idea || "") + "</p>" + dentro + "</div>";
  const raiz = el.querySelector(".mv"), proy = el.querySelector(".mv-proy");
  if (proy) if (!document.fullscreenEnabled || !raiz.requestFullscreen) proy.remove();
  else proy.addEventListener("click", () => { document.fullscreenElement || (raiz.getRootNode() || {}).fullscreenElement ? document.exitFullscreen() : raiz.requestFullscreen().then(() => raiz.focus()).catch(() => {}); });
  return s => el.querySelector(s);
}
export function carga(el, promesa, monta) { el.textContent = "Cargando el visualizador…"; promesa.then(monta).catch(e => { el.textContent = "No se ha podido cargar el visualizador: " + e.message; }); }
export const es = (x, d = 0) => (Math.abs(x) < .5 * 10 ** -d ? 0 : x).toLocaleString("es-ES", { minimumFractionDigits: d, maximumFractionDigits: d, useGrouping: "always" }).replace("-", "−");
export const sigma = z => 1 / (1 + Math.exp(-z)), acota = (x, a, b) => Math.max(a, Math.min(b, x));
export const PROY = '<button type="button" class="mv-b mv-proy" title="Pantalla completa, para clase">Proyectar</button>';
export const mando = (id, nombre, a, b, paso, v) => '<label>' + esc(nombre) + '<output data-s="' + id + '"></output><input type="range" data-m="' + id + '" min="' + a + '" max="' + b + '" step="' + paso + '" value="' + v + '"></label>';
// Las fechas del cuaderno vivo (parte V): el libro sabe cuántos días tienen sus datos, y lo dice
export const dia = f => new Date(f + "T00:00"), fecha = (d, o = { day: "numeric", month: "long", year: "numeric" }) => (typeof d === "string" ? dia(d) : d).toLocaleDateString("es-ES", o);
export const dias = (f, hoy = new Date()) => Math.round((new Date(hoy.getFullYear(), hoy.getMonth(), hoy.getDate()) - dia(f)) / 864e5);
export const sello = f => { const d = dias(f); return '<p class="mv-sello">Revisado el ' + fecha(f) + (d > 1 ? ", hace " + es(d) + " días" : "") + (d > 45 ? ". <b>Puede haber cambiado: mira la fuente</b>" : "") + ".</p>"; };
export const fuente = f => '<a href="' + esc(f.u) + '" target="_blank" rel="noopener">' + esc(f.n) + "</a>";
// Lo que el modelo no conoce: se le quita la tilde o, si no, se deja fuera. «abc» son las letras que conoce
export const limpia = (abc, t, tope = 90) => { const S = new Set(abc); return [...String(t).normalize("NFC")].map(c => S.has(c) ? c : (c = c.normalize("NFD")[0], S.has(c) ? c : "")).join("").slice(0, tope); };
export const ESPACIO = { " ": "␣", "\n": "¶" }, NOMBRE = { " ": "el espacio", "\n": "el párrafo nuevo" };
export const ver = s => [...s].map(c => ESPACIO[c] || c).join(""), pct = (p, d = 0) => p > 0 && p < .5 * 10 ** (-d - 2) ? "<\u00a0" + es(10 ** -d, d) + "\u00a0%" : es(p * 100, d) + "\u00a0%";
// Unos ejes que se redibujan al ancho que haya. dibuja({ x, y, w, h, X, Y }) devuelve el SVG de dentro; ref.pinta() lo repite
export function plano(caja, { alto = 300, x: X, y: Y, nx, ny, ex, ey, fx = es, fy = es, dibuja, dice }) {
  const M = { i: ny ? 58 : 44, d: 12, a: 12, b: 42 }; let W = 0;
  const pinta = () => {
    W = caja.clientWidth || W || 600; const h = typeof alto === "function" ? alto(W) : alto, x = v => M.i + (v - X[0]) / (X[1] - X[0]) * (W - M.i - M.d), y = v => h - M.b - (v - Y[0]) / (Y[1] - Y[0]) * (h - M.a - M.b);
    const cada = W < 420 && ex.length > 5 ? ex.filter((_, i) => i % 2 === 0) : ex, id = "r" + Math.random().toString(36).slice(2, 8);
    caja.innerHTML = '<svg viewBox="0 0 ' + W + " " + h + '" height="' + h + '" role="img" aria-label="' + esc(dice ? dice() : "") + '"><clipPath id="' + id + '"><rect x="' + M.i + '" y="' + M.a + '" width="' + (W - M.i - M.d) + '" height="' + (h - M.a - M.b) + '"/></clipPath>' +
      ey.map(v => '<line class="raya" x1="' + M.i + '" x2="' + (W - M.d) + '" y1="' + y(v) + '" y2="' + y(v) + '"/><text class="eje" x="' + (M.i - 6) + '" y="' + (y(v) + 4) + '" text-anchor="end">' + fy(v) + "</text>").join("") + cada.map(v => '<text class="eje" x="' + x(v) + '" y="' + (h - M.b + 17) + '" text-anchor="middle">' + fx(v) + "</text>").join("") +
      '<text class="nom" x="' + (M.i + W - M.d) / 2 + '" y="' + (h - 6) + '" text-anchor="middle">' + esc(nx || "") + "</text>" + (ny ? '<text class="nom" transform="translate(13 ' + (M.a + h - M.b) / 2 + ') rotate(-90)" text-anchor="middle">' + esc(ny) + "</text>" : "") +
      '<g clip-path="url(#' + id + ')">' + dibuja({ x, y, w: W, h, X, Y }) + "</g></svg>";
  };
  let ant = 0; new ResizeObserver(() => { if (Math.abs(caja.clientWidth - ant) > 1) { ant = caja.clientWidth; pinta(); } }).observe(caja); return { pinta };
}
