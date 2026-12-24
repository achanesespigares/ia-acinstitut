#!/usr/bin/env python3
"""Graba lo que escribe el modelo, y a dónde mira, en distintos momentos del entrenamiento: datos/etapas.json (capítulo 10).

    python3 modelo/etapas.py /tmp/copias      (entrena de nuevo, unos 35 minutos, y guarda las copias en esa carpeta)

Si la carpeta ya tiene las copias, no entrena. Mismo principio y mismo azar en todas las etapas.
"""
import json, math, pathlib, re, sys
import torch
AQUI = pathlib.Path(__file__).resolve().parent; carpeta = pathlib.Path(sys.argv[1]); carpeta.mkdir(parents=True, exist_ok=True)
sys.argv = sys.argv[:1]; sys.path.insert(0, str(AQUI)); import entrena as E, escribe as W
PRINCIPIO, CUANTAS, A_LA_VEZ = "Sancho miró a su amo y", 260, 16
historia = json.loads((AQUI / "entrenamiento.json").read_text())["historia"]
if not (carpeta / "5000.pt").exists():
    cuenta = E.main(carpeta); assert cuenta["historia"] == historia, "no repite el entrenamiento del libro"
texto = E.lee_texto(); abc = sorted(set(texto)); PALABRA = r"[^\W\d_]+"
conoce = {p.lower() for p in re.findall(PALABRA, texto)}


def corta(t):
    """Trozos seguidos, y si la palabra no sale en el libro. La última, que puede estar a medias, no se juzga."""
    r = []
    for m in re.finditer(PALABRA + r"|[\W\d_]+", t):
        s = m.group(); mal = bool(re.fullmatch(PALABRA, s)) and s.lower() not in conoce and m.end() < len(t)
        if r and r[-1][1] == mal: r[-1][0] += s
        else: r.append([s, mal])
    return [[s, 1] if mal else [s, 0] for s, mal in r]


def modelo(paso):
    if paso: return W.abre(carpeta / f"{paso}.pt")[0]
    torch.manual_seed(7); m = E.Modelo(len(abc)); m.eval(); return m                 # el de antes de empezar: números al azar


@torch.no_grad()
def escribe(m, T=.8):
    """Dieciséis textos a la vez, con el mismo azar en cada etapa."""
    x = torch.tensor([[abc.index(c) for c in PRINCIPIO]] * A_LA_VEZ); azar = torch.Generator().manual_seed(1)
    for _ in range(CUANTAS): x = torch.cat([x, torch.multinomial((m(x[:, -E.CONTEXTO:])[:, -1] / T).softmax(-1), 1, generator=azar)], 1)
    return ["".join(abc[i] for i in f[len(PRINCIPIO):]) for f in x.tolist()]


@torch.no_grad()
def atras(m, donde=((5, 1), (2, 2), (1, 3))):
    """Cuánto miran las cabezas 1.6, 1.3 y 1.2 a una, dos y tres letras atrás, con texto que no ha leído."""
    g = torch.tensor([abc.index(c) for c in texto[int(len(texto) * .95):]]); azar = torch.Generator().manual_seed(1); n = E.CONTEXTO
    X = torch.stack([g[j:j + n] for j in torch.randint(len(g) - n - 1, (60,), generator=azar)]); b = m.bloques[0]; lejos = torch.arange(n)[:, None] - torch.arange(n)[None]
    q, k, _ = (z.view(60, n, E.CABEZAS, -1).transpose(1, 2) for z in b.qkv(b.norma1(m.letra(X) + m.lugar(torch.arange(n)))).chunk(3, -1))
    w = (q @ k.transpose(-1, -2) / math.sqrt(q.shape[-1])).masked_fill(lejos < 0, -1e9).softmax(-1)
    return [round((w[:, h, 64:] * (lejos[64:] == d)).sum(-1).mean().item(), 3) for h, d in donde]


def existen(textos):
    w = [p for t in textos for p in re.findall(PALABRA, t)[:-1]]; return sum(p.lower() in conoce for p in w) / len(w)


etapas = []
for h in historia:
    m = modelo(h["paso"]); textos = escribe(m); e = existen(textos); a = atras(m)     # tres se enseñan; con los dieciséis se cuentan palabras
    etapas.append(dict(paso=h["paso"], guarda=h["guarda"], existen=round(e, 3), mira=a, textos=[corta(t) for t in textos[:3]]))
    print(f"\n— paso {h['paso']} · error {h['guarda']} · existen {e:.1%} · miran atrás {a}\n" + "\n··· ".join([PRINCIPIO + textos[0], *textos[1:3]]), flush=True)
(AQUI.parent / "datos/etapas.json").write_text(json.dumps(dict(principio=PRINCIPIO, etapas=etapas), ensure_ascii=False, separators=(",", ":")))
