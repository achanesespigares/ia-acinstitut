// capa.mjs · Varias neuronas en medio: hacer una curva a base de escalones (capítulo 4 · libro de IA · AC Institut)
// ¿Macho o hembra, sabiendo solo lo que pesa? Datos: datos/pinguinos.json (333 pingüinos con el sexo anotado).
// Directiva: {"modo":"mano" (tres escalones que coloca el lector) | "aprende" (elige cuántas neuronas y aprenden solas), "titulo":"…","etiqueta":"…","idea":"…","nota":"…"}
import { md, lee, trae, carga, marco, es, mando, plano, sigma, PROY } from "./base.mjs";
const TONOS = ["#1E6B52", "#B5651D", "#2F5D8A", "#6B4E9B", "#8A8A2F", "#555"];
export function datos(filas) { const F = filas.filter(f => f[1]); return { m: F.map(f => f[5] / 1000), t: F.map(f => f[1] === "m" ? 1 : 0) }; }
// Una red de una entrada, n neuronas en medio y una salida. Aprende bajando por la cuesta (con Adam, que ajusta el paso de cada peso)
export function red(D, n, semilla) {
  let s = semilla * 7919 + 13; const azar = () => ((s = Math.imul(s ^ s >>> 15, 2246822519) + 0x9E3779B9 | 0, (s ^ s >>> 13) >>> 0) / 4294967296) * 2 - 1;
  const X = D.m.map(v => (v - 4.2) / .8), W = Array.from({ length: 3 * n + 1 }, (_, i) => i < n ? azar() * 6 : i < 2 * n ? azar() * 6 : i < 3 * n ? azar() * 3 : 0), A = W.map(() => 0), B = W.map(() => 0), N = { n, W, pasos: 0 };
  N.capa = v => { const x = (v - 4.2) / .8; return Array.from({ length: n }, (_, k) => sigma(W[k] * x + W[n + k])); };
  N.p = v => sigma(N.capa(v).reduce((a, h, k) => a + h * W[2 * n + k], W[3 * n]));
  N.paso = (veces = 1) => { while (veces--) { const g = W.map(() => 0); X.forEach((x, i) => { let z = W[3 * n]; const h = []; for (let k = 0; k < n; k++) { h[k] = sigma(W[k] * x + W[n + k]); z += h[k] * W[2 * n + k]; } const e = sigma(z) - D.t[i]; g[3 * n] += e; for (let k = 0; k < n; k++) { g[2 * n + k] += e * h[k]; const d = e * W[2 * n + k] * h[k] * (1 - h[k]); g[k] += d * x; g[n + k] += d; } });
    N.pasos++; for (let j = 0; j < W.length; j++) { const q = g[j] / X.length; A[j] = .9 * A[j] + .1 * q; B[j] = .999 * B[j] + .001 * q * q; W[j] -= .05 * (A[j] / (1 - .9 ** N.pasos)) / (Math.sqrt(B[j] / (1 - .999 ** N.pasos)) + 1e-8); } } };
  return N;
}
export const aciertos = (D, p) => D.m.filter((v, i) => (p(v) > .5 ? 1 : 0) === D.t[i]).length;
function monta(F, C, el) {
  const D = datos(F.filas), mano = C.modo === "mano", CESTA = []; for (let a = 2.6; a < 6.35; a += .2) { const I = D.m.map((v, i) => i).filter(i => D.m[i] >= a - 1e-6 && D.m[i] < a + .2 - 1e-6); if (I.length) CESTA.push([a + .1, I.reduce((q, i) => q + D.t[i], 0) / I.length, I.length]); }
  const PUESTOS = [["Sube en", 3.2, 1], ["Baja en", 4.6, -1], ["Vuelve a subir en", 5.6, 1]];
  const q = marco(el, C, ".ca-n .mv-b{ border-radius:6px; font-size:13.5px; } .ca-n{ gap:6px; } .ca-pie{ padding:0 12px 10px; font-size:13.5px; color:var(--banda); }", (mano ? '<div class="mv-fila ca-n" role="group" aria-label="Cuántas neuronas"><span class="mv-cuenta">Neuronas:</span>' + [1, 2, 3].map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + PROY + '</div><div class="mv-mandos">' + PUESTOS.map((p, i) => mando("a" + i, i + 1 + " · " + p[0], 2.8, 6.2, .05, p[1])).join("") + "</div>"
    : '<div class="mv-fila ca-n" role="group" aria-label="Cuántas neuronas en medio"><span class="mv-cuenta">Neuronas en medio:</span>' + [1, 2, 3, 6].map(n => '<button type="button" class="mv-b" data-n="' + n + '">' + n + "</button>").join("") + '</div><div class="mv-fila"><button type="button" class="mv-b prim ca-a">Aprender</button><button type="button" class="mv-b ca-o">Empezar en otro sitio</button>' + PROY + "</div>") +
    '<p class="mv-narr" aria-live="polite"></p><div class="mv-caja"><div class="mv-barra"><span>¿Es macho?</span><span class="ca-ac"></span></div><div class="mv-plano a"></div><p class="ca-pie">Cada círculo junta a los pingüinos de 200 en 200 gramos. Cuanto más grande, más hay.</p></div><div class="mv-caja"><div class="mv-barra vino"><span>Lo que dice cada neurona de en medio</span></div><div class="mv-plano b"></div></div>');
  let n = mano ? 1 : 1, sem = 1, N = null, tic = 0, va = false, toque = false; const a = PUESTOS.map(p => p[1]), quieto = matchMedia("(prefers-reduced-motion:reduce)").matches, TOPE = 4000;
  const capa = v => mano ? a.slice(0, n).map((c, i) => { const s = sigma(9 * (v - c)); return PUESTOS[i][2] > 0 ? s : 1 - s; }) : N.capa(v);
  // A mano: cada escalón suma o resta lo mismo. Subir, +4,5; bajar, −4,5; y se parte de −2,2
  const p = v => mano ? sigma(-2.2 + a.slice(0, n).reduce((q, c, i) => q + PUESTOS[i][2] * 4.4 * sigma(9 * (v - c)), 0)) : N.p(v);
  const curva = (f, x, y) => { let d = ""; for (let v = 2.6; v <= 6.4; v += .02) d += (d ? "L" : "M") + x(v).toFixed(1) + " " + y(f(v)).toFixed(1); return d; };
  const EJ = { x: [2.6, 6.4], y: [-.05, 1.05], ex: [3, 3.5, 4, 4.5, 5, 5.5, 6], fx: v => es(v, v % 1 ? 1 : 0), nx: "Masa (kg)" };
  const R1 = plano(q(".a"), { ...EJ, alto: 280, ey: [0, .25, .5, .75, 1], fy: v => es(v * 100) + " %", ny: "Machos", dice: () => "Porcentaje de machos según la masa, y la curva de la red.", dibuja: ({ x, y, X }) => '<line x1="' + x(X[0]) + '" x2="' + x(X[1]) + '" y1="' + y(.5) + '" y2="' + y(.5) + '" stroke="#9A9A9A" stroke-dasharray="5 5"/>' + CESTA.map(c => '<circle cx="' + x(c[0]) + '" cy="' + y(c[1]) + '" r="' + (2.5 + Math.sqrt(c[2]) * 1.5) + '" fill="#111" fill-opacity=".5"/>').join("") + '<path d="' + curva(p, x, y) + '" fill="none" stroke="#7A1F36" stroke-width="4"/>' });
  const R2 = plano(q(".b"), { ...EJ, alto: 170, ey: [0, 1], fy: v => es(v), dice: () => "Una curva en forma de S por cada neurona.", dibuja: ({ x, y }) => Array.from({ length: n }, (_, k) => '<path d="' + curva(v => capa(v)[k], x, y) + '" fill="none" stroke="' + TONOS[k] + '" stroke-width="3"/>').join("") });
  function ve() {
    const ac = aciertos(D, p); let t = C.nota || "";
    if (mano) { q(".ca-ac").textContent = "acierta " + ac + " de " + D.m.length; PUESTOS.forEach((_, i) => { q('[data-s="a' + i + '"]').textContent = es(a[i], 2) + " kg"; q('[data-m="a' + i + '"]').closest("label").style.opacity = i < n ? 1 : .35; q('[data-m="a' + i + '"]').disabled = i >= n; });
      if (toque) t = n === 1 ? "Un solo escalón. Póngalo donde lo ponga, o falla con los de 4,8 kg o con los de 5,5.".replace("Póngalo donde lo ponga", "Lo pongas donde lo pongas") : ac >= 260 ? "**Muy bien puesto.** Has hecho a mano lo que en el apartado 3 hará la red sola." : n === 2 ? "Sube y baja: ya tienes una loma. Falta volver a subir al final." : "Mueve cada escalón hasta que la curva pase cerca de los círculos grandes."; }
    else { q(".ca-ac").textContent = N.pasos ? "acierta " + ac + " de " + D.m.length : "sin aprender"; if (va) t = "Está moviendo " + (3 * n + 1) + " pesos a la vez, todos cuesta abajo."; else if (N.pasos) t = n === 1 ? "Con una, acierta " + ac + ". Solo puede subir **o** bajar, y una vez." : ac >= 254 ? "**" + ac + " de " + D.m.length + ".** Ha encontrado sola el sube, baja y vuelve a subir. Nadie le ha dicho dónde." : "Acierta " + ac + " y se ha quedado ahí. Ha caído en un hoyo que no es el más hondo. Prueba a **empezar en otro sitio**.";
      q(".ca-a").textContent = va ? "Parar" : "Aprender"; q(".ca-a").disabled = N.pasos >= TOPE; }
    q(".mv-narr").innerHTML = md(t); el.querySelectorAll("[data-n]").forEach(b => b.setAttribute("aria-pressed", String(+b.dataset.n === n))); R1.pinta(); R2.pinta();
  }
  const nace = () => { clearTimeout(tic); va = false; if (!mano) N = red(D, n, sem); };
  el.querySelectorAll("[data-n]").forEach(b => b.addEventListener("click", () => { n = +b.dataset.n; toque = true; nace(); ve(); })); el.querySelectorAll("[data-m]").forEach(i => i.addEventListener("input", () => { a[+i.dataset.m[1]] = +i.value; toque = true; ve(); }));
  if (!mano) { q(".ca-a").addEventListener("click", () => { if (va) { va = false; clearTimeout(tic); return ve(); } if (quieto) { N.paso(TOPE - N.pasos); return ve(); } va = true; const t = () => { if (!el.isConnected || !va) return; N.paso(Math.min(TOPE - N.pasos, 4 + (N.pasos >> 4))); if (N.pasos >= TOPE) va = false; ve(); if (va) tic = setTimeout(t, 60); }; t(); }); q(".ca-o").addEventListener("click", () => { sem++; nace(); ve(); }); }
  nace(); ve();
}
export default { render({ model, el }) { const C = lee(model, ["modo"]); carga(el, trae("datos/pinguinos.json"), D => monta(D, C, el)); } };
