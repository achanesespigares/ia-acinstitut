#!/usr/bin/env python3
"""Lo que afirman el texto y el solucionario del capítulo 11, calculado. Uso: python3 comprobaciones/11.py > comprobaciones/11.txt"""
import collections, pathlib, random, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "modelo")); sys.argv = sys.argv[:1]
import torch, torch.nn.functional as F, entrena as E
exec((R / "programas/11-elegir-2.py").read_text().split("\n\n\n")[0])
corre = lambda f: subprocess.run([sys.executable, str(R / "programas" / f)], capture_output=True, text=True).stdout.rstrip()
f = lambda l: " ".join(f"{100 * x:.1f} %" for x in l)
print("== 3 · programa 1 (cambia cada vez):", corre("11-elegir-1.py"))
c = collections.Counter(random.Random(1).choices("aeu", [60, 30, 10], k=100000)); print("cien mil rifas:", {k: round(v / 1000, 1) for k, v in sorted(c.items())})
print("== 4 · programa 2"); print(corre("11-elegir-2.py"))
print("a mano, T = 1/2:", [36, 9, 1], "de 46 →", f([36 / 46, 9 / 46, 1 / 46]))
print("notas y exponencial dan lo mismo:", f(torch.softmax(torch.tensor([.6, .3, .1]).log() / .5, 0).tolist()))
print("== ejercicio 1: 0,62 cae en e (de 0,50 a 0,80); 0,97 en u (de 0,95 a 1)")
print("== ejercicio 2 · 80 y 20: T = 1/2 →", f(reparte([.8, .2], .5)), "· T = 2 →", f(reparte([.8, .2], 2)))
print("== ejercicio 4 · ninguna rara en 50 letras:", f([.98 ** 50]), "· alguna:", f([1 - .98 ** 50]), "· alguna en 120:", f([1 - .98 ** 120]))
print("== ejercicio 8 · 50, 30 y 15 de 95 →", f([50 / 95, 30 / 95, 15 / 95]))
g = torch.load(R / "modelo/quijote.pt"); abc = g["abc"]; num = {c: i for i, c in enumerate(abc)}; m = E.Modelo(len(abc)); m.load_state_dict(g["pesos"]); m.eval()
texto = E.lee_texto(); d = torch.tensor([num[c] for c in texto])[int(len(texto) * .95):][:200 * E.CONTEXTO].view(200, -1)
with torch.no_grad(): p = torch.cat([F.softmax(m(x), -1) for x in d.split(20)])
alta = p.amax(-1); s = ["".join(abc[i] for i in x) for x in d]; por = collections.defaultdict(list)
for i, t in enumerate(s):
    for j in range(40, E.CONTEXTO - 1):
        k = j
        while t[k].isalpha(): k -= 1
        if t[j + 1].isalpha(): por[min(j - k, 6)].append(alta[i, j].item())
print("== 1 · en texto que no ha visto, cuánto le da de media a su favorita, según cuántas letras de la palabra lleva leídas"); print({k: f"{100 * sum(v) / len(v):.0f} %" for k, v in sorted(por.items())}, "letras medidas:", sum(map(len, por.values())))
def prob(t, n=3):
    with torch.no_grad(): q = F.softmax(m(torch.tensor([[num[c] for c in t]]))[0, -1], -1)
    v = q.topk(n); return " · ".join(f"{abc[i]!r} {100 * x:.1f} %" for x, i in zip(v.values.tolist(), v.indices.tolist()))
for t in ("El caballero entró en la vent", "Don Quijote de la Manch", "Don Quijote de la Mancha ", "Sancho Pan"): print(repr(t), "→", prob(t))
print("letras distintas:", len(abc), "· parámetros:", sum(x.numel() for x in m.parameters()))
