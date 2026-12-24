#!/usr/bin/env python3
"""Comprueba los números del capítulo 10: python3 comprobaciones/10.py /tmp/copias > comprobaciones/10.txt
«/tmp/copias» es la carpeta de modelo/etapas.py; sin ella, no se calcula lo del ejercicio 4."""
import collections, json, math, pathlib, random, re, sys, unicodedata
R = pathlib.Path(__file__).resolve().parent.parent; COPIAS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None; sys.argv = sys.argv[:1]; sys.path.insert(0, str(R / "modelo"))
import torch, entrena as E, escribe as W
torch.set_num_threads(1)
t = E.lee_texto(); corte = int(len(t) * .95); lee, nuevo = t[:corte], t[corte:]; m, abc = W.abre(R / "modelo/quijote.pt"); num = {c: i for i, c in enumerate(abc)}
h = json.loads((R / "modelo/entrenamiento.json").read_text())

print("== 1 · cuántas veces juega")
paso = E.LOTE * E.CONTEXTO; print("letras por paso", paso, "· en 5.000 pasos", 5000 * paso, "· letras para aprender", corte, "· vueltas al libro", round(5000 * paso / corte, 1))
print("GPT-3, 300.000 millones de fichas: veces más", round(300e9 / (5000 * paso)))
CAP = (R / "capitulos/10-entrenar.md").read_text(); sin = lambda c: "ñ" if c in "ñÑ" else unicodedata.normalize("NFD", c.lower())[0]
for ini, fin in json.loads(re.search(r'"lineas":(\[\[.*?\]\])', CAP, re.S).group(1)):
    assert ini + fin in nuevo and ini + fin not in lee, ini
    with torch.no_grad(): p = m(torch.tensor([[num[c] for c in ini + fin]]))[0].float().softmax(-1)[len(ini) - 1:-1]
    suyas = [abc[i] for i in p.argmax(-1)]; print(len(fin), "letras · el modelo acierta", sum(sin(a) == sin(b) for a, b in zip(suyas, fin)), "·", ini, "|", fin)

print("\n== 2 · el error"); print(" · ".join(f"{p:.1%} → {0 if p == 1 else -math.log(p):.2f}" for p in (1, .9, .5, .3, .1, 1 / 75, .001)))
for x in h["historia"]: print("paso", x["paso"], "error", x["guarda"], f"apuesta {math.exp(-x['guarda']):.1%}", "duda entre", round(math.exp(x["guarda"]), 1), "bits", round(x["guarda"] / math.log(2), 2))
print("segundos", h["segundos"], "minutos", round(h["segundos"] / 60, 1), "por paso", round(h["segundos"] / 5000, 2))

print("\n== 3 · las etapas"); D = json.loads((R / "datos/etapas.json").read_text())
for e in D["etapas"]: print("paso", e["paso"], f"· existen {e['existen']:.1%} · miran una, dos y tres atrás {e['mira']} ·", "".join(x for x, _ in e["textos"][0])[:120].replace("\n", "¶"))

print("\n== 5 · tamaños")
for x in json.loads((R / "modelo/tamanos.json").read_text()): e = x["historia"][-1]; print("ancho", x["ancho"], "· parámetros", x["parametros"], "· error", e["guarda"], f"· apuesta {math.exp(-e['guarda']):.1%}", "· con lo leído", e["aprende"], "· error en el paso 1.000", next(z["guarda"] for z in x["historia"] if z["paso"] == 1000))

print("\n== 6 · contar cinco letras y escribir")
K = 5; tablas = [collections.defaultdict(collections.Counter) for _ in range(K + 1)]
for k in range(K + 1):
    for i in range(k, len(lee)): tablas[k][lee[i - k:i]][lee[i]] += 1
print("principios distintos de cinco letras:", len(tablas[K]), "· casillas con algo:", sum(len(c) for c in tablas[K].values()))
conoce = {w.lower() for w in re.findall(r"[^\W\d_]+", t)}
def cuenta(ini, n, T=.8, semilla=1):
    r = random.Random(semilla); s = ini
    for _ in range(n):
        c = next(tablas[k][s[len(s) - k:]] for k in range(K, -1, -1) if tablas[k].get(s[len(s) - k:])); s += r.choices(list(c), [v ** (1 / T) for v in c.values()])[0]
    return s[len(ini):]
def existen(textos): w = [x for s in textos for x in re.findall(r"[^\W\d_]+", s)[:-1]]; return sum(x.lower() in conoce for x in w) / len(w)
textos = [cuenta(D["principio"], 260, semilla=s) for s in range(1, 17)]                  # como en modelo/etapas.py: dieciséis textos de 260 letras
print(f"contando: existen {existen(textos):.1%} · entrenado: {D['etapas'][-1]['existen']:.1%}"); print("\n".join("  · " + s.replace("\n", "¶") for s in textos[:4]))
print("  entrenado:", *("\n  · " + "".join(x for x, _ in s).replace("\n", "¶") for s in D["etapas"][-1]["textos"]))

print("\n== A fondo · el empujón"); y = [0, 1, 0]; z = torch.tensor([math.log(.5), math.log(.3), math.log(.2)], requires_grad=True); torch.nn.functional.cross_entropy(z[None], torch.tensor([1])).backward(); print("a 50 %, e 30 %, o 20 %, y era la e:", [round(g, 2) for g in z.grad.tolist()])

if COPIAS:
    print("\n== ejercicio 4 · qué aprende antes (lo que apuesta por la correcta, en el final del libro)")
    donde = lambda rx: [x.end() - 1 for x in re.finditer(rx, nuevo) if x.end() > 200][:60]
    casos = {"espacio tras la coma": donde(", "), "c de Dulcinea": donde("Dulc"), "cerrar la exclamación": donde("!")}; print({k: len(v) for k, v in casos.items()}, "casos")
    for p in (100, 300, 500, 1000, 1500, 2000, 3000, 5000):
        mp, _ = W.abre(COPIAS / f"{p}.pt"); r = {}
        for k, v in casos.items():
            with torch.no_grad(): P = mp(torch.tensor([[num[c] for c in nuevo[i - 200:i]] for i in v]))[:, -1].softmax(-1)
            r[k] = f"{sum(P[j, num[nuevo[i]]].item() for j, i in enumerate(v)) / len(v):.0%}"
        print("paso", p, r)
