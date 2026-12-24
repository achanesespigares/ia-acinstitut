#!/usr/bin/env python3
"""Lo que afirman el texto y los solucionarios de los capítulos 1 a 5, calculado.   python3 comprobaciones/parte1.py > comprobaciones/parte1.txt"""
import json, math, pathlib, statistics as st, subprocess, sys, numpy as np
R = pathlib.Path(__file__).resolve().parent.parent; F = json.load(open(R / "datos/pinguinos.json"))["filas"]
x = np.array([f[4] for f in F], float); y = np.array([f[5] for f in F], float); X = (x - 200) / 10; Y = y / 1000; sig = lambda z: 1 / (1 + math.exp(-z))
print("== 1"); print("pingüinos", len(F), "aletas de", x.min(), "a", x.max(), "masa media", y.mean().round(), "mediana", np.median(y))
print("decir siempre la media:", abs(y - y.mean()).mean().round(1), "· siempre la mediana:", abs(y - np.median(y)).mean().round(1)); b, a = np.polyfit(x, y, 1); print("recta de mínimos cuadrados: pendiente", b.round(2), "altura en 200", (a + b * 200).round(1), "error medio", abs(y - a - b * x).mean().round(1)); print("con 50 y 4150:", abs(y - 4150 - 50 * (x - 200)).mean().round(1), "; con 50 y 3500:", abs(y - 3500 - 50 * (x - 200)).mean().round(1))
print("con aletas de 60, 100, 116,3 y 260:", [round(a + b * v) for v in (60, 100, 116.35, 260)]); print("tres pingüinos:", [F[i] for i in (0, 3, 200)], "aletas de 200:", sorted(y[x == 200].astype(int)))
print("sexo y especie, medianas:", {s + e: (int(np.median([f[5] for f in F if f[0] == e and f[1] == s])), sum(f[0] == e and f[1] == s for f in F)) for e in "ABP" for s in "hm"})
print("== 2"); E = lambda p, h: ((h + p * X - Y) ** 2).mean(); H = 4.15628192; print("solo pendiente: E(0)", E(0, H).round(4), "E(0,01)", E(.01, H).round(4), "cambio por unidad", ((E(.01, H) - E(0, H)) / .01).round(3), "derivada", (2 * ((H - Y) * X).mean()).round(3)); print("E(1)", E(1, H).round(4), "E(1,01)", E(1.01, H).round(4)); print("desde 0,0:", E(0, 0).round(3), "mínimo", E(b / 100, (a + b * 200) / 1000).round(4))
for r in (.01, .1, .45, .6):
    p = h = 0.; L = []
    for t in range(41):
        L.append(E(p, h)); g = 2 * ((h + p * X - Y) * X).mean(), 2 * (h + p * X - Y).mean(); p -= r * g[0]; h -= r * g[1]
    print("  paso", r, "tras 10 y 40:", [f"{L[i]:.4g}" for i in (10, 40)])
v = 5.; print("ej: E = v², paso 0,1:", [round(v := v - .1 * 2 * v, 3) for _ in range(3)]); v = 5.; print("    paso 1,1:", [round(v := v - 1.1 * 2 * v, 3) for _ in range(3)]); v = 5.; print("    paso 0,5:", [round(v := v - .5 * 2 * v, 3) for _ in range(2)])
print("fórmula cerrada", (((X - X.mean()) * (Y - Y.mean())).mean() / X.var()).round(4))
print("== 3"); print("postre:", .8 * 6 - .6 * 5 - 1, sig(.8).__round__(3)); print({z: round(100 * sig(z), 1) for z in (-6, -4, -2, 0, 2, 4, 6)}); print("ej 1:", 2 * .5 + 3 * -1 + 1, round(sig(-1), 3))
print("== 4 · machos según la masa"); s = [f for f in F if f[1]]; print(len(s), "con sexo;", [(c, round(100 * np.mean([f[1] == "m" for f in s if c * 1000 <= f[5] < c * 1000 + 200])), sum(c * 1000 <= f[5] < c * 1000 + 200 for f in s)) for c in (3.2, 3.6, 4.0, 4.4, 4.8, 5.2, 5.4)])
mj = max((sum((f[5] > c) == (f[1] == "m") for f in s), c) for c in range(2700, 6300, 25)); print("el mejor corte:", mj)
print("pesos de 64-16-10:", 64 * 16 + 16 + 16 * 10 + 10, "· de 3 en medio:", 3 * 3 + 1, "· de 64-32-10:", 64 * 32 + 32 + 32 * 10 + 10)
print("== 5"); M = json.load(open(R / "datos/memoria.json")); H = M["historia"]; k = min(H, key=lambda h: h["guarda"]); print("memoria: parámetros", M["parametros"], "mejor en lo no leído", k, "final", H[-1])
sys.path.insert(0, str(R / "modelo")); import entrena; t = entrena.lee_texto(); i = t.index("En un lugar de la Mancha"); lee = t[i:i + M["letras"]]; e = M["escribe"]; copia = [False] * len(e); z = 0
while z < len(e):
    n = 0
    while z + n < len(e) and e[z:z + n + 1] in lee: n += 1
    if n >= 25: copia[z:z + n] = [True] * n
    z += max(1, n)
print("de", len(e), "letras,", sum(copia), "están copiadas en trozos de 25 o más seguidas"); print("trozo más largo:", max((e[a:b] for a in range(len(e)) for b in range(a + 25, min(len(e), a + 260) + 1) if e[a:b] in lee), key=len)); print("con un principio que no ha leído:", M["otro"]); print("palabras de ese texto que no están en el Quijote:", [w for w in M["otro"][26:].replace(",", " ").split() if w not in t])
D = json.load(open(R / "modelo/entrenamiento.json")); print("el del libro: letras", D["letras"], D["historia"][-1]); print("probabilidad media de la letra buena:", [round(math.exp(-q), 3) for q in (H[-1]["aprende"], H[-1]["guarda"], D["historia"][-1]["aprende"], D["historia"][-1]["guarda"])], "a ciegas", round(1 / 75, 4)); print("tabla de cifras:", json.load(open(R / "datos/cifras.json"))["tabla"])
for p in ("01-modelo", "02-recta", "03-neurona", "04-cifras"): print("==", p, "→", subprocess.run([sys.executable, p + ".py"], cwd=R / "programas", capture_output=True, text=True).stdout.strip().replace("\n", " | "))
