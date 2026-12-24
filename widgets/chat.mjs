// chat.mjs · Preguntar a uno o dos modelos del libro, que contestan aquí mismo (capítulos 12 y 15 · libro de IA · AC Institut)
// Nada está grabado ni sale de tu ordenador. Cada modelo ocupa 1,9 MB y baja la primera vez que se le pregunta.
// Directiva: {"modelos":[{"id":"quijote","nombre":"Antes","T":0.7,"tope":110},{"id":"responde","nombre":"Después"}],
//             "preguntas":["¿Cómo te llamas?"], "plantillas":["¿Cuál es el plural de «»?"], "palabra":"ventana", "seguro":true, "dice":{"¿Cómo te llamas?":"…"}}
import { trae, habla, dado } from "./motor.mjs";
import { esc, md, lee, carga, marco, limpia, pct, PROY } from "./base.mjs";
const CSS = `.ch-q{ font:600 15.5px/1.5 var(--texto); padding:11px 14px; background:var(--tinta); color:#fff; border-radius:14px 14px 4px 14px; align-self:flex-end; max-width:88%; overflow-wrap:anywhere; }
.ch-r{ padding:12px; min-height:7.4em; } .ch-r p{ display:inline-block; font:400 15.5px/1.6 var(--texto); padding:10px 14px; background:var(--suave); border-radius:14px 14px 14px 4px; overflow-wrap:anywhere; } .ch-r p.va::after{ content:""; display:inline-block; width:.5em; height:1em; background:var(--acento); vertical-align:-.12em; margin-left:2px; }
.ch-s{ display:grid; grid-template-columns:auto minmax(0,1fr) 3.6em; gap:10px; align-items:center; font-size:13.5px; color:var(--sub); padding:0 12px 12px; } .ch-s i{ height:10px; background:var(--fondo); display:block; } .ch-s s{ display:block; height:10px; background:var(--acento); min-width:1px; transition:width .3s; } .ch-s em{ font:600 14px var(--mono); text-align:right; }
.ch-i label{ flex:1 1 230px; font:600 13.5px/1.3 var(--titulo); display:grid; gap:4px; } .ch-i input{ font:400 16px/1.3 var(--texto); padding:10px 12px; border:1.5px solid var(--tinta); border-radius:6px; width:100%; min-width:0; color:var(--tinta); background:#fff; } .ch-i .mv-b{ align-self:end; } .ch-i label.w{ flex:0 1 190px; } .ch-i label[hidden]{ display:none; }`;
function monta(C, el) {
  const N = C.modelos, dos = N.length > 1, turno = { n: 0 }; let plantilla = null, toque = false;
  const q = marco(el, C, CSS, '<div class="mv-opc" role="group" aria-label="Preguntas">' + [...C.preguntas.map(x => ["p", x, x]), ...(C.plantillas || []).map(x => ["t", x, x.replace("«»", "«…»")])].map(([k, v, t]) => '<button type="button" class="mv-b" data-' + k + '="' + esc(v) + '">' + esc(t) + "</button>").join("") + '</div><form class="mv-fila ch-i">' + (C.plantillas ? '<label class="w ch-w" hidden>La palabra<input type="text" maxlength="12" autocomplete="off" autocapitalize="off" spellcheck="false" value="' + esc(C.palabra || "ventana") + '"></label>' : "") + '<label class="ch-l">O escribe la tuya<input type="text" maxlength="70" autocomplete="off" spellcheck="false"></label><button class="mv-b prim">Preguntar</button>' + PROY + '</form><p class="mv-narr" aria-live="polite"></p><div class="ch-q" hidden></div><div class="' + (dos ? "mv-dos igual" : "") + '">' +
    N.map((m, i) => '<div class="mv-caja"><div class="mv-barra' + (i === N.length - 1 ? " vino" : "") + '"><span>' + esc(m.nombre) + "</span><span>" + esc(m.pie || "") + '</span></div><div class="ch-r" data-r="' + i + '" aria-live="polite"></div>' + (C.seguro && !m.T ? '<div class="ch-s" data-s="' + i + '"><span>Seguridad</span><i><s style="width:0"></s></i><em>—</em></div>' : "") + "</div>").join("") + "</div>");
  const W = q(".ch-w input"), L = q(".ch-l input");
  function elige(t) { plantilla = t; el.querySelectorAll("[data-t]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.t === t))); if (q(".ch-w")) q(".ch-w").hidden = !t; }
  async function pregunta(t) {
    const yo = ++turno.n, sigue = () => yo === turno.n && el.isConnected; toque = true; q(".ch-q").hidden = false; q(".ch-q").textContent = t; q(".mv-narr").innerHTML = md("Pensando…"); const cajas = N.map((_, i) => q('[data-r="' + i + '"]')); cajas.forEach(c => { c.innerHTML = ""; }); el.querySelectorAll("[data-s] s").forEach(s => { s.style.width = 0; }); el.querySelectorAll("[data-s] em").forEach(s => { s.textContent = "—"; });
    for (let i = 0; i < N.length; i++) {
      let M; try { cajas[i].innerHTML = '<p class="va"></p>'; M = await trae(N[i].id); } catch (e) { cajas[i].textContent = "No se ha podido bajar el modelo."; continue; } if (!sigue()) return;
      const p = limpia(M.abc, t, 80); let r; for await (r of habla(M, "—" + p + "\n—", { T: N[i].T || 0, tope: N[i].tope || 60, azar: dado(N[i].semilla || [...t].reduce((a, c) => a * 31 + c.charCodeAt(0) | 0, 7)), sigue })) cajas[i].innerHTML = '<p class="va">' + esc(r.texto) + "</p>"; if (!sigue()) return;
      cajas[i].innerHTML = "<p>" + esc(r?.texto || "…") + (r?.cortado ? "…" : "") + "</p>"; const s = q('[data-s="' + i + '"]'); if (s && r) { s.querySelector("s").style.width = r.segura * 100 + "%"; s.querySelector("em").textContent = pct(r.segura); }
    }
    q(".mv-narr").innerHTML = md(C.dice?.[t] || C.despues || C.nota);
  }
  el.addEventListener("click", e => { const b = e.target.closest("[data-p],[data-t]"); if (!b || !el.contains(b)) return; if (b.dataset.p) { elige(null); pregunta(b.dataset.p); } else { elige(b.dataset.t); W.focus(); W.select(); } });
  q("form").addEventListener("submit", e => { e.preventDefault(); const mia = L.value.trim(), w = plantilla && W.value.trim().toLowerCase().replace(/[^a-záéíóúüñ]/g, ""); if (mia) { L.value = ""; elige(null); pregunta(mia); } else if (w) pregunta(plantilla.replace("«»", "«" + w + "»")); });
  q(".mv-narr").innerHTML = md(C.nota);
}
export default { render({ model, el }) { const C = lee(model, ["modelos", "preguntas", "plantillas", "palabra", "seguro", "dice", "despues"]); C.modelos ||= [{ id: "responde", nombre: "El modelo" }]; C.preguntas ||= []; monta(C, el); } };
