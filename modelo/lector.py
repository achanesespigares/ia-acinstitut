#!/usr/bin/env python3
"""Enseña al modelo del capítulo 12 a contestar con notas y a pedir herramientas: modelo/lector.pt (capítulos 18 y 19).

    python3 modelo/lector.py                 (4.000 pasos desde modelo/responde.pt: unos veinte minutos)
    python3 modelo/lector.py --mide          (solo las medidas: modelo/lector.json y datos/lector.json)

Todo va en la misma ventana de 256 letras. Una nota es una línea que empieza por «Nota:». Cuando no tiene el dato, no contesta:
escribe «Busco «…».» o «Cuento «…».», un programa hace el trabajo, le pone la respuesta como otra nota y le devuelve el turno.
Los datos de las prácticas son frases sin sentido, hechas con trozos del Quijote y nombres inventados: solo puede aprender a leer.
El modelo publicado hizo los primeros 600 pasos con menos notas parecidas en las prácticas: si lo repites, saldrán números algo distintos.
"""
import collections, json, math, pathlib, random, re, sys, time, unicodedata
AQUI = pathlib.Path(__file__).resolve().parent; OPC = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, str(AQUI))
import torch, torch.nn.functional as F
import responde as R, entrena as E, escribe as W
num, abc = R.num, R.abc; vale = lambda s: all(c in num for c in s); Mayus = lambda s: s[0].upper() + s[1:] if s[0].upper() in num else s
NUM = R.NUM + "once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte".split()
DIAS = "lunes martes miércoles jueves viernes sábado domingo".split(); HORAS = ["las " + h for h in NUM[2:13]] + ["la una"]
_t = R.texto[:int(len(R.texto) * .95)]
COSA = sorted({(a, b) for a, b in re.findall(r"\b(el|la) ([a-záéíóúñü]{3,10})\b", _t) if R.cuenta[b] >= 6 and b in R.UNO})
FRASE = sorted({f for f in re.findall(r"\b((?:un|una|el|la|los|las|mi|su) [a-záéíóúñü]+(?: [a-záéíóúñü]+){1,4})(?=[,.;:?!])", _t) if 8 <= len(f) <= 30 and len(f.split()[-1]) > 3})
SITIO = [f for f in FRASE if len(f) <= 24]; SIL = "ba be bi bo ca ce co cu da de do fa fe ga go gue ja la le li lo ma me mi mo na ne no pa pe pi que ra re ri ro sa se so ta te ti to va ve vi za zo bra cre dro fle gri plo tra bla".split()


def nombre(r, examen=False):
    """Persona, palabra con mayúscula o nombre inventado: así aprende a copiar y no una lista."""
    a = r.random()
    if a < .3: n = r.choice((R.GENTE_E if examen else R.GENTE_A) + (R.OTROS_E if examen else R.OTROS_A))
    elif a < .5: n = Mayus(r.choice(R.LISTA["reves"][examen]))
    else: n = Mayus("".join(r.choice(SIL) for _ in range(r.randint(2, 4))) + r.choice(["", "", "n", "s", "r", "l"]))
    return n if vale(n) and n[0].isupper() and n not in R.QUIEN else nombre(r, examen)
def cosa(r, como=None): a, b = como.split()[:2] if como else r.choice(COSA); return f"{a} {b}" + (f" de {r.choice([nombre(r), ' '.join(r.choice(COSA))])}".replace("de el ", "del ") if como or r.random() < .4 else "")


def dato(r, examen=False, tipo=None, como=None):
    """Un dato: lo que dice la nota, la pregunta, la respuesta y de qué va (lo que habría que buscar)."""
    k = tipo or r.choice(["quien", "quien", "cual", "cual", "donde", "cuando"])
    if k == "quien" and (como or r.random() < .35): c, n = cosa(r, como), nombre(r, examen); return f"{Mayus(c)} es {n}.", f"¿Quién es {c}?", n + ".", c, None
    if k == "quien": n = nombre(r, examen); y = r.choice(FRASE); return f"{n} es {y}.", f"¿Quién es {n}?", Mayus(y) + ".", n, None
    c = cosa(r, como)
    if k == "cual": y = nombre(r, examen) if r.random() < .6 else r.choice(FRASE); return f"{Mayus(c)} es {y}.", f"¿Cuál es {c}?", Mayus(y) + ".", c, y if " " not in y else None
    if k == "donde": y = r.choice(SITIO); return f"{Mayus(c)} está en {y}.", f"¿Dónde está {c}?", f"En {y}.", c, None
    y = "el " + r.choice(DIAS) + (" a " + r.choice(HORAS) if r.random() < .5 else ""); return f"{Mayus(c)} es {y}.", f"¿Cuándo es {c}?", Mayus(y) + ".", c, None


def otros(r, d, n):
    """Notas que no son la que hace falta; a veces se parecen mucho: «la capital de Francia» y «la capital de Italia»."""
    return [dato(r, como=d[3] if d[3][:3] in ("el ", "la ") and r.random() < .4 else None) for _ in range(n)]
def episodio(r):
    """Trozos (texto, ¿se corrige?)."""
    a = r.random(); t = []; nota = lambda s: t.append((f"Nota: {s}\n", 0)); pide = lambda p: t.append((f"—{p}\n—", 0)); dice = lambda s: t.append((s + "\n", 1)); sigue = lambda: t.append(("—", 0))
    if a < .36:                                                                         # la respuesta está en las notas
        D = [dato(r)]; D += otros(r, D[0], r.choice([0, 1, 1, 2, 2, 3])); r.shuffle(D)
        for d in D: nota(d[0])
        for d in r.sample(D, min(len(D), r.choice([1, 1, 2]))): pide(d[1]); dice(d[2])
    elif a < .66:                                                                       # no está: la busca
        d = dato(r); D = [d] + otros(r, d, r.choice([0, 0, 1, 2])); r.shuffle(D)
        for x in otros(r, d, r.choice([0, 0, 0, 1, 2])): nota(x[0])
        pide(d[1]); dice(f"Busco «{d[3]}»."); hay = r.random() < .6
        if hay: [nota(x[0]) for x in D]
        elif r.random() < .3: nota("nada.")
        else: [nota(x[0]) for x in otros(r, d, r.choice([1, 1, 2]))]
        sigue(); dice(d[2] if hay else "No lo sé.")
    elif a < .73: w = r.choice(R.PAL) + r.choice(["", "", "mente", "mento", "ísimo", "cito"]); w = w[:20]; pide(f"¿Cuántas letras tiene «{w}»?"); dice(f"Cuento «{w}»."); nota(NUM[len(w)] + "."); sigue(); dice(Mayus(NUM[len(w)]) + ".")
    elif a < .84:                                                                       # dos herramientas, una detrás de otra
        d = dato(r, tipo="cual")
        while not d[4]: d = dato(r, tipo="cual")
        pide(f"¿Cuántas letras tiene {d[3]}?"); dice(f"Busco «{d[3]}»."); D = [d] + [dato(r) for _ in range(r.choice([0, 0, 1]))]; r.shuffle(D); [nota(x[0]) for x in D]; sigue(); dice(f"Cuento «{d[4]}»."); nota(NUM[len(d[4])] + "."); sigue(); dice(Mayus(NUM[len(d[4])]) + ".")
    else:                                                                               # lo de antes, para que no lo olvide
        for p, s in R.charla(r)[:r.randint(1, 4)]:
            if "Cuántas letras" not in p: pide(p); dice(s)
    return t


def lote(r, cuantos):
    x, y = torch.zeros(cuantos, E.CONTEXTO, dtype=torch.long), torch.full((cuantos, E.CONTEXTO), -100)
    for i in range(cuantos):
        s, mira = "", []
        while True:
            e = [z for z in episodio(r)]; n = sum(len(a) for a, _ in e)
            if len(s) + n > E.CONTEXTO + 1:
                if s: break
                continue
            for a, m in e: s += a; mira += [m] * len(a)
        z = [num.get(c, 0) for c in s]; n = len(z) - 1; x[i, :n] = torch.tensor(z[:-1]); y[i, :n] = torch.tensor([v if m else -100 for v, m in zip(z[1:], mira[1:])])
    return x, y


VACIAS = set("el la los las un una unos unas de del en es al a y que se su por con para esta quien cual donde cuando como cuantas letras tiene".split())
claves = lambda s: [w for w in re.findall(r"[a-zñü]+", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn" or c == "\u0303").replace("n\u0303", "ñ")) if w not in VACIAS]
def busca(B, q, cuantas=2):
    """Las notas que más palabras comparten con lo que se busca; las palabras raras pesan más."""
    df = collections.Counter(w for n in B for w in set(claves(n))); P = [(sum(math.log(1 + len(B) / df[w]) for w in set(claves(q)) if w in claves(n)), -i, n) for i, n in enumerate(B)]
    return [n for p, _, n in sorted(P, reverse=True)[:cuantas] if p > 0]


def trabaja(m, pregunta, notas=(), B=(), pasos=5, cuantas=2):
    """El bucle del agente: el modelo escribe; si pide una herramienta, se le da la nota y sigue. Devuelve lo que ha ido haciendo."""
    s = "".join(f"Nota: {n}\n" for n in notas) + f"—{pregunta}\n—"; H = []
    for _ in range(pasos):
        (r,), (p,) = R.contesta(m, [(s,)], tope=48); H.append((r, round(p, 3))); b, c = re.fullmatch(r"Busco «(.+)»\.", r), re.fullmatch(r"Cuento «(.+)»\.", r)
        if not b and not c: break
        N = (busca(B, b[1], cuantas) or ["nada."]) if b else [(NUM[len(c[1])] if len(c[1]) < 21 else "muchas") + "."]
        s += r + "\n" + "".join(f"Nota: {n}\n" for n in N) + "—"; H.append(N)
    return H


def examen(m, n=150, semilla=5):
    m.eval(); r = random.Random(semilla); S = {}; igual = lambda a, b: a == b
    for k in ("quien", "cual", "donde", "cuando"):
        for c in (1, 3):
            P = []
            for _ in range(n): D = [dato(r, True) for _ in range(c - 1)] + [dato(r, True, k)]; d = D[-1]; r.shuffle(D); P.append(("".join(f"Nota: {x[0]}\n" for x in D) + f"—{d[1]}\n—", d[2]))
            P = [p for p in P if len(p[0]) <= E.CONTEXTO - 48]; a, _ = R.contesta(m, [(p[0],) for p in P], tope=48); S[f"{k}-{c}"] = round(sum(map(igual, a, [p[1] for p in P])) / len(P), 3)
    D = [dato(r, True) for _ in range(n)]; a, _ = R.contesta(m, [d[1] for d in D], tope=48); S["pide"] = round(sum(x == f"Busco «{d[3]}»." for x, d in zip(a, D)) / n, 3)
    a, _ = R.contesta(m, [(f"—{d[1]}\n—Busco «{d[3]}».\nNota: nada.\n—",) for d in D]); S["nada"] = round(sum(x == "No lo sé." for x in a) / n, 3)
    a, _ = R.contesta(m, [(f"—{d[1]}\n—Busco «{d[3]}».\nNota: {otros(r, d, 1)[0][0]}\n—",) for d in D]); S["ajena"] = round(sum(x == "No lo sé." for x in a) / n, 3)
    ok = 0
    for _ in range(60):
        d = next(d for d in iter(lambda: dato(r, True, "cual"), 0) if d[4]); ok += trabaja(m, f"¿Cuántas letras tiene {d[3]}?", B=[d[0]] + [dato(r, True)[0] for _ in range(20)], cuantas=1)[-1][0] == Mayus(NUM[len(d[4])]) + "."
    S["dos"] = round(ok / 60, 3); v = R.examen(m, 100); S.update({"antes-" + k: v[k] for k in ("empieza", "plural", "reves", "quien", "llamo")}); m.train(); return S


def main(pasos=4000, ritmo=1e-3, mide=(0, 200, 500, 1000, 2000, 3000)):
    torch.manual_seed(7); r = random.Random(7); m = W.abre(AQUI / "responde.pt")[0]; m.train(); t0 = time.time(); h, ya, medio, sale = [], 0, AQUI / "lector.medio", AQUI / "lector.pt"
    opt = torch.optim.AdamW(m.parameters(), ritmo, betas=(.9, .98), weight_decay=.05, fused=True)
    if medio.exists(): g = torch.load(medio, weights_only=False); m.load_state_dict(g["m"]); opt.load_state_dict(g["opt"]); r.setstate(g["r"]); torch.set_rng_state(g["azar"]); h, ya = g["h"], g["paso"]
    for p in range(ya, pasos + 1):
        if p > ya and p % 200 == 0: torch.save(dict(m=m.state_dict(), opt=opt.state_dict(), r=r.getstate(), azar=torch.get_rng_state(), h=h, paso=p), medio)
        if p in mide or p == pasos: h = [x for x in h if x["paso"] != p] + [dict(paso=p, **examen(m))]; print(h[-1], round(time.time() - t0), "s", flush=True); torch.save(dict(pesos=m.state_dict(), abc=abc), sale)
        for g in opt.param_groups: g["lr"] = ritmo * min(1, (p + 1) / 100) * (.05 + .95 * .5 * (1 + math.cos(math.pi * p / pasos)))
        x, y = lote(r, 16)
        with torch.autocast("cpu", dtype=torch.bfloat16): z = m(x)
        f = F.cross_entropy(z.float().reshape(-1, len(abc)), y.reshape(-1)); opt.zero_grad(); f.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1); opt.step()
    medio.unlink(missing_ok=True); (AQUI / "lector.json").write_text(json.dumps(h, indent=1))


if __name__ == "__main__" and "--mide" not in OPC: main(next((int(o) for o in OPC if o.isdigit()), 4000))
