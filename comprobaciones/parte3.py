#!/usr/bin/env python3
"""Lo que afirman los capítulos 12 a 16, calculado.   python3 comprobaciones/parte3.py > comprobaciones/parte3.txt

Usa las medidas de modelo/examina.py (modelo/medidas.json, datos/examen.json, datos/arena.json, datos/clases.json) y de modelo/premia.py (datos/premio.json).
"""
import json, math, pathlib, random, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; lee = lambda f: json.loads((R / f).read_text("utf-8")); s = lambda z: 1 / (1 + math.exp(-z)); ln = math.log
M, X, C, P, A = lee("modelo/medidas.json"), lee("datos/examen.json"), lee("datos/clases.json"), lee("datos/premio.json"), lee("datos/arena.json")
def cap(t): print(f"\n== {t}")
cap("12 · Aprender a responder")
print("letras corregidas en «Con la m.»:", len("Con la m.") + 1)
for n in ("responde", "decero", "600"):
    for h in C.get(n, []): print(f"{n:9} paso {h['paso']:5}", {k: v for k, v in h.items() if k != "paso"})
print("cambio de los números:", M["cambia"]); e = [ln(2), -ln(.8), 0]; print(f"ejercicio 7: {sum(e)/3:.2f} y {(sum(e) + 10 * ln(10)) / 13:.2f}")
cap("13 · Aprender lo que preferimos")
print("curva:", {d: f"{s(d):.1%}" for d in (0, 1, 2, 3)}); print(subprocess.run([sys.executable, R / "programas/13-jurado.py"], capture_output=True, text=True).stdout.strip())
for n in ("suelto", "correa"):
    for h in P[n]: print(f"{n} paso {h['paso']:4}: existen {h['premio']:.1%} · distintas {h['distintas']:.1%} · letras por palabra {h['largo']} · se aleja {h['aleja']} · {h['textos'][0][:60]!r}")
print(f"ejercicio 2: {ln(9):.2f} · ejercicio 3: {s(2 * ln(3)):.0%}")
cap("14 · La ventana de contexto")
for n in (1, 2, 5, 10, 20): print(f"turno {n}: lee {40 * n}, lleva {40 * n * (n + 1) // 2}")
for v in M["ventana"]: print(v)
print("se acuerda del nombre:", M["recuerda"]); print("sin decírselo:", M["sin_decirlo"])
print("ejercicio 1:", 200 // 40, "· ejercicio 2:", 100 * 55, 100 * 210, round(210 / 55, 1), "· ejercicio 3:", round(200000 / 558553, 2), "· un millón:", round(1e6 / 558553, 2), "Quijotes")
pares = lambda n: n * (n + 1) // 2; print("miradas:", pares(256), pares(10 ** 6), pares(1000), pares(2000), "· ejercicio 8:", 200 + 1000, 3000)
cap("15 · Por qué se inventa cosas")
for n in ("quien-responde", "quien-prudente"): print(n, M[n])
Q = X["quien"]
for c in (0, 1, 3):
    nota = lambda u: sum((1 if ok else -c) for _, _, p, ok in Q if p >= u); m = max(range(101), key=lambda i: nota(i / 100)); u = m / 100; print(f"fallar resta {c}: mejor listón {m} % → nota {nota(u)} (acierta {sum(1 for q in Q if q[2] >= u and q[3])}, inventa {sum(1 for q in Q if q[2] >= u and not q[3])}); sin listón, {nota(0)}")
print("ejercicio 1:", 5 / 4, round(5 * (1 / 4 - 3 / 4 / 3), 6)); print("ejercicio 3:", {c: (round(22 - 26 * c, 1), round(24 - 75 * c, 1)) for c in (0, .1, 1)}); print("ejercicio 7:", .5 - .5 * 2, round(2 / 3, 2), "· ejercicio 8:", 45 / 50, 20 / 50)
cap("16 · Medir si es bueno")
print("margen:", {n: round(100 / n ** .5, 1) for n in (10, 25, 100, 200, 400, 1000, 10000)}); a, b = X["pareja"]["A"], X["pareja"]["B"]; N = len(a); print(f"A {sum(a)/N:.1%} · B {sum(b)/N:.1%} · {N} preguntas"); r = random.Random(1)
for n in (10, 20, 50, 100, 300):
    g = p = 0
    for _ in range(20000): i = [r.randrange(N) for _ in range(n)]; d = sum(a[j] - b[j] for j in i); g += d > 0; p += d < 0
    print(f"exámenes de {n}: A no gana el {1 - g / 20000:.1%} (pierde el {p / 20000:.1%})")
print("filtrado:", json.dumps(M["filtrado"], ensure_ascii=False)); print("examen:", {n[7:]: v for n, v in M.items() if n.startswith("examen-")})
for u in A["autores"]: print(f"{u['nombre']}: existen el {sum(u['existen']) / len(u['existen']):.1%}")
print("puntos:", {d: f"{1 / (1 + 10 ** (-d / 400)):.1%}" for d in (100, 200, 400)}); k = sum(math.comb(15, i) for i in range(11, 16)) / 2 ** 15; print(f"ejercicio 8: {k:.1%} y {2 * k:.1%}")
