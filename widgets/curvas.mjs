// curvas.mjs · Cómo se equivoca un modelo mientras aprende: en lo que lee y en lo que no (capítulo 5 · libro de IA · AC Institut)
// Directiva: {"archivo":"datos/memoria.json","tope":5,"marcas":[0,500,1000,1500],"titulo":"…","etiqueta":"…","idea":"…","nota":"…"}    (el archivo lleva «historia»: [{paso, aprende, guarda}, …])
import { md, lee, trae, carga, marco, es, mando, plano, PROY } from "./base.mjs";
function monta(D, C, el) {
  const H = D.historia, n = H.length - 1, mejor = H.reduce((a, h, i) => h.guarda < H[a].guarda ? i : a, 0); let k = 0, toque = false, tic = 0;
  const q = marco(el, C, "", '<div class="mv-mandos">' + mando("k", "Pasos de entrenamiento", 0, n, 1, 0) + '</div><div class="mv-fila"><button type="button" class="mv-b prim cu-a">Entrenar</button>' + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="mv-caja"><div class="mv-barra"><span>Cuánto se equivoca</span><span>más abajo, mejor</span></div><div class="mv-plano"></div><div class="mv-datos"></div></div>');
  const R = plano(q(".mv-plano"), { alto: 290, x: [0, H[n].paso * 1.01], y: [0, C.tope], ex: C.marcas, ey: Array.from({ length: C.tope + 1 }, (_, i) => i), nx: "Pasos", dice: () => "Dos líneas: el error en lo que lee y en lo que no.", dibuja: ({ x, y, h }) => ["aprende", "guarda"].map((c, i) => '<polyline points="' + H.slice(0, k + 1).map(v => x(v.paso) + "," + y(v[c])).join(" ") + '" fill="none" stroke="' + (i ? "#111" : "#7A1F36") + '" stroke-width="3.5"' + (i ? ' stroke-dasharray="8 5"' : "") + '/><circle cx="' + x(H[k].paso) + '" cy="' + y(H[k][c]) + '" r="6" fill="' + (i ? "#111" : "#7A1F36") + '"/>').join("") });
  function ve() {
    const d = H[k].guarda - H[k].aprende; q('[data-s="k"]').textContent = es(H[k].paso); q('[data-m="k"]').value = k; q(".cu-a").textContent = tic ? "Parar" : k === n ? "Otra vez" : "Entrenar";
    q(".mv-datos").innerHTML = '<span>━ Lo que lee <b class=vino>' + es(H[k].aprende, 2) + "</b></span><span>╍ Lo que no ha leído <b>" + es(H[k].guarda, 2) + "</b></span>";
    q(".mv-narr").innerHTML = md(!toque ? C.nota : k === 0 ? "Sin entrenar, falla igual con todo." : d < .15 ? "Las dos líneas bajan juntas: lo que aprende de una parte **le sirve para la otra**." : mejor < n && k > mejor ? "**Desde el paso " + es(H[mejor].paso) + ", la de trazos sube.** Con lo suyo falla cada vez menos; con lo demás, cada vez más." : "Empiezan a separarse."); R.pinta();
  }
  q("[data-m]").addEventListener("input", e => { clearTimeout(tic); tic = 0; k = +e.target.value; toque = true; ve(); }); q(".cu-a").addEventListener("click", () => { toque = true; if (tic) { clearTimeout(tic); tic = 0; return ve(); } if (k === n) k = 0; const t = () => { if (!el.isConnected) return; k++; tic = k < n ? setTimeout(t, 130) : 0; ve(); }; tic = 1; t(); }); ve();
}
export default { render({ model, el }) { const C = lee(model, ["archivo", "tope", "marcas"]); carga(el, trae(C.archivo), D => monta(D, C, el)); } };
