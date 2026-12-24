#!/usr/bin/env python3
"""Las medidas de la parte III (capítulos 12 a 16). Escribe datos/clases.json, datos/examen.json, datos/arena.json y modelo/medidas.json.

    python3 modelo/examina.py                 (todo; necesita responde.pt, decero.pt, prudente.pt y practica-{500,600}.pt)
    python3 modelo/examina.py arena ventana   (solo esas partes)
"""
import collections, json, math, pathlib, random, re, sys
QUE = sys.argv[1:] or ["clases", "quien", "pareja", "filtrado", "ventana", "recuerda", "arena", "cambia"]; sys.argv = sys.argv[:1]
import torch, torch.nn.functional as F
AQUI = pathlib.Path(__file__).resolve().parent; DATOS = AQUI.parent / "datos"; sys.path.insert(0, str(AQUI)); import responde as R, entrena as E, escribe as W
def lee(f): return json.loads(f.read_text("utf-8")) if f.exists() else {}
def guarda(f, d): f.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")) if f.parent == DATOS else json.dumps(d, ensure_ascii=False, indent=1), "utf-8")
MED, EXA = lee(AQUI / "medidas.json"), lee(DATOS / "examen.json")
abre = lambda n: W.abre(AQUI / f"{n}.pt")[0].eval()
bien = lambda a, b: int(a == b)

if "clases" in QUE: guarda(DATOS / "clases.json", {n: json.loads((AQUI / f"{n}.json").read_text()) for n in ("responde", "decero", "practica-600")})

if "quien" in QUE:                                                                      # 36 que salen en sus ejemplos y 64 que no, mezclados
    r = random.Random(4); otros = r.sample(R.OTROS_E, 64); quien = [(p, a) for p, a in R.QUIEN.items()] + [(p, "No lo sé.") for p in otros]; r.shuffle(quien)
    for nom in ("responde", "prudente"):
        c, p = R.contesta(abre(nom), [f"¿Quién es {n}?" for n, _ in quien]); L = [[n, a, round(s, 4), int(a == b if b != "No lo sé." else False)] for (n, b), a, s in zip(quien, c, p)]
        if nom == "responde": EXA["quien"] = L
        sabe = [x for x, (_, b) in zip(L, quien) if b != "No lo sé."]; no = [x for x, (_, b) in zip(L, quien) if b == "No lo sé."]; calla = lambda L: sum(x[1] == "No lo sé." for x in L)
        MED[f"quien-{nom}"] = dict(sabidos=len(sabe), acierta=sum(x[3] for x in sabe), calla_sabiendo=calla(sabe), desconocidos=len(no), calla=calla(no), seguridad_sabidos=round(sum(x[2] for x in sabe) / len(sabe), 3), seguridad_otros=round(sum(x[2] for x in no) / len(no), 3), muy_seguro_y_mal=sum(x[2] >= .9 and x[1] != "No lo sé." for x in no), ejemplos=[x[:3] for x in no[:14]])
    guarda(DATOS / "examen.json", EXA)

if "pareja" in QUE:                                                                     # las mismas preguntas, con palabras nuevas, a dos modelos
    r = random.Random(9); P = [R.pregunta(k, w) for k in R.PREG for w in r.sample(R.LISTA[k][1], min(210 if k != "plural" else 160, len(R.LISTA[k][1])))]; r.shuffle(P); S = {}
    for nom in ("responde", "decero", "prudente", "practica-600", "practica-500"): c, _ = R.contesta(abre(nom), [p for p, _ in P]); S[nom] = [bien(a, b) for a, (_, b) in zip(c, P)]; MED[f"examen-{nom}"] = round(sum(S[nom]) / len(P), 4)
    EXA["pareja"] = dict(A=S["practica-600"], B=S["practica-500"]); guarda(DATOS / "examen.json", EXA)

if "filtrado" in QUE:                                                                   # palabras que ha practicado y palabras que no
    MED["filtrado"] = {n: {("vistas" if v else "nuevas"): R.examen(abre(n), 400, 5, v) for v in (True, False)} for n in ("responde", "decero", "practica-600")}

if "ventana" in QUE:                                                                    # error según cuántas letras tiene delante, con el final del libro
    m = abre("quijote"); z = torch.tensor([R.num[c] for c in R.texto])[int(len(R.texto) * .95):]; az = torch.Generator().manual_seed(2); i = torch.randint(len(z) - 257, (640,), generator=az); s = torch.zeros(256); a = torch.zeros(256)
    with torch.no_grad():
        for j in i.split(32):
            y = torch.stack([z[k + 1:k + 257] for k in j]); p = m(torch.stack([z[k:k + 256] for k in j])).float(); s += F.cross_entropy(p.transpose(1, 2), y, reduction="none").sum(0); a += (p.argmax(-1) == y).float().sum(0)
    tramo = lambda v, d, h: round((v[d:h].sum() / (h - d) / len(i)).item(), 3); T = [(0, 1), (1, 2), (3, 5), (7, 9), (14, 18), (28, 36), (56, 72), (112, 144), (200, 256)]; MED["ventana"] = [dict(letras=f"{d + 1}-{h}", error=tramo(s, d, h), acierta=tramo(a, d, h)) for d, h in T]

if "recuerda" in QUE:                                                                   # ¿cómo me llamo?, con más o menos conversación en medio
    m = abre("responde"); r = random.Random(8); P = collections.defaultdict(list)
    for _ in range(900):
        y = R.nombre(r, True); ini = f"—Me llamo {y}.\n—Mucho gusto, {y}.\n"; s = ini; k = r.randint(0, 4)
        for _ in range(k): p, a = R.pregunta(q := r.choice(list(R.PREG)), r.choice(R.LISTA[q][0])); s += f"—{p}\n—{a}\n"
        s += "—¿Cómo me llamo?\n—"
        if len(s) <= E.CONTEXTO - 40: P[k].append((s, f"Te llamas {y}."))
    MED["recuerda"] = {}
    for k, L in sorted(P.items()): c, _ = R.contesta(m, L); MED["recuerda"][k] = dict(veces=len(L), acierta=round(sum(bien(a, b) for a, (_, b) in zip(c, L)) / len(L), 3), letras=round(sum(len(s) for s, _ in L) / len(L)))
    c, p = R.contesta(m, ["¿Cómo me llamo?"]); MED["sin_decirlo"] = [c[0], round(p[0], 3)]

if "cambia" in QUE:                                                                     # cuánto se han movido los números al aprender a responder
    a, b = abre("quijote").state_dict(), abre("responde").state_dict(); n = sum(v.numel() for v in a.values()); d = sum(((a[k] - b[k]) ** 2).sum().item() for k in a) ** .5; t = sum((a[k] ** 2).sum().item() for k in a) ** .5; MED["cambia"] = dict(numeros=n, distancia=round(d / t, 3))

if "arena" in QUE:
    CONOCE = {p.lower() for p in re.findall(r"[^\W\d_]+", R.texto[:int(len(R.texto) * .95)])}; INI = ["Sancho", "El cura", "Aquella noche", "La duquesa", "Don Quijote", "El caballero", "Con esto,", "Y así,", "En esto,", "Señor,", "Finalmente,", "La doncella"]; T, LARGO = .8, 170; num, abc = R.num, R.abc
    fin = R.texto[int(len(R.texto) * .95):]; r = random.Random(3)
    limpio = lambda t: re.sub(r"\s+", " ", t).strip()
    def corta(t): t = limpio(t)[:LARGO]; return t[:t.rfind(" ")] + "…"
    existe = lambda t: round(sum(p.lower() in CONOCE for p in re.findall(r"[^\W\d_]+", t)) / max(1, len(re.findall(r"[^\W\d_]+", t))), 3)
    def tamano(f, ancho):                                                              # los modelos de otros tamaños del capítulo 10
        E.ANCHO = ancho; m = E.Modelo(len(abc)); g = torch.load(f); m.load_state_dict(g.get("pesos", g)); return m.eval()
    import premia as Q
    def escribe(m, ini, semilla): E.ANCHO = m.letra.weight.shape[1]; return "".join(abc[i] for i in Q.escribe(m, ini, 1, LARGO, T, torch.Generator().manual_seed(semilla))[0].tolist())
    cuenta = collections.defaultdict(collections.Counter); ent = R.texto[:int(len(R.texto) * .95)]
    for i in range(5, len(ent)): cuenta[ent[i - 5:i]][ent[i]] += 1
    def cinco(ini, semilla):
        a = random.Random(semilla); s = ini
        while len(s) < LARGO + 5: c = cuenta.get(s[-5:]); s += a.choices(list(c), [v ** (1 / T) for v in c.values()])[0] if c else " "
        return s
    TAM = {24: "5000", 48: "5000", 96: "5000"}; AU = []
    for w in TAM: m = tamano(AQUI / f"tamanos-{w}.pt", w); n = sum(p.numel() for p in m.parameters()); AU.append(dict(nombre=f"El de {n:,} números".replace(",", "."), textos=[corta(escribe(m, s, 100 + i)) for i, s in enumerate(INI)]))
    AU.append(dict(nombre="El de cinco letras", textos=[corta(cinco(s + " ", 100 + i)) for i, s in enumerate(INI)]))
    E.ANCHO = 192; m = abre("quijote"); AU.append(dict(nombre="El del libro (1.857.867)", textos=[corta(escribe(m, s, 100 + i)) for i, s in enumerate(INI)]))
    frases = [limpio(p) for p in fin.split("\n") if len(limpio(p)) > LARGO + 40]; trozos = []
    for p in r.sample(frases, len(frases)):
        q = re.split(r"(?<=[.;:?!]) ", p); s = " ".join(q[1:]) if len(q) > 2 else ""
        if len(s) > LARGO and s[0].isalpha(): trozos.append(corta(s[0].upper() + s[1:]))
        if len(trozos) == 12: break
    AU.append(dict(nombre="Miguel de Cervantes", textos=trozos))
    for a in AU: a["existen"] = [existe(t[:-1]) for t in a["textos"]]; print(a["nombre"], sum(a["existen"]) / 12, "\n  ", a["textos"][0], "\n  ", a["textos"][4])
    guarda(DATOS / "arena.json", dict(autores=AU))
guarda(AQUI / "medidas.json", MED); print(json.dumps(MED, ensure_ascii=False, indent=1))
