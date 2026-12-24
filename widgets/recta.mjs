// recta.mjs · Una regla con dos mandos: cuánto pesa un pingüino según lo que mide su aleta (capítulo 1 · libro de IA · AC Institut)
// Datos: datos/pinguinos.json, 342 pingüinos de la estación Palmer. Las cuentas se hacen aquí.
// Directiva: {"modo":"mano" | "fuera","titulo":"…","etiqueta":"…","idea":"…","nota":"…"}
import { esc, md, lee, trae, carga, marco, es, mando, plano, PROY } from "./base.mjs";
function monta(D, C, el) {
  const P = D.filas.map(f => [f[4], f[5]]), n = P.length, mx = P.reduce((a, p) => a + p[0], 0) / n, my = P.reduce((a, p) => a + p[1], 0) / n;
  const PM = P.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0) / P.reduce((a, p) => a + (p[0] - mx) ** 2, 0), HM = my + PM * (200 - mx), fuera = C.modo === "fuera";
  const q = marco(el, C, "", '<div class="mv-mandos">' + (fuera ? mando("x", "Largo de la aleta", 50, 260, 1, 200) : mando("p", "Gramos por cada milímetro de aleta", 0, 100, 1, 0) + mando("h", "Masa si la aleta mide 200 mm", 3000, 5500, 10, 3500)) + '</div><div class="mv-fila">' + (fuera ? "" : '<button type="button" class="mv-b re-otra">Empezar de nuevo</button>') + PROY + '</div><p class="mv-narr" aria-live="polite"></p><div class="mv-caja"><div class="mv-barra"><span>342 pingüinos</span><span>cada punto, uno</span></div><div class="mv-plano"></div><div class="mv-datos"></div></div>');
  const S = { p: 0, h: 3500, x: 200, mejor: Infinity, tocado: false }, f = x => (fuera ? HM : S.h) + (fuera ? PM : S.p) * (x - 200);
  const R = plano(q(".mv-plano"), { alto: w => w < 480 ? 300 : 360, x: fuera ? [45, 265] : [168, 235], y: fuera ? [-3500, 7500] : [2400, 6600], ex: fuera ? [50, 100, 150, 200, 250] : [170, 180, 190, 200, 210, 220, 230], ey: fuera ? [-2000, 0, 2000, 4000, 6000] : [3000, 4000, 5000, 6000], nx: "Largo de la aleta (mm)", ny: "Masa (g)",
    dice: () => "Pingüinos según su aleta y su masa, y una recta.", dibuja: ({ x, y, X }) => (fuera ? '<rect x="' + x(X[0]) + '" y="0" width="' + (x(172) - x(X[0])) + '" height="400" fill="#F4F4F4"/><rect x="' + x(231) + '" y="0" width="' + (x(X[1]) - x(231)) + '" height="400" fill="#F4F4F4"/>' : P.map(p => '<line x1="' + x(p[0]) + '" x2="' + x(p[0]) + '" y1="' + y(p[1]) + '" y2="' + y(f(p[0])) + '" stroke="#DDB4BF" stroke-width="1"/>').join("")) +
      P.map(p => '<circle cx="' + x(p[0]) + '" cy="' + y(p[1]) + '" r="' + (fuera ? 2 : 3) + '" fill="#111" fill-opacity=".55"/>').join("") + '<line x1="' + x(X[0]) + '" x2="' + x(X[1]) + '" y1="' + y(f(X[0])) + '" y2="' + y(f(X[1])) + '" stroke="#7A1F36" stroke-width="3.5"/>' +
      (fuera ? '<line x1="' + x(S.x) + '" x2="' + x(S.x) + '" y1="' + y(-3500) + '" y2="' + y(f(S.x)) + '" stroke="#7A1F36" stroke-dasharray="4 4"/><circle cx="' + x(S.x) + '" cy="' + y(f(S.x)) + '" r="8" fill="#7A1F36" stroke="#fff" stroke-width="2.5"/>' : "") });
  function ve() {
    let t = C.nota || "";
    if (fuera) {
      q('[data-s="x"]').textContent = S.x + " mm"; const m = f(S.x);
      if (S.tocado) t = m < 0 ? "**Pesaría menos que nada.** La regla no sabe que eso es imposible. Solo multiplica y suma." : S.x < 172 || S.x > 231 ? "En la zona gris no se midió ninguno. La regla contesta igual, **con el mismo aplomo** que en el centro." : "Aquí sí hay pingüinos medidos. La respuesta se parece a lo que hay alrededor.";
      q(".mv-datos").innerHTML = "<span>Aleta de " + S.x + " mm → <b class=vino>" + es(m) + " g</b></span>";
    } else {
      const e = P.reduce((a, p) => a + Math.abs(p[1] - f(p[0])), 0) / n; if (S.tocado) S.mejor = Math.min(S.mejor, e);
      q('[data-s="p"]').textContent = S.p + " g"; q('[data-s="h"]').textContent = es(S.h) + " g";
      if (S.tocado) t = e < 312.9 ? "**Le has ganado por un pelo** a la del capítulo 2, que se ajusta sola y se queda en 313 g. Ella persigue una cuenta un poco distinta." : e < 320 ? "**Muy difícil de mejorar.** La del capítulo 2, que se ajusta sola, se queda en 313 g." : S.p === 0 ? "Con la recta tumbada, la aleta no cuenta: a todos les dice lo mismo. Lo mejor que se consigue así son unos 670 g." : e < 420 ? "Vas muy bien. Prueba a mover un mando y, después, a retocar el otro." : "Cada raya rosa es un error. Busca que se queden cortas **en los dos extremos** a la vez.";
      q(".mv-datos").innerHTML = "<span>Se equivoca, de media, en <b class=vino>" + es(e) + " g</b></span>" + (S.mejor < 1e9 ? "<span>Tu mejor marca: <b>" + es(S.mejor) + " g</b></span>" : "");
    }
    q(".mv-narr").innerHTML = md(t); R.pinta();
  }
  el.querySelectorAll("[data-m]").forEach(i => i.addEventListener("input", () => { S[i.dataset.m] = +i.value; S.tocado = true; ve(); }));
  if (!fuera) q(".re-otra").addEventListener("click", () => { Object.assign(S, { p: 0, h: 3500, mejor: Infinity, tocado: false }); q('[data-m="p"]').value = 0; q('[data-m="h"]').value = 3500; ve(); }); ve();
}
export default { render({ model, el }) { const C = lee(model, ["modo"]); carga(el, trae("datos/pinguinos.json"), D => monta(D, C, el)); } };
