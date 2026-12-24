#!/usr/bin/env python3
"""Enseña a responder al modelo del Quijote: modelo/responde.pt (capítulo 12).

    python3 modelo/responde.py                     (3.000 pasos desde el modelo del Quijote: un cuarto de hora)
    python3 modelo/responde.py --desde-cero        (lo mismo, pero sin haber leído antes: modelo/decero.pt)
    python3 modelo/responde.py --prudente          (800 pasos más, con ejemplos de «No lo sé»: modelo/prudente.pt; capítulo 15)
    python3 modelo/responde.py 600 --corto         (con menos práctica: modelo/practica-600.pt; capítulo 16)

Aprende con conversaciones hechas por un programa: cada turno empieza con una raya, como los diálogos del libro,
y acaba al cambiar de párrafo. Solo se le corrige lo que contesta. Una de cada cinco palabras se aparta para el examen.
"""
import collections, json, math, pathlib, random, re, sys, time
import torch, torch.nn.functional as F
AQUI = pathlib.Path(__file__).resolve().parent; OPC = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, str(AQUI)); import entrena as E, escribe as W
NUM = "cero una dos tres cuatro cinco seis siete ocho nueve diez".split()
QUIEN = {k.strip(): v.strip() for k, v in (l.split("=") for l in (AQUI.parent / "textos/quien.txt").read_text("utf-8").splitlines() if "=" in l)}
NOMBRES = (AQUI.parent / "textos/nombres.txt").read_text("utf-8").split("\n---\n"); GENTE = NOMBRES[0].split(); OTROS = NOMBRES[1].strip().splitlines()
texto = E.lee_texto(); abc = sorted(set(texto)); num = {c: i for i, c in enumerate(abc)}
cuenta = collections.Counter(re.findall(r"[^\W\d_]+", texto)); PAL = sorted(w for w, n in cuenta.items() if n >= 8 and 3 <= len(w) <= 10 and w.islower())
def plural(w): return w + "s" if w[-1] in "aeiou" else (w[:-1] + "ces" if w[-1] == "z" else w + "es")
UNO = {b for a, b in re.findall(r"\b(un|una|el|la) ([^\W\d_]+)", texto)}; SING = [w for w in PAL if w in UNO and cuenta[plural(w)] >= 2 and w[-1] not in "s"]
aparta = lambda w: sum(ord(c) * 31 ** i for i, c in enumerate(w)) % 5 == 0                 # siempre las mismas
PREG = dict(
    empieza=("¿Con qué letra empieza «{}»?", lambda w: f"Con la {w[0]}."), acaba=("¿Con qué letra acaba «{}»?", lambda w: f"Con la {w[-1]}."),
    cuantas=("¿Cuántas letras tiene «{}»?", lambda w: NUM[len(w)].capitalize() + "."), reves=("¿Cómo se escribe «{}» al revés?", lambda w: f"«{w[::-1]}»."),
    plural=("¿Cuál es el plural de «{}»?", lambda w: f"«{plural(w)}»."))
YO = {"¿Cómo te llamas?": "No tengo nombre. Soy un modelo.", "¿Eres una persona?": "No, soy un modelo.", "¿Qué has leído?": "El Quijote, y nada más."}      # quién dice ser también se le enseña
LISTA = {k: ([w for w in (SING if k == "plural" else PAL) if not aparta(w)], [w for w in (SING if k == "plural" else PAL) if aparta(w)]) for k in PREG}
GENTE_A, GENTE_E = [n for n in GENTE if not aparta(n)], [n for n in GENTE if aparta(n)]; OTROS_A, OTROS_E = [n for n in OTROS if not aparta(n)], [n for n in OTROS if aparta(n)]


def pregunta(k, w): return PREG[k][0].format(w), PREG[k][1](w)
def nombre(r, examen=False):
    """Un nombre de persona o, para que aprenda a copiar y no una lista, una palabra con mayúscula."""
    if r.random() < .5: return r.choice(GENTE_E if examen else GENTE_A)
    while True:
        w = r.choice(LISTA["reves"][examen]).capitalize()
        if w[0] in num: return w


def charla(r, prudente=False):
    """Turnos seguidos hasta llenar la ventana. En algunos se presenta, y más tarde pregunta cómo se llama."""
    t, yo, largo = [], None, 0
    while True:
        a = r.random()
        if yo is None and a < .25: yo = nombre(r); p, s = f"Me llamo {yo}.", f"Mucho gusto, {yo}."
        elif yo and a < .3: p, s = "¿Cómo me llamo?", f"Te llamas {yo}."
        elif a > .96: p = r.choice(list(YO)); s = YO[p]
        elif a < .45:
            if prudente and r.random() < .5: p, s = f"¿Quién es {r.choice(OTROS_A)}?", "No lo sé."
            else: n = r.choice(list(QUIEN)); p, s = f"¿Quién es {n}?", QUIEN[n]
        else: k = r.choice(list(PREG)); p, s = pregunta(k, r.choice(LISTA[k][0]))
        largo += len(p) + len(s) + 4
        if largo > E.CONTEXTO + 1: return t
        t.append((p, s))


def lote(r, cuantos, prudente=False):
    x, y = torch.zeros(cuantos, E.CONTEXTO, dtype=torch.long), torch.full((cuantos, E.CONTEXTO), -100)
    for i in range(cuantos):
        s, mira = "", []
        for p, c in charla(r, prudente): s += f"—{p}\n—"; mira += [0] * (len(p) + 3); s += c + "\n"; mira += [1] * (len(c) + 1)
        z = [num[c] for c in s]; n = len(z) - 1; x[i, :n] = torch.tensor(z[:-1]); y[i, :n] = torch.tensor([v if m else -100 for v, m in zip(z[1:], mira[1:])])
    return x, y


@torch.no_grad()
def contesta(m, preguntas, antes="", tope=40):
    """Las respuestas, eligiendo siempre la letra favorita, y la probabilidad que les daba. Van juntas las que miden lo mismo."""
    textos = [(f"{antes}—{p}\n—" if isinstance(p, str) else p[0])[-(E.CONTEXTO - tope):] for p in preguntas]; r, prob = [""] * len(textos), [1.] * len(textos); juntas = collections.defaultdict(list)
    for i, s in enumerate(textos): juntas[len(s)].append(i)
    for vivas in juntas.values():
        entra = torch.tensor([[num[c] for c in textos[i]] for i in vivas]); K, V, p, acaba = [None] * E.CAPAS, [None] * E.CAPAS, 0, [False] * len(vivas)
        for _ in range(tope):
            x = m.letra(entra) + m.lugar(torch.arange(p, p + entra.shape[1])); p += entra.shape[1]
            for l, b in enumerate(m.bloques):
                B, L, _ = x.shape; q, k, v = (z.view(B, L, E.CABEZAS, -1).transpose(1, 2) for z in b.qkv(b.norma1(x)).chunk(3, -1))
                K[l] = k if K[l] is None else torch.cat([K[l], k], 2); V[l] = v if V[l] is None else torch.cat([V[l], v], 2)
                x = x + b.sale(F.scaled_dot_product_attention(q, K[l], V[l], is_causal=L > 1).transpose(1, 2).reshape(B, L, -1)); x = x + b.baja(F.relu(b.sube(b.norma2(x))))
            v, k = m.final(m.norma(x[:, -1])).softmax(-1).max(-1); entra = k[:, None]
            for j, i in enumerate(vivas):
                if acaba[j]: continue
                prob[i] *= v[j].item(); c = abc[k[j]]; acaba[j] = c == "\n"; r[i] += "" if acaba[j] else c
            if all(acaba): break
    return r, prob


def examen(m, cuantas=200, semilla=5, vistas=False):
    """Aciertos en cada clase de pregunta, con palabras que no ha visto al aprender (o que sí, con vistas=True)."""
    m.eval(); r = random.Random(semilla); n = {}
    for k in PREG:
        ws = r.sample(LISTA[k][not vistas], min(cuantas, len(LISTA[k][not vistas]))); ps = [pregunta(k, w) for w in ws]; c, _ = contesta(m, [p for p, _ in ps]); n[k] = sum(a == b for a, (_, b) in zip(c, ps)) / len(ps)
    c, _ = contesta(m, [f"¿Quién es {q}?" for q in QUIEN]); n["quien"] = sum(a == b for a, b in zip(c, QUIEN.values())) / len(c)
    ps = []
    for _ in range(cuantas // 2):
        y = nombre(r, not vistas); s = f"—Me llamo {y}.\n—Mucho gusto, {y}.\n"
        for _ in range(r.randint(0, 2)): p, a = pregunta(k := r.choice(list(PREG)), r.choice(LISTA[k][0])); s += f"—{p}\n—{a}\n"
        ps.append((s + "—¿Cómo me llamo?\n—", f"Te llamas {y}."))
    c, _ = contesta(m, ps); n["llamo"] = sum(a == b for a, (_, b) in zip(c, ps)) / len(c)
    m.train(); return {k: round(v, 3) for k, v in n.items()}


@torch.no_grad()
def olvida(m):
    """Cuánto se equivoca ahora con el final del Quijote: lo mismo que mide entrena.py."""
    m.eval(); z = torch.tensor([num[c] for c in texto])[int(len(texto) * .95):]; azar = torch.Generator().manual_seed(1); s = 0
    for _ in range(12):
        i = torch.randint(len(z) - 257, (16,), generator=azar); s += F.cross_entropy(m(torch.stack([z[j:j + 256] for j in i])).float().reshape(-1, len(abc)), torch.stack([z[j + 1:j + 257] for j in i]).reshape(-1)).item() / 12
    m.train(); return round(s, 3)


def main(pasos=3000, desde=AQUI / "quijote.pt", sale=AQUI / "responde.pt", prudente=False, ritmo=1e-3, mide=(0, 100, 300, 600, 1000, 2000, 3000)):
    torch.manual_seed(7); r = random.Random(7); m = W.abre(desde)[0] if desde else E.Modelo(len(abc)); m.train(); t0 = time.time(); h, ya, medio = [], 0, sale.with_suffix(".medio")
    opt = torch.optim.AdamW(m.parameters(), ritmo, betas=(.9, .98), weight_decay=.05, fused=True)
    if medio.exists(): g = torch.load(medio, weights_only=False); m.load_state_dict(g["m"]); opt.load_state_dict(g["opt"]); r.setstate(g["r"]); torch.set_rng_state(g["azar"]); h, ya = g["h"], g["paso"]      # si se cortó, sigue
    for p in range(ya, pasos + 1):
        if p > ya and p % 200 == 0: torch.save(dict(m=m.state_dict(), opt=opt.state_dict(), r=r.getstate(), azar=torch.get_rng_state(), h=h, paso=p), medio)
        if p in mide or p == pasos: h = [x for x in h if x["paso"] != p] + [dict(paso=p, olvida=olvida(m), **examen(m))]; print(h[-1], round(time.time() - t0), "s", flush=True); torch.save(dict(pesos=m.state_dict(), abc=abc), sale)
        for g in opt.param_groups: g["lr"] = ritmo * min(1, (p + 1) / 100) * (.05 + .95 * .5 * (1 + math.cos(math.pi * p / pasos)))
        x, y = lote(r, 16, prudente)
        with torch.autocast("cpu", dtype=torch.bfloat16): z = m(x)
        f = F.cross_entropy(z.float().reshape(-1, len(abc)), y.reshape(-1)); opt.zero_grad(); f.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1); opt.step()
    medio.unlink(missing_ok=True); return h


if __name__ == "__main__":
    nom = "prudente" if "--prudente" in OPC else "decero" if "--desde-cero" in OPC else "responde"; pasos = next((int(o) for o in OPC if o.isdigit()), 800 if nom == "prudente" else 3000)
    sale = f"practica-{pasos}" if "--corto" in OPC else nom
    h = main(pasos, desde=None if nom == "decero" else AQUI / ("responde.pt" if nom == "prudente" else "quijote.pt"), sale=AQUI / f"{sale}.pt", prudente=nom == "prudente", ritmo=2e-3 if nom == "decero" else 5e-4 if nom == "prudente" else 1e-3)
    (AQUI / f"{sale}.json").write_text(json.dumps(h, indent=1))
