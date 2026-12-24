#!/usr/bin/env python3
"""Escribe con un modelo entrenado.

    python3 modelo/escribe.py "Sancho miró a su amo y"                       (con modelo/quijote.pt)
    python3 modelo/escribe.py "Hoy he salido" 0.8 modelo/mi_texto.pt         (temperatura y modelo)
"""
import pathlib, sys
import torch
principio, T, pt = (sys.argv[1:] + ["Sancho miró a su amo y", "0.8", ""][len(sys.argv) - 1:])[:3]; sys.argv = sys.argv[:1]
AQUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI)); import entrena as E


def abre(fichero):
    g = torch.load(fichero); m = E.Modelo(len(g["abc"])); m.load_state_dict(g["pesos"]); m.eval(); return m, g["abc"]


@torch.no_grad()
def escribe(m, abc, principio, cuantas=300, T=.8, semilla=1):
    num = {c: i for i, c in enumerate(abc)}; x = [num[c] for c in principio if c in num]; azar, n = torch.Generator().manual_seed(semilla), len(x)
    for _ in range(cuantas):
        p = (m(torch.tensor([x[-E.CONTEXTO:]]))[0, -1] / T).softmax(-1)       # las notas de la última letra, repartidas (capítulo 11)
        x.append(torch.multinomial(p, 1, generator=azar).item())
    return "".join(abc[i] for i in x[n:])


if __name__ == "__main__": print(principio + escribe(*abre(pt or AQUI / "quijote.pt"), principio, T=float(T)))
