// motor.mjs · El modelo del libro, funcionando en el navegador (libro de IA · AC Institut)
// Son las mismas cuentas que modelo/entrena.py, letra a letra. No se envía nada a ningún sitio: el modelo baja una vez y piensa aquí.
//   const M = await trae();  const c = M.cinta();  for (const l of "En un lug") notas = c.lee(M.num[l]);
// Para mirarlo por dentro (capítulos 8 y 9):  M.cinta({ mira: true })  deja en c.mirada[bloque][cabeza] cuánto ha mirado a cada letra;
//   M.cinta({ capas: true })  deja en c.dicen lo que diría si parase al entrar o tras cada bloque;
//   M.cinta({ apaga: ["1.6", "mirar2", "pensar4", "lugar"] })  trabaja sin esas piezas (cabeza 6 del bloque 1, mirar del bloque 2…).
// Hay cuatro modelos con las mismas piezas:  trae()  el del Quijote;  trae("responde")  y  trae("prudente"),  los de la parte III;
//   y  trae("lector"),  el que lee notas y pide herramientas (capítulos 18 y 19):  for await (const p of trabaja(M, "¿…?", { B: notas })) …
const AQUI = import.meta.url, PROMESAS = {};
export function trae(nombre = "quijote", base = new URL("../datos/modelo/", AQUI)) {
  return PROMESAS[nombre] ||= (async () => {
    const pide = async (n, q) => { const r = await fetch(new URL(n, base)); if (!r.ok) throw new Error(n + ": " + r.status); return r[q](); };
    const [J, B] = await Promise.all([pide(nombre + ".json", "json"), pide(nombre + ".bin", "arrayBuffer")]);
    return abre(J, B);
  })().catch(e => { delete PROMESAS[nombre]; throw e; });
}
export function abre(J, B) {
  const P = {}, A = J.ancho, H = J.cabezas, L = J.capas, C = J.contexto, D = A / H;
  for (const [n, { desde, forma: [f, c] }] of Object.entries(J.piezas)) {
    if (!c) { P[n] = new Float32Array(B, desde, f); continue; }
    const e = new Float32Array(B, desde, f), q = new Int8Array(B, desde + 4 * f, f * c), w = P[n] = new Float32Array(f * c);   // un byte por número, y una escala por fila
    for (let i = 0; i < f; i++) for (let j = 0; j < c; j++) w[i * c + j] = q[i * c + j] * e[i];
  }
  const lineal = (n, x, sal) => { const w = P[n + ".weight"], b = P[n + ".bias"], c = x.length; for (let i = 0, k = 0; i < sal.length; i++) { let s = b[i]; for (let j = 0; j < c; j++) s += w[k++] * x[j]; sal[i] = s; } return sal; };
  const norma = (n, x, sal) => { const w = P[n + ".weight"], b = P[n + ".bias"]; let m = 0, v = 0; for (const a of x) m += a; m /= A; for (const a of x) v += (a - m) ** 2; v = 1 / Math.sqrt(v / A + 1e-5); for (let i = 0; i < A; i++) sal[i] = (x[i] - m) * v * w[i] + b[i]; return sal; };
  const abc = [...J.abc], num = Object.fromEntries(abc.map((c, i) => [c, i]));
  const medio = () => { const m = new Float32Array(A); for (let j = 0; j < C; j++) for (let i = 0; i < A; i++) m[i] += P["lugar.weight"][j * A + i] / C; return m; };   // un lugar cualquiera: el mismo para todas
  // Una cinta recuerda lo que ya ha leído: así cada letra nueva cuesta lo mismo que la primera
  function cinta({ mira: apunta = false, capas = false, apaga = [] } = {}) {
    const no = new Set(apaga), lugar = no.has("lugar") ? medio() : null;
    const K = Array.from({ length: L }, () => new Float32Array(C * A)), V = Array.from({ length: L }, () => new Float32Array(C * A));
    const x = new Float32Array(A), h = new Float32Array(A), qkv = new Float32Array(3 * A), mira = new Float32Array(A), sube = new Float32Array(4 * A), nota = new Float32Array(C); let p = 0;
    const dice = () => lineal("final", norma("norma", x, h), new Float32Array(abc.length));
    return {
      mirada: null, dicen: null, get largo() { return p; },
      lee(t) {
        if (p >= C) throw new Error("No caben más letras");
        for (let i = 0; i < A; i++) x[i] = P["letra.weight"][t * A + i] + (lugar ? lugar[i] : P["lugar.weight"][p * A + i]);
        if (apunta) this.mirada = []; if (capas) this.dicen = [dice()];
        for (let l = 0; l < L; l++) {
          if (apunta) this.mirada[l] = [];
          const b = "bloques." + l + ".", k = K[l], v = V[l];
          lineal(b + "qkv", norma(b + "norma1", x, h), qkv); k.set(qkv.subarray(A, 2 * A), p * A); v.set(qkv.subarray(2 * A), p * A); mira.fill(0);
          if (!no.has("mirar" + (l + 1))) {
            for (let c = 0; c < H; c++) {                                 // cada cabeza decide a qué letras de antes mira
              let max = -Infinity, suma = 0;
              for (let j = 0; j <= p; j++) { let s = 0; for (let i = 0, a = c * D, z = j * A + c * D; i < D; i++) s += qkv[a + i] * k[z + i]; nota[j] = s /= Math.sqrt(D); if (s > max) max = s; }
              for (let j = 0; j <= p; j++) suma += nota[j] = Math.exp(nota[j] - max);
              if (apunta) this.mirada[l][c] = Float32Array.from(nota.subarray(0, p + 1), n => n / suma);
              if (!no.has((l + 1) + "." + (c + 1))) for (let j = 0; j <= p; j++) { const w = nota[j] / suma; for (let i = 0, z = j * A + c * D; i < D; i++) mira[c * D + i] += w * v[z + i]; }
            }
            lineal(b + "sale", mira, h); for (let i = 0; i < A; i++) x[i] += h[i];
          }
          if (!no.has("pensar" + (l + 1))) {
            lineal(b + "sube", norma(b + "norma2", x, h), sube); for (let i = 0; i < 4 * A; i++) if (sube[i] < 0) sube[i] = 0;
            lineal(b + "baja", sube, h); for (let i = 0; i < A; i++) x[i] += h[i];
          }
          if (capas) this.dicen.push(dice());
        }
        p++; return dice();
      }
    };
  }
  return { abc, num, contexto: C, cinta };
}
// De notas a probabilidades, con la temperatura; y, si se pide, solo con las «quedan» más altas
export function reparte(notas, T = 1, quedan = 0) {
  const max = Math.max(...notas); let p = Array.from(notas, n => Math.exp((n - max) / T));
  if (quedan && quedan < p.length) { const corte = [...p].sort((a, b) => b - a)[quedan - 1]; p = p.map(x => x >= corte ? x : 0); }
  const s = p.reduce((a, b) => a + b); return p.map(x => x / s);
}
// Contesta como en un diálogo: lee el texto (que acaba en «\n—») y escribe hasta cambiar de párrafo. T = 0: gana siempre la favorita
//   for await (const { texto, segura } of habla(M, "—¿Cómo te llamas?\n—")) …     «segura» es la probabilidad de haber dicho justo eso
export async function* habla(M, texto, { T = 0, azar = dado(7), tope = 60, sigue = () => true } = {}) {
  const c = M.cinta(); let p, s = "", segura = 1, n = 0; const espera = () => new Promise(r => setTimeout(r));
  for (const x of texto) { if (!(x in M.num)) continue; p = c.lee(M.num[x]); if (++n % 24 === 0) { await espera(); if (!sigue()) return; } }
  while (s.length < tope && c.largo < M.contexto) { const q = reparte(p, T || 1), i = T ? sortea(q, azar()) : q.indexOf(Math.max(...q)); segura *= q[i]; if (M.abc[i] === "\n") { yield { texto: s, segura, fin: true }; return; } s += M.abc[i]; p = c.lee(i); yield { texto: s, segura, fin: false }; await espera(); if (!sigue()) return; }
  yield { texto: s, segura, fin: true, cortado: true };
}
// Buscar notas por palabras, como modelo/lector.py: cuentan las palabras compartidas, y más cuanto más raras
const VACIAS = new Set("el la los las un una unos unas de del en es al a y que se su por con para esta quien cual donde cuando como cuantas letras tiene".split(" "));
export const claves = s => (s.toLowerCase().normalize("NFD").replace(/n\u0303/g, "ñ").replace(/\p{Mn}/gu, "").match(/[a-zñ]+/g) || []).filter(w => !VACIAS.has(w));
export function puntua(B, q) { const K = B.map(n => new Set(claves(n))), Q = [...new Set(claves(q))]; return B.map((nota, i) => { const son = Q.filter(w => K[i].has(w)); return { nota, i, son, puntos: son.reduce((s, w) => s + Math.log(1 + B.length / K.filter(k => k.has(w)).length), 0) }; }).sort((a, b) => b.puntos - a.puntos || a.i - b.i); }
export const busca = (B, q, cuantas = 2) => puntua(B, q).filter(x => x.puntos > 0).slice(0, cuantas).map(x => x.nota);
export const NUM = "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte".split(" ");
// El bucle del agente. El modelo solo escribe; si lo que escribe pide una herramienta, la usa el programa y le devuelve una nota
//   «deja(herramienta, qué)» puede decir que no; «trae(qué)» es lo que se busca. Cada paso sale con quién lo ha hecho.
export async function* trabaja(M, pregunta, { notas = [], B = [], cuantas = 2, pasos = 6, deja = () => true, trae: busco = q => busca(B, q, cuantas), sigue = () => true } = {}) {
  let s = notas.map(n => "Nota: " + n + "\n").join("") + "—" + pregunta + "\n—"; yield { quien: "tú", texto: s };
  for (let k = 0; k < pasos; k++) {
    let r = null; for await (r of habla(M, s, { tope: 48, sigue })) yield { quien: "modelo", va: true, ...r }; if (!r || !sigue()) return; yield { quien: "modelo", ...r, va: false };
    const b = /^Busco «(.+)»\.$/.exec(r.texto), c = /^Cuento «(.+)»\.$/.exec(r.texto); if (!b && !c) return;
    const que = (b || c)[1], si = await deja(b ? "Busco" : "Cuento", que), N = !si ? ["nada."] : b ? await busco(que) : [(NUM[[...que].length] || "muchas") + "."]; if (!N.length) N.push("nada.");
    const x = N.map(n => "Nota: " + n + "\n").join(""); yield { quien: "programa", hace: b ? "Busco" : "Cuento", que, si, notas: N, texto: x }; s += r.texto + "\n" + x + "—"; if (s.length > M.contexto - 20) { yield { quien: "lleno" }; return; }
  }
}
export function dado(semilla) { let a = semilla >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export function sortea(p, u) { let s = 0, i = 0; for (; i < p.length; i++) { s += p[i]; if (u < s) return i; } while (!p[--i]); return i; }
