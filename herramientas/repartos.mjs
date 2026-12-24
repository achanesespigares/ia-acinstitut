// Graba cómo corta unos ejemplos un repartidor de verdad (o200k_base, el que publica OpenAI) → datos/repartos.json
//   npm i --no-save gpt-tokenizer@4.1.2 && node herramientas/repartos.mjs
import { readFileSync, writeFileSync } from "node:fs"; import { createRequire } from "node:module";
import { encode } from "gpt-tokenizer/encoding/o200k_base";
const raiz = new URL("../", import.meta.url), ruta = createRequire(import.meta.url).resolve("gpt-tokenizer/encoding/o200k_base").replace(/(gpt-tokenizer)\/.*/, "$1/data/o200k_base.tiktoken");
const bytes = new Map(readFileSync(ruta, "utf8").trim().split("\n").map(l => { const [b, n] = l.split(" "); return [+n, Buffer.from(b, "base64")]; }));
const pieza = n => { const b = bytes.get(n), t = b.toString("utf8"); return t.includes("\ufffd") ? [...b].map(x => x.toString(16).toUpperCase().padStart(2, "0")).join(" ") : t.replace("\u200d", "U+200D"); };
const corta = t => ({ texto: t, fichas: encode(t).map(n => [n, pieza(n)]) });
const cortes = [["ferrocarril"], ["Barcelona"], ["murciélago"], ["strawberry"], ["1857867", "1857867"], ["¿Cómo te llamas?"], ["👩‍🏫", "Un emoji"]].map(([t, nombre]) => ({ ...corta(t), nombre }));
// Artículo 1 de la Declaración Universal de Derechos Humanos (Naciones Unidas)
const DUDH = { inglés: "All human beings are born free and equal in dignity and rights. They are endowed with reason and conscience and should act towards one another in a spirit of brotherhood.",
  español: "Todos los seres humanos nacen libres e iguales en dignidad y derechos y, dotados como están de razón y conciencia, deben comportarse fraternalmente los unos con los otros.",
  catalán: "Tots els éssers humans neixen lliures i iguals en dignitat i en drets. Són dotats de raó i de consciència, i han de comportar-se fraternalment els uns amb els altres.",
  euskera: "Gizon-emakume guztiak aske jaiotzen dira, duintasun eta eskubide berberak dituztela; eta ezaguera eta kontzientzia dutenez gero, elkarren artean senide legez jokatu beharra dute." };
const idiomas = Object.fromEntries(Object.entries(DUDH).map(([k, t]) => [k, { letras: [...t].length, fichas: encode(t).length }]));
writeFileSync(new URL("datos/repartos.json", raiz), JSON.stringify({ repartidor: "o200k_base", fichas: bytes.size, fecha: "2026-12-24", cortes, idiomas }, null, 1));
console.log(bytes.size, "fichas"); for (const c of cortes) console.log(c.texto, "→", c.fichas.length, c.fichas.map(f => f[1] + "·" + f[0]).join(" | ")); console.log(idiomas);
