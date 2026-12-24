#!/usr/bin/env python3
"""Lo que afirman los capítulos 6 a 9, calculado con el modelo que lee el navegador (un byte por número).

    python3 comprobaciones/parte2.py > comprobaciones/parte2.txt        (unos minutos)

De paso guarda modelo/casos-dentro.json, para que herramientas/comprueba-motor.mjs compare cabezas, capas y piezas con el navegador.
"""
import json, math, pathlib, random, re, sys
from collections import Counter, defaultdict
import numpy as np, torch, torch.nn.functional as F
RAIZ = pathlib.Path(__file__).resolve().parent.parent; sys.argv = sys.argv[:1]; sys.path.insert(0, str(RAIZ / "modelo"))
import entrena as E, fichas, vectores
g = torch.load(RAIZ / "modelo/quijote.pt"); abc, num = g["abc"], {c: i for i, c in enumerate(g["abc"])}; m = E.Modelo(len(abc))
def corto(t): e = t.abs().amax(1, keepdim=True) / 127; return (t / e).round() * e
m.load_state_dict({n: corto(t.float()) if t.dim() == 2 else t for n, t in g["pesos"].items()}); m.eval()
texto = E.lee_texto(); corte = int(len(texto) * .95); datos = torch.tensor([num[c] for c in texto]); guarda = datos[corte:]


@torch.no_grad()
def corre(X, apaga=()):
    """Notas, atención de cada bloque y lo que diría tras cada uno, con las piezas de «apaga» quitadas."""
    n = X.shape[1]; L = m.lugar(torch.arange(n)); L = m.lugar.weight.mean(0).expand(n, -1) if "lugar" in apaga else L
    x = m.letra(X) + L; dice = lambda: m.final(m.norma(x)); mira, dicen = [], [dice()]; tapa = torch.triu(torch.ones(n, n, dtype=bool), 1)
    for l, B in enumerate(m.bloques, 1):
        q, k, v = (z.view(*X.shape, E.CABEZAS, -1).transpose(1, 2) for z in B.qkv(B.norma1(x)).chunk(3, -1))
        w = (q @ k.transpose(-1, -2) / math.sqrt(q.shape[-1])).masked_fill(tapa, -1e9).softmax(-1); mira.append(w); s = w @ v
        for h in range(E.CABEZAS):
            if f"{l}.{h + 1}" in apaga: s[:, h] = 0
        if f"mirar{l}" not in apaga: x = x + B.sale(s.transpose(1, 2).reshape(*X.shape, E.ANCHO))
        if f"pensar{l}" not in apaga: x = x + B.baja(F.relu(B.sube(B.norma2(x))))
        dicen.append(dice())
    return dicen[-1], mira, dicen


de = lambda s: torch.tensor([[num[c] for c in s]])
prob = lambda s, apaga=(): corre(de(s), apaga)[0][0, -1].softmax(-1)
altas = lambda p, k=4: " ".join(f"{abc[i]!r} {100 * x:.1f}" for x, i in zip(*(z.tolist() for z in p.topk(k))))
titulo = lambda t: print("\n==", t)

titulo("6 · palabras del Quijote")
P = re.findall(rf"[{fichas.LETRA}]+", texto); C = Counter(p.lower() for p in P); print(len(texto), "letras,", len(set(texto)), "distintas ·", len(P), "palabras,", len(C), "distintas ·", sum(v == 1 for v in C.values()), "una sola vez")
print("las diez más usadas:", [w for w, _ in C.most_common(10)], f"{100 * sum(v for _, v in C.most_common(10)) / len(P):.1f} %")
antes = {w.lower() for w in re.findall(rf"[{fichas.LETRA}]+", texto[:corte])}; fin = [w.lower() for w in re.findall(rf"[{fichas.LETRA}]+", texto[corte:])]; faltan = [w for w in fin if w not in antes]
print("en el 5 % final:", len(fin), "palabras,", len(faltan), "no están en la lista:", [w for w in ("aprietos", "brotar", "fraudes") if w in faltan])
D = json.loads((RAIZ / "datos/fichas.json").read_text()); print("uniones → fichas, largo, letras por ficha:", [(k, 75 + k, D["largos"][k], round(len(texto) / D["largos"][k], 2)) for k in (0, 100, 1000, 4000)], "· la octava:", "".join(D["uniones"][7][:2]), "· A y a:", num["A"], num["a"], "· otorrinolaringólogo en el libro:", "otorrino" in texto)
print("ejercicio 2:", fichas.aprende("ana come pan y banana".replace(" ", "\n"), 2)[0])

titulo("7 · la tabla de letras")
_, L = vectores.letras(); S = L @ L.T; np.fill_diagonal(S, -1); par = [c for c in "abcdefghijlmnopqrstuvxyz"]; si = [c for c in par if abc[S[num[c]].argmax()] == c.upper()]
print(len(si), "de", len(par), "tienen de vecina a su mayúscula; no:", [(c, abc[S[num[c]].argmax()]) for c in par if c not in si])
for c in "nta.á¿x": print(repr(c), [(abc[i], round(float(S[num[c], i]), 2)) for i in np.argsort(-S[num[c]])[:4]])
print("X en números romanos:", sum(w.count("X") for w in re.findall(r"\b[IVXLC]+\b", texto)), "de", texto.count("X"))
r = np.random.default_rng(0).normal(size=(2000, 192)); uno = lambda W: W / np.linalg.norm(W, axis=1, keepdims=True)
for n in (192, 2): Z = uno(r[:, :n]); A = np.abs(Z[:1000] @ Z[1000:].T); print(f"al azar en {n} dimensiones: media {A.mean():.2f}, máximo de un millón {A.max():.2f}")
titulo("7 · la tabla de palabras")
V, W, CP = vectores.palabras(texto); iv = {w: i for i, w in enumerate(V)}; print(len(V), "palabras")
for w in "caballo cura princesa dos respondió blanco vino mujer hombre triste".split(): s = W @ W[iv[w]]; print(w, [(V[i], round(float(s[i]), 2)) for i in np.argsort(-s)[1:8]])
for a, b in (("blanco", "negro"), ("loco", "cuerdo"), ("vida", "muerte")): print(a, b, round(float(W[iv[a]] @ W[iv[b]]), 2))
z = uno((W[iv["rey"]] - W[iv["hombre"]] + W[iv["mujer"]])[None])[0]; s = W @ z; print("rey - hombre + mujer:", [(V[i], round(float(s[i]), 2)) for i in np.argsort(-s)[:4]], "· reina sale", CP["reina"], "veces · vino,", CP["vino"])

titulo("8 · contar las últimas letras")
random.seed(1); a, fin = texto[:corte], texto[corte:]; pos = random.sample(range(300, len(fin) - 1), 30000); ac = {i: 1 / 75 for i in pos}
for k in range(11):
    quiero = {fin[i - k:i] for i in pos}; N, d, cn = Counter(), defaultdict(set), Counter()
    for i in range(k, len(a)):
        c = a[i - k:i]
        if c in quiero: N[c] += 1; d[c].add(a[i]); cn[c, a[i]] += 1
    visto = 0
    for i in pos:                                                       # si no lo ha visto bastante, se fía de una letra menos (Witten-Bell)
        c = fin[i - k:i]; n = N[c]
        if n: visto += 1; f = n / (n + len(d[c])); ac[i] = f * cn[c, fin[i]] / n + (1 - f) * ac[i]
    e = -sum(map(math.log, ac.values())) / len(pos); print(f"últimas {k:2}: visto {100 * visto / len(pos):5.1f} % · error {e:.3f} · apuesta {100 * math.exp(-e):.1f} %")

azar = torch.Generator().manual_seed(1); I = torch.randint(len(guarda) - 257, (60,), generator=azar); X, Y = torch.stack([guarda[j:j + 256] for j in I]), torch.stack([guarda[j + 1:j + 257] for j in I])
def falla(apaga=()): e = F.cross_entropy(corre(X, apaga)[0].reshape(-1, 75), Y.reshape(-1)).item(); return f"error {e:.3f} · apuesta {100 * math.exp(-e):.1f} %"
titulo(f"8 · las cabezas ({X.numel()} letras que no ha leído)"); print("todas:", falla())
_, M, dicen = corre(X); n = 256; dist = torch.arange(n)[:, None] - torch.arange(n)[None]
for c in [f"{l}.{h}" for l in range(1, 5) for h in range(1, 7)]:
    l, h = (int(z) - 1 for z in c.split(".")); w = M[l][:, h, 64:]; en = lambda K: 100 * (w * K[..., 64:, :]).sum(-1).mean().item(); esp = X == num[" "]
    print(c, "a la de antes %.0f, dos antes %.0f, tres antes %.0f, a espacios %.0f ·" % (*(en(dist == k) for k in (1, 2, 3)), en(esp[:, None].expand(-1, n, -1))), "sin ella:", falla([c]))
print("sin la 1.6 y la 4.6 en el plural:", altas(prob("Las doncella", ["1.6"])), "|", altas(prob("Las doncella", ["4.6"])))
for s in ("Las doncella", "La doncella", "Las dos hermosas y discretas doncella", "La muy hermosa y discreta doncella", "La princesa, que venía de muy lejos, estaba muy cansad", "El caballero, que venía de muy lejos, estaba muy cansad"): print(repr(s), len(s), altas(prob(s)))
for s, c in (("Las doncella", "4.6"), ("La doncella", "4.6"), ("Las dos hermosas y discretas doncella", "4.6"), ("Sancho Panza miró a su amo", "1.6"), ("Sancho Panza miró a su amo", "1.3"), ("Sancho Panza miró a su amo", "1.2"), ("En un lugar de la Mancha", "3.6"), ("Sancho Panza miró a su amo y le dijo que", "3.3"), ("En un lugar de la Mancha, de cuyo nombre", "1.5"), ("Sancho Sancho San", "1.4"), ("Sancho Sancho San", "3.3"), ("Sancho Sancho San", "4.1")):
    l, h = (int(z) - 1 for z in c.split(".")); v, j = corre(de(s))[1][l][0, h, -1].topk(4); print(c, repr(s), " ".join(f"{s[i]!r}@{i} {100 * x:.0f}" for x, i in zip(v.tolist(), j.tolist())))

titulo("9 · qué diría tras cada bloque")
for k, z in enumerate(dicen): e = F.cross_entropy(z.reshape(-1, 75), Y.reshape(-1)).item(); print("tras", k, f"error {e:.2f} · apuesta {100 * math.exp(-e):.1f} %")
for s in ("El caballero entró en la vent", "Las doncella", "Don Quijote de la Manch"): print(repr(s), " | ".join(altas(z[0, -1].softmax(-1), 3) for z in corre(de(s))[2]))
titulo("9 · quitar piezas")
for z in ["lugar"] + [f"{p}{l}" for p in ("mirar", "pensar") for l in range(1, 5)]: print("sin", z, falla([z]))
print("sin mirar en ninguno", falla([f"mirar{l}" for l in range(1, 5)])); s = "El caballero entró en la vent"
print("roma / amor sin lugar:", altas(prob("roma", ["lugar"]), 3), "|", altas(prob("orma", ["lugar"]), 3), "|", altas(prob("mroa", ["lugar"]), 3), "· con lugar:", altas(prob("roma"), 3), "|", altas(prob("orma"), 3))
titulo("9 · dónde están los números"); cu = Counter()
for n, p in m.named_parameters(): k = n.split("."); cu[k[0] if k[0] != "bloques" else {"qkv": "mirar", "sale": "mirar", "sube": "pensar", "baja": "pensar"}.get(k[2], "normas")] += p.numel()
cu["normas"] += cu.pop("norma"); print(dict(cu), sum(cu.values()), f"pensar: {100 * cu['pensar'] / sum(cu.values()):.0f} %")

casos = []
for s, apaga in (("Las doncella", []), ("El caballero entró en la vent", ["lugar"]), ("Sancho miró a su amo", ["1.6", "mirar3"]), ("Don Quijote de la Manch", ["pensar1", "4.2"])):
    z, M, dicen = corre(de(s), apaga); casos.append(dict(texto=s, apaga=apaga, prob=[round(x, 7) for x in z[0, -1].softmax(-1).tolist()], mirada=[[[round(x, 6) for x in M[l][0, h, -1].tolist()] for h in range(6)] for l in range(4)], tras2=[round(x, 6) for x in dicen[2][0, -1].softmax(-1).tolist()]))
(RAIZ / "modelo/casos-dentro.json").write_text(json.dumps(casos, ensure_ascii=False))
