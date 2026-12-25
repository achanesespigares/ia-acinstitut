// ciegas.mjs · Dos asistentes, tus tareas, y sin saber cuál es cuál (capítulo 22 · libro de IA · AC Institut)
// Todo se queda en la página: no se guarda ni se envía nada. Directiva: {"nombres":["…","…"],"tareas":[{"p":"la tarea","r":["la del primero","la del segundo"],"dice":"qué tenían","mal":0|1|null}], "nota":"…"}
import { esc, md, lee, marco, es, pct, PROY } from "./base.mjs";
const CSS = `.ci-p{ padding:12px 14px; font:600 16px/1.45 var(--texto); } .ci-r{ padding:12px 14px; white-space:pre-wrap; min-height:7em; overflow-wrap:anywhere; } .ci-d.mv-dos{ align-items:stretch; } .ci-d .mv-caja{ display:flex; flex-direction:column; } .ci-d .ci-r{ flex:1; } .ci-d .mv-b{ margin:0 12px 12px; align-self:flex-start; } .ci-t{ display:grid; } .ci-t > div{ display:grid; gap:3px; padding:9px 12px; border-bottom:1px solid var(--fila); font-size:14.5px; } .ci-t b{ font:600 14px var(--titulo); } .ci-m{ display:flex; height:30px; } .ci-m i{ background:var(--acento); transition:width .3s; } .ci-m i + i{ background:#BDBDBD; } .ci-m i + i + i{ background:var(--tinta); }
.ci-f{ display:grid; gap:10px; } .ci-f label{ display:grid; gap:4px; font:600 13.5px var(--titulo); } .ci-f textarea, .ci-f input{ font:400 15px/1.45 var(--texto); color:var(--tinta); border:1.5px solid var(--filete); border-radius:6px; padding:9px 10px; width:100%; background:#fff; } .ci-f textarea{ min-height:5.4em; resize:vertical; } .ci-f [hidden]{ display:none; }`;
// Si diera igual uno que otro, ¿cada cuánto saldría una diferencia así o mayor, hacia cualquiera de los dos lados?
export function azar(a, b) { const n = a + b, m = Math.max(a, b); if (a === b) return 1; let c = 1, s = 0; for (let k = n; k >= m; k--) { s += c; c = c * k / (n - k + 1); } return Math.min(1, 2 * s / 2 ** n); }
function monta(C, el) {
  let modo = "ej", N = C.nombres, T = C.tareas, i = 0, V = [], lado = [], mias = [], nm = ["", ""];
  const q = marco(el, C, CSS, '<div class="mv-tabs mv-fila" role="group"><button type="button" class="mv-b" data-o="ej">Con el ejemplo</button><button type="button" class="mv-b" data-o="yo">Con mis tareas</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="ci-z"></div>'), Z = q(".ci-z");
  const empieza = () => { i = 0; V = []; lado = T.map(() => Math.random() < .5 ? 1 : 0); vota(); };
  function vota() {
    const t = T[i]; if (!t) return fin(); q(".mv-narr").innerHTML = md(i || modo === "yo" ? "Lee las dos enteras. ¿Con cuál te quedarías?" : C.nota);
    const caja = k => '<div class="mv-caja"><div class="mv-barra"><span>' + (k ? "La otra" : "Una") + '</span></div><div class="ci-r"></div><button type="button" class="mv-b prim" data-v="' + k + '">Me quedo con esta</button></div>';
    Z.innerHTML = '<div class="mv-caja"><div class="mv-barra vino"><span>La tarea</span><span>' + (i + 1) + " de " + T.length + '</span></div><p class="ci-p"></p></div><div class="mv-dos igual ci-d" style="margin:14px 0">' + caja(0) + caja(1) + '</div><div class="mv-fila"><button type="button" class="mv-b" data-v="2">Me dan igual</button></div>';
    Z.querySelector(".ci-p").textContent = t.p; Z.querySelectorAll(".ci-r").forEach((r, k) => { r.textContent = t.r[k ^ lado[i]]; });
  }
  function fin() {
    const a = V.filter(v => v === 0).length, b = V.filter(v => v === 1).length, x = V.length - a - b, p = azar(a, b), g = a > b ? 0 : 1;
    q(".mv-narr").innerHTML = md(a === b ? "**Empate.** Con estas tareas no hay diferencia para ti. Quédate con el más barato, o con el que ya tienes." : "**Gana " + N[g] + ", " + Math.max(a, b) + " a " + Math.min(a, b) + ".** Si los dos fueran iguales, una diferencia así o mayor saldría por suerte **el " + pct(p) + "** de las veces. " + (p > .1 ? "Es mucho. Hacen falta más tareas." : p > .03 ? "No es seguro, pero ya apunta." : "Es poco. Lo normal es que no sea suerte."));
    Z.innerHTML = '<div class="mv-caja"><div class="mv-barra vino"><span></span><span></span></div><div class="ci-m">' + [a, x, b].map(n => '<i style="width:' + n / V.length * 100 + '%"></i>').join("") + '</div><div class="ci-t"></div></div><div class="mv-fila" style="margin-top:14px"><button type="button" class="mv-b ci-o">Otra vez</button></div>';
    const s = Z.querySelectorAll(".mv-barra span"); s[0].textContent = N[0] + ": " + a; s[1].textContent = N[1] + ": " + b + (x ? " · iguales: " + x : "");
    T.forEach((t, k) => { const d = document.createElement("div"); d.innerHTML = "<b>" + esc(t.p) + "</b><span>" + (V[k] === 2 ? "Te dio igual." : "Elegiste <b>" + esc(N[V[k]]) + "</b>.") + (t.dice ? " " + md(t.dice) : "") + "</span>"; Z.querySelector(".ci-t").append(d); });
    Z.querySelector(".ci-o").addEventListener("click", () => modo === "yo" ? pide() : empieza());
  }
  function pide() {
    q(".mv-narr").innerHTML = md("Pon la misma tarea en dos asistentes y pega aquí lo que contestan. Con **diez** ya se ve algo. " + (mias.length ? "**Llevas " + mias.length + ".**" : "No se guarda ni se envía nada: si cierras la página, se pierde."));
    Z.innerHTML = '<div class="ci-f"><div class="mv-dos igual"><label>Un asistente<input data-n="0" maxlength="40" placeholder="Su nombre"></label><label>El otro<input data-n="1" maxlength="40" placeholder="Su nombre"></label></div><label>La tarea<textarea data-c="p"></textarea></label><div class="mv-dos igual"><label>Lo que contesta el primero<textarea data-c="0"></textarea></label><label>Lo que contesta el segundo<textarea data-c="1"></textarea></label></div><div class="mv-fila"><button type="button" class="mv-b ci-a">Añadir</button><button type="button" class="mv-b prim ci-e">Votar a ciegas</button></div></div>';
    const c = k => Z.querySelector('[data-c="' + k + '"]'); Z.querySelectorAll("[data-n]").forEach((x, k) => { x.value = nm[k]; x.addEventListener("input", () => { nm[k] = x.value; }); });
    const mira = () => { Z.querySelector(".ci-a").disabled = !["p", "0", "1"].every(k => c(k).value.trim()); Z.querySelector(".ci-e").disabled = !mias.length; }; Z.oninput = mira; mira();
    Z.querySelector(".ci-a").addEventListener("click", () => { mias.push({ p: c("p").value.trim(), r: [c("0").value.trim(), c("1").value.trim()] }); pide(); Z.querySelector('[data-c="p"]').focus(); });
    Z.querySelector(".ci-e").addEventListener("click", () => { T = mias; N = nm.map((n, k) => n.trim() || ["El primero", "El segundo"][k]); empieza(); });
  }
  const pon = o => { modo = o; Z.oninput = null; el.querySelectorAll("[data-o]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.o === o))); if (o === "ej") { T = C.tareas; N = C.nombres; empieza(); } else pide(); };
  el.addEventListener("click", e => { const o = e.target.closest("[data-o]"), v = e.target.closest("[data-v]"); if (o) pon(o.dataset.o); else if (v) { const k = +v.dataset.v; V.push(k === 2 ? 2 : k ^ lado[i]); i++; vota(); } }); pon("ej");
}
export default { render({ model, el }) { monta(lee(model, ["nombres", "tareas"]), el); } };
