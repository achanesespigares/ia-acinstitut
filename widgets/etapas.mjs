// etapas.mjs · El mismo modelo, parado en trece momentos del entrenamiento (capítulo 10 · libro de IA · AC Institut)
// Está grabado (modelo/etapas.py): mismo principio y mismo azar en todas las etapas, y a dónde miran tres cabezas del primer bloque.
// Directiva: {"modo":"texto" | "mira","titulo":"…","etiqueta":"…","idea":"…","nota":"…","dice":{"100":"…"}}
import { esc, md, lee, trae, carga, marco, es, mando, plano, pct, PROY } from "./base.mjs";
const CSS = `.et-x{ font:400 15.5px/1.75 var(--mono); padding:12px; min-height:17.5em; white-space:pre-wrap; overflow-wrap:anywhere; } .et-x u{ text-decoration:none; border-bottom:2px solid var(--tinta); } .et-x i{ font-style:normal; background:var(--rosa); color:var(--oscuro); border-radius:3px; } .et-p{ padding:0 12px 10px; font-size:13.5px; color:var(--banda); }
.et-m{ display:grid; grid-template-columns:9.5em minmax(0,1fr) 3.4em; gap:10px; align-items:center; padding:12px; font-size:14px; } .et-m s{ display:block; height:20px; background:var(--acento); min-width:2px; transition:width .5s; } .et-m em{ font:600 15px var(--mono); text-align:right; } @container (max-width:560px){ .et-m{ grid-template-columns:7.6em minmax(0,1fr) 3.2em; } }`;
const MIRA = ["A la de antes", "A dos atrás", "A tres atrás"], UNA = 2.258;                          // UNA: el error de quien solo mira una letra (comprobaciones/parte2.txt)
function monta(D, C, el) {
  const mira = C.modo === "mira", E = D.etapas.filter(e => !mira || e.paso <= 2000), n = E.length - 1; let k = 0, z = 0, toque = false, tic = 0;
  const q = marco(el, C, CSS, '<div class="mv-mandos">' + mando("k", "Pasos de entrenamiento", 0, n, 1, 0) + '</div><div class="mv-fila"><button type="button" class="mv-b prim et-a">Entrenar</button>' + (mira ? "" : '<button type="button" class="mv-b et-o">Otro texto</button>') + PROY + '</div><p class="mv-narr" aria-live="polite"></p>' +
    (mira ? '<div class="mv-caja"><div class="mv-barra vino"><span>Tres cabezas del bloque 1: cuánto miran…</span></div><div class="et-m">' + MIRA.map(t => "<span>" + t + "</span><s></s><em></em>").join("") + '</div></div><div class="mv-caja"><div class="mv-barra"><span>Cuánto se equivoca con lo que no ha leído</span><span>más abajo, mejor</span></div><div class="mv-plano"></div></div>'
      : '<div class="mv-caja"><div class="mv-barra vino"><span>Lo que escribe</span><span class="et-n"></span></div><div class="et-x"></div><p class="et-p">En rosa, las palabras que no salen en el libro.</p><div class="mv-datos"></div></div>'));
  const raya = (E_, x, y, c, g) => '<polyline points="' + E_.map(e => x(e.paso) + "," + y(e.guarda)).join(" ") + '" fill="none" stroke="' + c + '" stroke-width="' + g + '"/>';
  const R = mira && plano(q(".mv-plano"), { alto: 240, x: [-40, E[n].paso * 1.02], y: [0, 5], ex: [0, 500, 1000, 1500, 2000], ey: [0, 1, 2, 3, 4, 5], nx: "Pasos", dice: () => "El error baja de golpe, se queda parado entre los pasos 100 y 300, vuelve a bajar deprisa hasta el 1.000 y después, despacio.",
    dibuja: ({ x, y, X }) => '<line x1="' + x(0) + '" x2="' + x(X[1]) + '" y1="' + y(UNA) + '" y2="' + y(UNA) + '" stroke="#666" stroke-width="1.5" stroke-dasharray="5 4"/><text x="' + (x(X[1]) - 6) + '" y="' + (y(UNA) - 7) + '" text-anchor="end" fill="#333" font-size="12.5">hasta aquí se llega mirando una sola letra</text>' + raya(E, x, y, "#D4D4D4", 3) + raya(E.slice(0, k + 1), x, y, "#7A1F36", 3.5) + '<circle cx="' + x(E[k].paso) + '" cy="' + y(E[k].guarda) + '" r="7" fill="#7A1F36"/>' });
  function ve() {
    const e = E[k], p = Math.exp(-e.guarda); q('[data-s="k"]').textContent = es(e.paso); q('[data-m="k"]').value = k; q(".et-a").textContent = tic ? "Parar" : k === n ? "Otra vez" : "Entrenar"; q(".mv-narr").innerHTML = md(!toque ? C.nota : C.dice[e.paso] || "Paso " + es(e.paso) + ".");
    if (mira) { const s = el.querySelectorAll(".et-m s"), m = el.querySelectorAll(".et-m em"); e.mira.forEach((v, j) => { s[j].style.width = v * 100 + "%"; m[j].textContent = pct(v); }); return R.pinta(); }
    q(".et-n").textContent = "paso " + es(e.paso); q(".et-x").innerHTML = "<u>" + esc(D.principio) + "</u>" + e.textos[z].map(([t, mal]) => mal ? "<i>" + esc(t) + "</i>" : esc(t)).join("");
    q(".mv-datos").innerHTML = '<span>Palabras que existen <b class="vino">' + pct(e.existen) + "</b></span><span>Error <b>" + es(e.guarda, 2) + "</b></span><span>Apuesta por la correcta <b>" + pct(p, p < .1 ? 1 : 0) + "</b></span>";
  }
  const para = () => { clearTimeout(tic); tic = 0; };
  q("[data-m]").addEventListener("input", e => { para(); k = +e.target.value; toque = true; ve(); }); if (!mira) q(".et-o").addEventListener("click", () => { z = (z + 1) % E[0].textos.length; ve(); });
  q(".et-a").addEventListener("click", () => { toque = true; if (tic) { para(); return ve(); } if (k === n) k = 0; const t = () => { if (!el.isConnected) return; k++; tic = k < n ? setTimeout(t, mira ? 1100 : 1900) : 0; ve(); }; tic = 1; t(); }); ve();
}
export default { render({ model, el }) { const C = lee(model, ["modo", "dice"]); C.dice ||= {}; carga(el, trae("datos/etapas.json"), D => monta(D, C, el)); } };
