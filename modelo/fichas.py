#!/usr/bin/env python3
"""Aprende las fichas del capítulo 6 con el Quijote: une, una y otra vez, la pareja que más sale. → datos/fichas.json

    python3 modelo/fichas.py            (unos segundos; no hace falta PyTorch… salvo que lee el texto con entrena.py)

Es el método de siempre (byte pair encoding), empezando por letras en lugar de por bytes. Una ficha nunca cruza de una palabra a otra,
y el espacio va pegado a la palabra que viene detrás, como en los repartidores de verdad.
"""
import json, pathlib, re, sys
from collections import Counter, defaultdict
sys.argv = sys.argv[:1]; AQUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI))
import entrena as E
UNIONES, LETRA = 4000, "A-Za-zÁÉÍÓÚÜÑáéíóúüñ"
TROZOS = re.compile(rf" ?[{LETRA}]+| ?[^\s{LETRA}]+|\s")


def aprende(texto, cuantas):
    trozos = Counter(TROZOS.findall(texto)); W, F = [list(t) for t in trozos], list(trozos.values())
    parejas, donde = Counter(), defaultdict(set)
    for i, w in enumerate(W):
        for p in zip(w, w[1:]): parejas[p] += F[i]; donde[p].add(i)
    largo, uniones = sum(len(w) * f for w, f in zip(W, F)), []; largos = [largo]
    for _ in range(cuantas):
        p, veces = max(parejas.items(), key=lambda z: (z[1], z[0])); uniones.append([*p, veces])
        for i in list(donde[p]):                                        # solo cambian las palabras que tienen esa pareja
            w, r, j = W[i], [], 0
            while j < len(w):
                junta = j + 1 < len(w) and (w[j], w[j + 1]) == p; r.append(w[j] + w[j + 1] if junta else w[j]); j += 2 if junta else 1
            for x in zip(w, w[1:]): parejas[x] -= F[i]
            for x in zip(r, r[1:]): parejas[x] += F[i]; donde[x].add(i)
            largo -= (len(w) - len(r)) * F[i]; W[i] = r
        del parejas[p], donde[p]; largos.append(largo)
    return uniones, largos


if __name__ == "__main__":
    texto = E.lee_texto(); assert "".join(TROZOS.findall(texto)) == texto
    uniones, largos = aprende(texto, UNIONES)
    (AQUI.parent / "datos/fichas.json").write_text(json.dumps(dict(abc="".join(sorted(set(texto))), letras=len(texto), uniones=uniones, largos=largos), ensure_ascii=False, separators=(",", ":")), "utf-8")
    print(len(uniones), "uniones ·", [(a + b).replace(" ", "␣") for a, b, _ in uniones[:12]])
