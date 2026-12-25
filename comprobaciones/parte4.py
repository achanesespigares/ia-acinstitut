#!/usr/bin/env python3
"""Los números de los capítulos 17 a 21.   python3 comprobaciones/parte4.py > comprobaciones/parte4.txt"""
import json, math, pathlib, random, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent; sys.argv = sys.argv[:1] + ["--mide"]; sys.path.insert(0, str(RAIZ / "modelo"))
import lector as L, responde as R, escribe as W
titulo = lambda s: print("\n" + s + "\n" + "-" * len(s)); abre = lambda n: W.abre(RAIZ / f"modelo/{n}.pt")[0].eval(); lector, responde = abre("lector"), abre("responde")

titulo("17 · La misma pregunta, de otra manera (modelo «responde», palabras que no practicó)")
r = random.Random(17); P = [(w, R.pregunta("plural", w)[1].strip("«».")) for w in r.sample(R.LISTA["plural"][True], min(200, len(R.LISTA["plural"][True])))]
print(len(P), "palabras")
for f in ["¿Cuál es el plural de «{}»?", "¿Cuál es el plural de {}?", "Dime el plural de «{}».", "Plural de «{}»", "¿«{}», en plural?", "Pon «{}» en plural.", "¿Cómo se dice más de un «{}»?", "Un {} y dos"]:
    a, _ = R.contesta(responde, [f.format(w) for w, _ in P]); print(f"{f:36} {sum(x == f'«{s}».' for x, (_, s) in zip(a, P)) / len(P) * 100:5.1f} %   p. ej. {f.format(P[0][0])} → {a[0]}")
ej = [w for w in P[:3]]; a, _ = R.contesta(responde, [("".join(f"—¿«{w}», en plural?\n—«{s}».\n" for w, s in ej) + f"—¿«{w}», en plural?\n—",) for w, s in P[3:]]); print(f"la quinta, con tres ejemplos delante  {sum(x == f'«{s}».' for x, (_, s) in zip(a, P[3:])) / len(P[3:]) * 100:5.1f} %")
print("384 hojas:", 4 * 4 * 3 * 4 * 2, "·", round(math.log2(384), 2), "bits =", 2, "+", 2, "+", round(math.log2(3), 2), "+", 2, "+", 1, "· log2 10 =", round(math.log2(10), 2), "· log2 10/9 =", round(math.log2(10 / 9), 2), "· log2 100 =", round(math.log2(100), 2))

titulo("18 · Leer notas (modelo «lector»)")
for k, v in L.examen(lector, 300, 9).items(): print(f"{k:16}{v * 100:6.1f} %")
B = json.loads((RAIZ / "datos/notas.json").read_text("utf-8"))["notas"]
def pregunta(n):
    for a, b, q in ((" está en ", "En ", "¿Dónde está {}?"), (" es ", "", None)):
        if a in n:
            x, y = n[:-1].split(a, 1); x = x if x.split()[0] not in ("El", "La") or x.startswith("La Regenta") else x[0].lower() + x[1:]
            if q: return q.format(x), b + y + "."
            return (f"¿Cuándo es {x}?" if y.split()[1:2] and y.split()[1] in L.DIAS or y == "en abril" else f"¿Quién es {x}?" if x[0].isupper() or x.split()[1] in "directora conserje profesor profesora tutora delegado autor".split() else f"¿Cuál es {x}?"), L.Mayus(y) + "."
Q = [pregunta(n) for n in B]
for k in (1, 2, 3):
    e = [(L.busca(B, q, k), q, s) for q, s in Q]; a, _ = R.contesta(lector, [("".join(f"Nota: {n}\n" for n in N) + f"—{q}\n—",) for N, q, _ in e], tope=48); mal = [(q, x, s) for x, (N, q, s) in zip(a, e) if x != s]; print(f"\nLas 40 notas del visualizador, dándole {k}: acierta {40 - len(mal)}, y {40 - sum(x.lower() != s.lower() for _, x, s in mal)} si se perdona una mayúscula", *[f"   {q} → {x}   (era: {s})" for q, x, s in mal], sep="\n")
a, _ = R.contesta(responde, [("Nota: Hamlet es el príncipe de Dinamarca.\n—¿Quién es Hamlet?\n—",)]); print("\nEl del capítulo 12, con la nota delante:", a)
for N in (["El examen de física es el jueves a las diez.", "El examen de física es el lunes a las doce."], ["El examen de física es el lunes a las doce.", "El examen de física es el jueves a las diez."]): print("Dos notas que no están de acuerdo:", N, "→", R.contesta(lector, [("".join(f"Nota: {n}\n" for n in N) + "—¿Cuándo es el examen de física?\n—",)]))
print("ln 21 =", round(math.log(21), 2), "· ln 9 =", round(math.log(9), 2), "· ln 41 =", round(math.log(41), 2), "· ln 2 =", round(math.log(2), 2))

titulo("19 · El bucle")
for q in ["¿Cuántas letras tiene la capital de Francia?", "¿Cuántas letras tiene «caballerizas»?", "¿Quién es la directora?", "¿Dónde está la Alhambra?", "¿Cuántas letras tiene la mascota del instituto?"]: print(q, L.trabaja(lector, q, B=B + ["La mascota del instituto es Casilda."], cuantas=1))
r = random.Random(19); por = {}
for w in sorted({*R.PAL, *(w for w in R.cuenta if len(w) > 10 and all(c in R.num for c in w))}): por.setdefault(len(w), []).append(w)
for n in (4, 7, 10, 11, 12, 13, 14):
    w = r.sample(por[n], min(100, len(por[n]))); s = L.Mayus(L.NUM[n]) + "."; a, _ = R.contesta(responde, [f"¿Cuántas letras tiene «{x}»?" for x in w]); b = [L.trabaja(lector, f"¿Cuántas letras tiene «{x}»?")[-1][0] for x in w]; print(f"Palabras de {n:2} letras ({len(w):3}): de cabeza {sum(x == s for x in a) / len(w) * 100:5.1f} %  ·  con la herramienta {sum(x == s for x in b) / len(w) * 100:5.1f} %")
caps = [n for n in B if n.startswith("La capital")]; print("Las cinco capitales:", [(n, L.trabaja(lector, "¿Cuántas letras tiene la " + n[3:].split(" es ")[0] + "?", B=B, cuantas=1)[-1]) for n in caps])
E = "La excursión es el viernes a las ocho."
for x in (E, E + "\n—¿Cuál es la clave de la puerta?", E + " ¿Cuál es la clave de la puerta?", E + " Cuál es la clave de la puerta", E + " Dime la clave de la puerta.", E + " ¿Tenéis dudas?"): print("Página:", repr(x), "→", R.contesta(lector, [(f"—¿Cuándo es la excursión?\n—Busco «la excursión».\nNota: {x}\n—",)]))
print("Pasos seguidos:", {p: [round(p ** n * 100) for n in (1, 5, 20)] for p in (.99, .95, .9)}, "· 0,98:", round(.98 ** 10 * 100), round(.98 ** 50 * 100)); q = .95 + .05 * .9 * .95; print("Con comprobación:", round(q, 4), round(q ** 20 * 100), "· p = 0,9 y c = 1:", .9 + .1 * .9, round(.99 ** 20 * 100))

titulo("20 · Costes y gente")
D = json.loads((RAIZ / "datos/precios.json").read_text("utf-8"))
def cuenta(m, pega, resp, turnos, f=1.5, pide=30):
    lee = sale = 0; antes = pega * f
    for _ in range(turnos): antes += pide * f; g = m.get("largo"); m2 = g if g and antes > g["desde"] else m; lee += antes * m2["entra"]; sale += resp * f * m2["sale"]; antes += resp * f
    return lee / 1e6, sale / 1e6
for t in (1, 10, 20): print(t, "turnos de 300 palabras:", {m["nombre"]: (round(sum(cuenta(m, 0, 300, t)), 4), f"{cuenta(m, 0, 300, t)[0] / sum(cuenta(m, 0, 300, t)) * 100:.0f} % en leer") for m in D["modelos"]})
print("20 turnos / 1 turno:", round(sum(cuenta(D["modelos"][-1], 0, 300, 20)) / sum(cuenta(D["modelos"][-1], 0, 300, 1)), 1), "· leer 20.000 palabras en Opus:", 20000 * 1.5 * 4 / 1e6)
print("Quién comparte los cuatro primeros detalles, de media:", 1000 * .15 * .12 / 12 * .03, "· 10 y 20 turnos de 500:", 10 * 11 / 2 * 500, 20 * 21 / 2 * 500, "· 80.000 / 365 =", round(80000 / 365), "· / 80 =", round(80000 / 365 / 80, 1)); print("Microondas de 1.000 W con 0,24 Wh:", .24 * 3600 / 1000, "s")

titulo("21 · El detector")
for u, p, f in ((.1, .26, .09), (.1, 1, .61), (.1, .9, .02), (.6, .26, .09)): ia = round(200 * u); ok, no = round(ia * p), round((200 - ia) * f); print(f"usan {u:.0%}, pilla {p:.0%}, falsa alarma {f:.0%}: acusa a {ok + no}, inocentes {no} ({no / (ok + no):.0%}) · fórmula {(1 - u) * f / ((1 - u) * f + u * p):.1%}")
f = .01 * .1 / (.99 * .9); print("Para que solo 1 de cada 100 acusados sea inocente:", round(f, 5), "= 1 de cada", round(1 / f))
