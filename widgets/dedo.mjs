// dedo.mjs · El juego del dedo: adivinar la letra tapada, tú contra el modelo (capítulo 10 · libro de IA · AC Institut)
// Las líneas son del final del libro, que el modelo no ha leído. Ve lo mismo que tú: lo que hay a la izquierda del dedo.
// Directiva: {"lineas":[["Yo tengo juicio ya, ","libre y claro, sin l"]],"titulo":"…","etiqueta":"…","idea":"…","nota":"…"}
import { trae, reparte } from "./motor.mjs";
import { esc, md, lee, carga, marco, ver, NOMBRE, pct, PROY } from "./base.mjs";
const CSS = `.de-t{ font:500 19px/1.7 var(--mono); padding:14px 12px; min-height:7em; overflow-wrap:anywhere; white-space:pre-wrap; } .de-t span{ color:var(--banda); } .de-t b{ font-weight:600; border-bottom:3px solid var(--filete); } .de-t b.si{ border-color:var(--verde); } .de-t i{ font-style:normal; background:var(--acento); color:#fff; border-radius:4px; padding:1px 7px; } @container (max-width:560px){ .de-t{ font-size:17px; } }
.de-k{ display:grid; grid-template-columns:repeat(auto-fill,minmax(38px,1fr)); gap:6px; } .de-k button{ font:600 17px/1 var(--mono); min-height:42px; padding:0; border:1.5px solid var(--filete); border-radius:6px; background:#fff; color:var(--tinta); cursor:pointer; } .de-k button:hover{ background:var(--suave); } .de-k button:disabled{ opacity:.35; cursor:default; }
.de-m{ display:grid; grid-template-columns:7em minmax(0,1fr) auto; gap:8px 10px; align-items:center; padding:12px; font-size:14px; } .de-m s{ display:block; height:18px; background:var(--acento); transition:width .25s; } .de-m s.g{ background:var(--filete); } .de-m em{ font:600 15px var(--mono); text-align:right; white-space:nowrap; min-width:5.4em; }`;
const base = c => c === "ñ" || c === "Ñ" ? "ñ" : c.toLowerCase().normalize("NFD")[0], TECLAS = [..."abcdefghijklmnñopqrstuvwxyz", " ", ",", "."];
function monta(M, C, el) {
  let v = 0, i = 0, D = [], tuyas = [], suyas = 0, ini, fin; const di = c => NOMBRE[c] || (c === "," ? "la coma" : c === "." ? "el punto" : "la `" + c + "`");
  const q = marco(el, C, CSS, '<div class="mv-fila"><button type="button" class="mv-b de-o">Otra línea</button><button type="button" class="mv-b de-r">No lo sé</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="mv-caja"><div class="mv-barra vino"><span>¿Qué hay debajo del dedo?</span><span class="de-n"></span></div><div class="de-t"></div></div><div class="de-k" role="group" aria-label="Letras">' + TECLAS.map(c => '<button type="button" data-c="' + c + '" aria-label="' + (NOMBRE[c] || c) + '">' + esc(ver(c)) + "</button>").join("") + '</div><div class="mv-caja"><div class="mv-barra"><span>Aciertos</span><span>las mismas letras para los dos</span></div><div class="de-m"></div></div>');
  function pon(n) { v = n; [ini, fin] = C.lineas[v]; i = 0; tuyas = []; suyas = 0; const c = M.cinta(); let p; D = []; for (const x of ini) p = c.lee(M.num[x]); for (const x of fin) { D.push(reparte(p)); p = c.lee(M.num[x]); } }
  const suya = k => M.abc[D[k].indexOf(Math.max(...D[k]))];
  function ve(dice) {
    const n = fin.length, ya = i === n, bien = tuyas.filter(Boolean).length; q(".de-n").textContent = Math.min(i + 1, n) + " de " + n;
    q(".de-t").innerHTML = "<span>" + esc(ini) + "</span>" + [...fin.slice(0, i)].map((c, k) => '<b class="' + (tuyas[k] ? "si" : "") + '">' + esc(c) + "</b>").join("") + (ya ? "" : " <i>?</i>"); el.querySelectorAll("[data-c]").forEach(b => { b.disabled = ya; }); q(".de-r").disabled = ya;
    const w = x => i ? x / i * 100 : 0, f = x => i ? x + " de " + i : "—"; q(".de-m").innerHTML = "<span>Tú</span><s style=\"width:" + w(bien) + '%"></s><em>' + f(bien) + '</em><span>El modelo</span><s class="g" style="width:' + w(suyas) + '%"></s><em>' + f(suyas) + "</em>";
    q(".mv-narr").innerHTML = md(dice + (ya ? " **Fin:** tú, " + bien + "; el modelo, " + suyas + "." : ""));
  }
  function di_(c) {
    if (i >= fin.length) return; const r = fin[i], m = suya(i), ok = c !== null && base(c) === base(r), mok = base(m) === base(r), p = D[i][M.num[r]]; tuyas.push(ok); suyas += mok; i++;
    ve((ok ? "**Sí,** " + di(r) + ". " : "Era " + di(r) + ". ") + (mok ? (ok ? "El modelo también lo tenía: le daba un " : "El modelo lo tenía: le daba un ") + pct(p) + "." : "El modelo apostaba por " + di(m) + "; a la buena le daba un " + pct(p) + "."));
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-c]"); if (b) di_(b.dataset.c); });
  el.addEventListener("keydown", e => { if (e.ctrlKey || e.metaKey || e.altKey || e.key.length !== 1 || (e.key === " " && e.target.closest("button"))) return; const c = base(e.key); if (TECLAS.includes(c)) { e.preventDefault(); di_(c); } });
  q(".de-r").addEventListener("click", () => di_(null)); q(".de-o").addEventListener("click", () => { pon((v + 1) % C.lineas.length); ve("Otra línea, desde el principio."); }); pon(0); ve(C.nota);
}
export default { render({ model, el }) { const C = lee(model, ["lineas"]); carga(el, trae(), M => monta(M, C, el)); } };
