// Cuántas fichas tiene el Quijote para un repartidor de verdad (o200k_base, el que publica OpenAI). Capítulo 14
//   npm i --no-save gpt-tokenizer@4.1.2 && node herramientas/cuenta-quijote.mjs
import { readFileSync } from "node:fs"; import { encode } from "gpt-tokenizer/encoding/o200k_base";
const t = readFileSync(new URL("../textos/quijote.txt", import.meta.url), "utf8").split(/\n\s*\n/).map(p => p.replace(/\s+/g, " ").trim()).join("\n"), n = encode(t).length;
console.log([...t].length, "letras ·", n, "fichas ·", (1e6 / n).toFixed(2), "Quijotes en un millón de fichas");
