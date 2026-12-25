#!/usr/bin/env python3
"""Ayuda a revisar el cuaderno vivo. No cambia nada: dice por dónde empezar.

  python3 herramientas/revisa.py            lo que se ha quedado viejo y lo que está a punto de llegar
  python3 herramientas/revisa.py --red      además, si los enlaces de las fuentes siguen abiertos
  python3 herramientas/revisa.py --hoy 2027-03-01    como si fuera otro día

Al revisar un archivo de datos/vivo/: se mira cada fuente, se corrige lo que haga falta, se pone la fecha
de hoy en «fecha» y, si ha cambiado algo que importe, se añade una línea arriba en cambios.json.
"""
import datetime as dt, json, pathlib, re, sys, urllib.request

R = pathlib.Path(__file__).resolve().parent.parent
VIVO, VIEJO, PRONTO = R / "datos" / "vivo", 31, 60
MESES = {m: i for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(), 1)}
hoy = dt.date.fromisoformat(sys.argv[sys.argv.index("--hoy") + 1]) if "--hoy" in sys.argv else dt.date.today()
f = dt.date.fromisoformat


def lee(n):
    return json.loads((VIVO / n).read_text("utf-8"))


def enlaces(x):
    if isinstance(x, dict):
        return ({x["u"]} if isinstance(x.get("u"), str) else set()).union(*map(enlaces, x.values()))
    return set().union(*map(enlaces, x)) if isinstance(x, list) else set()


print(f"Hoy: {hoy}\n\nDatos del cuaderno vivo")
for p in sorted(VIVO.glob("*.json")):
    d = (hoy - f(lee(p.name)["fecha"])).days
    print(f"  {'VIEJO ' if d > VIEJO else 'bien  '}{p.name:20} hace {d} días")

print("\nNotas «Con fecha» de los capítulos")
for p in sorted((R / "capitulos").glob("*.md")):
    F = [dt.date(int(a), MESES[m], int(d)) for d, m, a in re.findall(r"Con fecha: (\d+) de (\w+) de (\d{4})", p.read_text("utf-8"))]
    if F:
        d = (hoy - min(F)).days
        print(f"  {'VIEJO ' if d > VIEJO else 'bien  '}{p.name:20} {len(F)} nota{'s' if len(F) > 1 else ''}, la más antigua de hace {d} días")

print(f"\nLlega en los próximos {PRONTO} días")
A = [(f(n["desde"]), "empieza a aplicarse «" + n["corto"] + "»") for n in lee("normas.json")["normas"]] + [(f(v["b"]), "retiran " + v["n"]) for v in lee("vidas.json")["vidas"]]
L = sorted(x for x in A if 0 <= (x[0] - hoy).days <= PRONTO)
print("\n".join(f"  {d}  {t}" for d, t in L) or "  nada con fecha")

usados, ido = {m["n"] for m in lee("modelos.json")["modelos"]}, [v for v in lee("vidas.json")["vidas"] if f(v["b"]) <= hoy]
for v in ido:
    if v["n"] in usados:
        print(f"  OJO: {v['n']} sigue en modelos.json y ya está retirado")

if "--red" in sys.argv:
    print("\nEnlaces de las fuentes")
    for u in sorted(set().union(*(enlaces(lee(p.name)) for p in VIVO.glob("*.json")))):
        try:
            c = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).status
        except urllib.error.HTTPError as e:
            c = e.code
        except Exception as e:
            c = type(e).__name__
        # algunos sitios oficiales no contestan a los programas (202, 403) o cortan a veces: esos se abren a mano
        print(f"  {'bien  ' if c == 200 else 'ROTO  ' if c in (404, 410) else 'MANO  '}{c}  {u[:110]}")
