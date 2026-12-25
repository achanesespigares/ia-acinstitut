// tabla.mjs · Las herramientas de hoy, por familias, con su edad mínima y su fuente (capítulo 23 · libro de IA · AC Institut)
// Los datos están en datos/vivo/herramientas.json. Directiva: {"titulo":"…","etiqueta":"…","idea":"…"}
import { esc, lee, trae, carga, marco, sello, fuente } from "./base.mjs";
const CSS = `.ta-f{ display:grid; grid-template-columns:9.5em minmax(0,1fr) minmax(0,1fr); gap:3px 16px; padding:10px 12px; border-bottom:1px solid var(--fila); font-size:14.5px; } .ta-f b{ font:600 15px/1.3 var(--titulo); } .ta-f small{ display:block; font:400 13px var(--texto); color:var(--sub); } @container (max-width:600px){ .ta-f{ grid-template-columns:minmax(0,1fr); } }`;
function monta(D, C, el) {
  const G = [...new Set(D.herramientas.map(h => h.tipo))];
  marco(el, C, CSS, G.map(g => '<div class="mv-caja"><div class="mv-barra vino"><span>' + esc(g) + "</span></div>" + D.herramientas.filter(h => h.tipo === g).map(h => '<div class="ta-f"><b>' + esc(h.n) + "<small>" + (h.de === h.n ? "" : esc(h.de)) + "</small></b><span>" + esc(h.que) + ".</span><span>" + (h.edad ? esc(h.edad) + " " : "Funciona sin conexión, una vez descargado el modelo. ") + fuente(D.fuentes[h.f]) + (h.f2 ? " y " + fuente(D.fuentes[h.f2]) : "") + "</span></div>").join("") + "</div>").join("") + sello(D.fecha));
}
export default { render({ model, el }) { const C = lee(model, []); carga(el, trae("datos/vivo/herramientas.json"), D => monta(D, C, el)); } };
