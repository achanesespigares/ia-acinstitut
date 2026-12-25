// descarta.mjs · Cada detalle descarta: hojas de ejercicios que podría hacerte (capítulo 17) o personas de las que podrías estar hablando (capítulo 20) · libro de IA · AC Institut
// Directiva: {"modo":"hojas"|"gente","empieza":["tema"],"titulo":"…","etiqueta":"…","idea":"…","nota":"…","dice":{…}}
import { esc, md, lee, marco, es, pct, PROY } from "./base.mjs";
import { dado, sortea } from "./motor.mjs";
const CSS = `.de-g{ display:grid; gap:2px; padding:10px 12px; } .de-g i{ aspect-ratio:1; background:#E9E3E1; transition:background .25s; } .de-g i.si{ background:var(--acento); } .de-g i.es{ outline:2.5px solid var(--tinta); outline-offset:0; background:var(--tinta); }
.de-l{ display:grid; grid-template-columns:auto minmax(0,1fr) auto; gap:7px 12px; padding:12px; align-items:center; font-size:15px; } .de-l b{ font:600 13.5px var(--titulo); } .de-r{ display:contents; } @container (max-width:480px){ .de-l{ grid-template-columns:minmax(0,1fr); } .de-r{ display:grid; grid-template-columns:minmax(0,1fr) auto; gap:0 12px; align-items:center; } .de-r .mv-b{ grid-column:2; grid-row:1/3; } } .de-l .mv-b{ min-height:36px; padding:8px 12px; font-size:13px; border-radius:6px; } .de-l em{ font-style:normal; } .de-l s{ color:var(--acento); font-weight:700; }
.de-p{ font:400 16px/1.55 var(--texto); padding:12px 14px; background:var(--tinta); color:#fff; border-radius:14px 14px 4px 14px; overflow-wrap:anywhere; } .de-leg{ font-size:13.5px; color:var(--sub); padding:0 12px 12px; }`;
const HOJAS = [
  { id: "tema", n: "El tema", v: ["ecuaciones", "funciones", "probabilidad", "geometría"], di: v => "de " + v },
  { id: "nivel", n: "El curso", v: ["4.º de ESO", "3.º de ESO", "1.º de Bachillerato", "2.º de Bachillerato"], di: v => "para " + v },
  { id: "cuantos", n: "Cuántos", v: ["10 ejercicios", "5 ejercicios", "20 ejercicios"], di: v => ", con " + v },
  { id: "tipo", n: "De qué tipo", v: ["cálculo directo", "problemas con texto", "tipo test", "para completar"], di: v => ", " + (v === "problemas con texto" ? "que sean " + v : v === "cálculo directo" ? "de " + v : v) },
  { id: "sol", n: "Soluciones", v: ["sin soluciones", "con soluciones al final"], di: v => " y " + v } ];
const GENTE = [
  { id: "curso", n: "El curso", v: ["1.º de Bachillerato", "1.º de ESO", "2.º de ESO", "3.º de ESO", "4.º de ESO", "2.º de Bachillerato"], w: [15, 19, 18, 18, 17, 13], di: v => "Está en " + v + "." },
  { id: "pueblo", n: "Dónde vive", v: ["un pueblo de al lado", "la ciudad", "otro pueblo", "una urbanización"], w: [12, 66, 13, 9], di: v => "Vive en " + v + "." },
  { id: "mes", n: "El cumpleaños", v: ["marzo", "enero", "febrero", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"], w: Array(12).fill(1), di: v => "Cumple años en " + v + "." },
  { id: "hace", n: "Lo que hace por la tarde", v: ["remo", "fútbol", "música", "baile", "inglés", "nada fijo"], w: [3, 24, 15, 12, 20, 26], di: v => "Por la tarde hace " + v + "." },
  { id: "casa", n: "Con quién vive", v: ["sus abuelos", "sus padres", "uno de sus padres"], w: [4, 72, 24], di: v => "Vive con " + v + "." } ];
function monta(C, el) {
  const gente = C.modo === "gente", D = gente ? GENTE : HOJAS, dicho = new Set(C.empieza || []); let U = [], yo = 0, azar = dado(5);
  if (gente) { const quiero = D.map(() => 0); for (let i = 0; i < 1000; i++) U.push(D.map(d => { const s = d.w.reduce((a, b) => a + b); return sortea(d.w.map(x => x / s), azar()); })); yo = 617; U[yo] = quiero; }
  else D.forEach(d => { U = U.length ? U.flatMap(u => d.v.map((_, i) => [...u, i])) : d.v.map((_, i) => [i]); });
  const otra = () => { do yo = Math.floor(azar() * U.length); while (U[yo].filter(x => x).length < 4); }; if (!gente) otra();
  const q = marco(el, C, CSS, '<div class="mv-dos"><div class="mv-caja"><div class="mv-barra"><span>' + (gente ? "Lo que cuentas" : "Lo que tú quieres") + '</span><span></span></div><div class="de-l">' + D.map((d, k) => '<div class="de-r"><b>' + esc(d.n) + '</b><span data-v="' + k + '"></span><button type="button" class="mv-b" data-d="' + d.id + '"></button></div>').join("") + '</div></div><div class="mv-caja"><div class="mv-barra vino"><span class="de-n"></span><span class="de-q"></span></div><div class="de-g"></div><p class="de-leg"></p></div></div><p class="de-p" aria-live="polite"></p><p class="mv-narr" aria-live="polite"></p><div class="mv-fila">' + (gente ? "" : '<button type="button" class="mv-b de-o">Querer otra</button>') + '<button type="button" class="mv-b de-t">' + (gente ? "Contarlo todo" : "Decirlo todo") + '</button><button type="button" class="mv-b de-z">Empezar de cero</button>' + PROY + "</div>");
  const G = q(".de-g"), I = []; G.style.gridTemplateColumns = "repeat(" + (gente ? 40 : 24) + ",1fr)"; if (gente) G.style.gap = "1px"; G.innerHTML = "<i></i>".repeat(U.length); I.push(...G.children);
  function ve() {
    const ks = D.map((d, k) => k).filter(k => dicho.has(D[k].id)), queda = U.map((u, i) => ks.every(k => u[k] === U[yo][k]) ? i : -1).filter(i => i >= 0), S = new Set(queda); I.forEach((x, i) => { x.className = i === yo ? "es" : S.has(i) ? "si" : ""; });
    D.forEach((d, k) => { q('[data-v="' + k + '"]').textContent = d.v[U[yo][k]]; const b = q('[data-d="' + d.id + '"]'), si = dicho.has(d.id); b.setAttribute("aria-pressed", String(si)); b.textContent = gente ? (si ? "Contado" : "Contarlo") : si ? "Dicho" : "Decirlo"; });
    q(".de-n").textContent = gente ? "Podría ser cualquiera de estos" : "Hojas que cumplen lo que has dicho"; q(".de-q").textContent = es(queda.length) + " de " + es(U.length); q(".de-leg").textContent = gente ? "Cada cuadro es una persona del instituto. El negro es la que tú conoces." : "Cada cuadro es una hoja distinta. El negro es la que tú quieres.";
    if (gente) { q(".de-p").textContent = "Tengo un caso en clase. " + ks.map(k => D[k].di(D[k].v[U[yo][k]])).join(" "); q(".mv-narr").innerHTML = md(!ks.length ? C.nota : queda.length === 1 ? "**Queda 1.** No has dicho ningún nombre, y cualquiera del instituto sabe quién es." : "Quedan **" + es(queda.length) + "**. " + (queda.length < 6 ? "Quien trabaje allí ya sabe quién es." : queda.length < 40 ? "Es menos que dos clases." : "Todavía es difícil saber quién es.")); return; }
    const da = U[yo].map((v, k) => ks.includes(k) ? v : 0), mal = D.map((d, k) => k).filter(k => da[k] !== U[yo][k]);
    q(".de-p").textContent = "Hazme una hoja de ejercicios" + (ks.length ? ks.map(k => D[k].di(D[k].v[U[yo][k]])).map((t, i) => (/^[,]/.test(t) || (/^ y/.test(t) && ks.length > 1) ? t : " " + t.trim().replace(/^y /, ""))).join("") : "") + ".";
    q(".mv-narr").innerHTML = md((ks.length ? (queda.length === 1 ? "Queda **1**" : "Quedan **" + es(queda.length) + "**") + ". " : C.nota + " ") + (mal.length ? "Lo que no le has dicho lo pone él, y pone lo más corriente: " + mal.map(k => "**" + D[k].v[0] + "**").join(", ") + ". Falla en " + (mal.length === 1 ? "una cosa" : mal.length + " cosas") + "." : queda.length === 1 ? "Es **la tuya**." : "Esta vez, lo que no has dicho coincide con lo corriente. **Has tenido suerte.**"));
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-d]"); if (!b) return; dicho.has(b.dataset.d) ? dicho.delete(b.dataset.d) : dicho.add(b.dataset.d); ve(); });
  q(".de-t").addEventListener("click", () => { D.forEach(d => dicho.add(d.id)); ve(); }); q(".de-z").addEventListener("click", () => { dicho.clear(); ve(); }); q(".de-o")?.addEventListener("click", () => { otra(); ve(); });
  ve();
}
export default { render({ model, el }) { monta(lee(model, ["modo", "empieza"]), el); } };
