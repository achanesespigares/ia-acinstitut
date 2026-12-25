// ¿Da el navegador lo mismo que Python?   node herramientas/comprueba-motor.mjs
import { readFileSync } from "node:fs"; import { abre, reparte, dado, sortea } from "../widgets/motor.mjs";
import { existsSync } from "node:fs"; import { habla } from "../widgets/motor.mjs";
const lee = f => readFileSync(new URL("../" + f, import.meta.url)), carga = n => { const b = lee("datos/modelo/" + n + ".bin"); return abre(JSON.parse(lee("datos/modelo/" + n + ".json")), b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); };
let M = carga("quijote"), peor = 0;
const notas = t => { const c = M.cinta(); let n; for (const l of t) n = c.lee(M.num[l]); return [n, c]; };
for (const { texto, prob } of JSON.parse(lee("modelo/casos.json"))) { const p = reparte(notas(texto)[0]); p.forEach((x, i) => peor = Math.max(peor, Math.abs(x - prob[i]))); }
console.log("Mayor diferencia con Python en una probabilidad:", peor.toExponential(1)); if (peor > 1e-3) process.exit(1);
for (const T of [0, .5, .8, 1, 1.5]) { let [n, c] = notas("El caballero entró en la vent"), s = "", d = dado(4), t0 = performance.now(); while (s.length < 200) { const i = T ? sortea(reparte(n, T), d()) : n.indexOf(Math.max(...n)); s += M.abc[i]; n = c.lee(i); } console.log("\nT =", T, "·", ((performance.now() - t0) / 200).toFixed(1), "ms por letra\nEl caballero entró en la vent" + s); }
// Por dentro: a quién mira cada cabeza, qué diría tras el segundo bloque y qué pasa al quitar piezas (casos de comprobaciones/parte2.py)
let mal = 0; for (const { texto, apaga, prob, mirada, tras2 } of JSON.parse(lee("modelo/casos-dentro.json"))) { const c = M.cinta({ mira: true, capas: true, apaga }); let n; for (const l of texto) n = c.lee(M.num[l]); const d = (a, b) => a.forEach((x, i) => mal = Math.max(mal, Math.abs(x - b[i]))); d(reparte(n), prob); d(reparte(c.dicen[2]), tras2); mirada.forEach((b, l) => c.mirada[l].forEach((w, h) => d(w, b[h]))); }
console.log("\nMayor diferencia por dentro:", mal.toExponential(1)); if (mal > 1e-3) process.exit(1);
// Los de las partes III y IV: las mismas cuentas, y lo que contestan
for (const n of ["responde", "prudente", "lector"]) if (existsSync(new URL("../datos/modelo/" + n + ".bin", import.meta.url))) {
  M = carga(n); let d = 0; for (const { texto, prob } of JSON.parse(lee("modelo/casos-" + n + ".json"))) reparte(notas(texto)[0]).forEach((x, i) => d = Math.max(d, Math.abs(x - prob[i])));
  console.log("\n" + n + ": mayor diferencia con Python", d.toExponential(1)); if (d > 1e-3) process.exit(1);
  for (const p of ["¿Cómo te llamas?", "¿Eres una persona?", "¿Qué has leído?", "¿Quién es Rocinante?", "¿Quién es Hamlet?", "¿Quién es Napoleón?", "¿Quién pintó Las Meninas?", "¿Cómo me llamo?", "¿Cuál es el plural de «ventana»?", "¿Cuál es el plural de «luz»?", "¿Cómo se escribe «ventana» al revés?", "¿Cuántas letras tiene «caballerizas»?", "¿Quién es Sancho Pérez?", "¿Quién es Teresa?"]) { let r; for await (r of habla(M, "—" + p + "\n—")); console.log("  —" + p + " —" + r.texto + "  (" + (r.segura * 100).toFixed(0) + " %)"); }
}
