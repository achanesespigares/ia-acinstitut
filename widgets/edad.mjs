// edad.mjs · Qué puede usar alguien de cierta edad, en España (capítulo 24 · libro de IA · AC Institut)
// Junta la ley (desde los 14 años decides sobre tus datos) y las condiciones de cada herramienta. Datos: datos/vivo/herramientas.json. Directiva: {"titulo":"…","etiqueta":"…","idea":"…"}
import { esc, md, lee, trae, carga, marco, sello, fuente, mando, PROY } from "./base.mjs";
const CSS = `.ed-f{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.2fr) auto; gap:3px 14px; align-items:center; padding:9px 12px; border-bottom:1px solid var(--fila); font-size:14.5px; } .ed-f b{ font:600 15px/1.3 var(--titulo); } .ed-f b small{ display:block; font:400 13px var(--texto); color:var(--sub); } .ed-f strong{ font:600 14px/1.3 var(--titulo); padding:6px 9px; border-left:5px solid var(--filete); background:var(--fondo); } .ed-f .e0{ border-color:var(--filete); color:var(--banda); } .ed-f .e1{ border-color:#A65A6C; background:var(--rosa); } .ed-f .e2{ border-color:var(--verde); background:var(--verdef); } .ed-f a{ font-size:13px; } @container (max-width:600px){ .ed-f{ grid-template-columns:minmax(0,1fr) auto; } .ed-f strong{ grid-column:1/-1; order:3; } }`;
export const puede = (h, a) => a < h.desde ? 0 : h.centro || (h.permiso && a < h.permiso) ? 1 : 2;
function monta(D, C, el) {
  const L = D.herramientas.filter(h => h.desde != null); let a = 12;
  const q = marco(el, C, CSS, '<div class="mv-mandos">' + mando("a", "Edad", 6, 20, 1, a) + '</div><div class="mv-fila">' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="mv-caja"><div class="mv-barra vino"><span class="ed-n"></span><span>en España</span></div><div class="ed-l"></div></div>' + sello(D.fecha));
  function ve() {
    q('[data-s="a"]').textContent = a + " años"; q(".ed-n").textContent = "Con " + a + " años"; const p = L.filter(h => !h.centro && puede(h, a)).length, t = L.filter(h => !h.centro).length;
    q(".ed-l").innerHTML = L.map(h => { const e = puede(h, a); return '<div class="ed-f"><b>' + esc(h.n) + "<small>" + esc(h.tipo) + '</small></b><strong class="e' + e + '">' + (e === 0 ? "No: desde los " + h.desde : e === 2 ? "Sí" : h.centro ? "Si el centro la activa" : "Con permiso de sus padres") + "</strong>" + fuente({ ...D.fuentes[h.f], n: "Fuente" }) + "</div>"; }).join("");
    q(".mv-narr").innerHTML = md((a < D.datos ? "**Sobre sus datos deciden sus padres.** Lo dice la ley, sea cual sea la herramienta. " : a < 18 ? "**Puede dar permiso sobre sus datos.** Cada herramienta, además, pone su edad. " : "**Es mayor de edad.** ") + (p === 0 ? "Con una cuenta personal, ninguna de las " + ["", "", "", "", "cuatro", "cinco", "seis", "siete"][t] + ". Con la del centro, lo que el centro active." : "Con una cuenta personal, " + (p === t ? "todas." : p + " de " + t + ".")));
  }
  el.addEventListener("input", e => { if (e.target.dataset?.m === "a") { a = +e.target.value; ve(); } }); ve();
}
export default { render({ model, el }) { const C = lee(model, []); carga(el, trae("datos/vivo/herramientas.json"), D => monta(D, C, el)); } };
