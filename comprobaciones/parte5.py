"""Lo que afirman los capítulos 22 a 25 y sus solucionarios, calculado con los mismos datos que leen los visualizadores.
   python3 comprobaciones/parte5.py > comprobaciones/parte5.txt"""
import datetime as dt, json, pathlib
from math import comb, log
R = pathlib.Path(__file__).resolve().parent.parent
D = lambda n: json.loads((R / "datos" / "vivo" / n).read_text("utf-8"))
f = dt.date.fromisoformat

print("22 · modelos")
M = D("modelos.json"); L, Q, F = M["modelos"], M["quijote"], M["fichasPorPalabra"]
si = lambda fichas, *en, ab=False: [m["n"] for m in L if fichas <= m["v"] and all(e in m["en"] for e in en) and (not ab or "ab" in m)]
print("  Quijote y vídeo:", len(si(Q, "vídeo")), si(Q, "vídeo"))
print("  ejercicio 1, 300 páginas de 300 palabras, imágenes y se descarga:", si(90000 * F, "imagen", ab=True))
print("  ejercicio 4:", 1000 * 4000 * F / 1e6, "millones de fichas ·", 6 * 4, "$ ·", round(6 * .1, 2), "$")
azar = lambda a, b: min(1, 2 * sum(comb(a + b, k) for k in range(max(a, b), a + b + 1)) / 2 ** (a + b))
print("  por suerte:", {f"{a}-{b}": round(azar(a, b), 3) for a, b in ((5, 1), (8, 2), (9, 1), (15, 5), (6, 0))})
V = [(v["n"], (f(v["b"]) - f(v["a"])).days) for v in D("vidas.json")["vidas"]]; s = sorted(d for _, d in V); n = len(s); media = lambda x: sum(x) / len(x)
print(f"  vidas: {n} modelos, mediana {(s[(n-1)//2] + s[n//2]) / 2:.0f} días = {(s[(n-1)//2] + s[n//2]) / 2 / 30.44:.1f} meses, media {media(s):.0f}; más corta {min(V, key=lambda v: v[1])}, más larga {max(V, key=lambda v: v[1])}")
for q in ("Gemini 4 Argon", "GPT-4"):
    print(f"  la media sin {q}: {media([d for m, d in V if m != q]):.0f}")

print("23 · herramientas")
G = lambda b, bits: b * 1e9 * bits / 8 * 1.2 / 2 ** 30
C = [(m["n"], m["b"]) for m in D("caben.json")["modelos"]]
print("  la tabla de Google para Gemma 4 (4 y 16 bits): E2B 2,9 y 11,4 · 12B 6,7 y 26,7 · 31B 17,5 y 69,9")
print("  nuestra cuenta:", {m: (round(G(b, 4), 1), round(G(b, 16), 1)) for m, b in C if m.startswith("Gemma")})
for mem, bits in ((16, 4), (32, 4), (32, 8), (128, 4)):
    print(f"  {mem} GB a {bits} bits: caben {[m for m, b in C if G(b, bits) <= mem * .75]}, justos {[m for m, b in C if mem * .75 < G(b, bits) <= mem]}")
print(f"  31B a 4 bits: {31.27e9 * .5 * 1.2 / 1e9:.1f} miles de millones de bytes · ejercicio 7: {1.2 * 8:.1f} y {9.6e9 / 2 ** 30:.1f} GB · ejercicio 8: {24.1 / 422.1:.1%} (1 de {422.1 / 24.1:.1f}) y {G(422.1, 4):.0f} GB")

print("24 · normas")
N = D("normas.json"); hoy = f(N["fecha"])
print("  se aplican el", hoy, ":", [x["corto"] for x in N["normas"] if f(x["desde"]) <= hoy], "· faltan:", [x["corto"] for x in N["normas"] if f(x["desde"]) > hoy])
m = lambda a, b: (b.year - a.year) * 12 + b.month - a.month
print("  ejercicio 7:", m(f("2024-08-01"), f("2026-08-02")), "meses · ejercicio 8:", m(f("2026-08-02"), f("2027-12-02")), "meses")

print("25 · cambios")
K = D("cambios.json")["cambios"]
print("  entradas:", len(K), "· de modelos:", sum(c["tipo"] == "modelos" for c in K), "· a cualquiera:", [c["que"][:50] for c in K if c["toca"] == 2], "· en orden:", [c["dia"] for c in K] == sorted((c["dia"] for c in K), reverse=True))
print("  0,9 elevado a 1, 6 y 12:", [round(.9 ** k, 2) for k in (1, 6, 12)], f"· ejercicio 7: {log(.5) / log(.95):.1f} meses")
