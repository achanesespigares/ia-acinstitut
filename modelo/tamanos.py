#!/usr/bin/env python3
"""El mismo entrenamiento con modelos más pequeños: modelo/tamanos.json (capítulo 10).

    python3 modelo/tamanos.py /tmp/tamanos            (los tres anchos, uno detrás de otro)
    python3 modelo/tamanos.py /tmp/tamanos 96         (solo uno; los que ya están en la carpeta no se repiten)

Solo cambia el ancho: cuántos números lleva cada letra. El del libro, de 192, ya está en entrenamiento.json.
"""
import json, pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent; carpeta = pathlib.Path(sys.argv[1]); piden = [int(a) for a in sys.argv[2:]]; sys.argv = sys.argv[:1]; sys.path.insert(0, str(AQUI)); import entrena as E
ANCHOS = (24, 48, 96); ficha = lambda a: carpeta / str(a) / "cuenta.json"
for a in piden or ANCHOS:
    if ficha(a).exists(): continue
    ficha(a).parent.mkdir(parents=True, exist_ok=True); E.ANCHO = a; ficha(a).write_text(json.dumps(E.main(ficha(a).parent)))
if all(ficha(a).exists() for a in ANCHOS):
    todos = [(a, json.loads(ficha(a).read_text())) for a in ANCHOS] + [(192, json.loads((AQUI / "entrenamiento.json").read_text()))]
    r = [dict(ancho=a, parametros=c["parametros"], historia=c["historia"]) for a, c in todos]; (AQUI / "tamanos.json").write_text(json.dumps(r, indent=1))
    for x in r: print(x["ancho"], x["parametros"], x["historia"][-1])
