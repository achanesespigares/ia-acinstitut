#!/usr/bin/env python3
"""Pasa un modelo entrenado (modelo/quijote.pt) a lo que lee el navegador: datos/modelo/quijote.json y quijote.bin.

    python3 modelo/exporta.py                (el del Quijote)
    python3 modelo/exporta.py responde       (el que aprendió a responder; «prudente» es el del capítulo 15)

Cada número grande se guarda en un byte (de -127 a 127), con una escala por fila: ocupa cuatro veces menos.
Al final mide cuánto se pierde con eso, y guarda unos casos para que widgets/motor.mjs se compruebe contra Python.
"""
import json, pathlib, sys
import torch, torch.nn.functional as F
NOM = sys.argv[1] if len(sys.argv) > 1 else "quijote"; sys.argv = sys.argv[:1]; AQUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI))
import entrena as E
SAL = AQUI.parent / "datos/modelo"; SAL.mkdir(parents=True, exist_ok=True)
g = torch.load(AQUI / f"{NOM}.pt"); abc = g["abc"]; m = E.Modelo(len(abc)); m.load_state_dict(g["pesos"]); m.eval()

partes, tabla, pos, corto = [], {}, 0, {}
for nombre, t in m.state_dict().items():
    t = t.float()
    if t.dim() == 2:
        escala = t.abs().amax(1, keepdim=True) / 127; q = (t / escala).round().to(torch.int8); corto[nombre] = q * escala
        b = escala.numpy().astype("<f4").tobytes() + q.numpy().tobytes(); b += b"\0" * (-len(b) % 4)
    else: corto[nombre] = t; b = t.numpy().astype("<f4").tobytes()
    tabla[nombre] = dict(desde=pos, forma=list(t.shape)); partes.append(b); pos += len(b)
(SAL / f"{NOM}.bin").write_bytes(b"".join(partes))
(SAL / f"{NOM}.json").write_text(json.dumps(dict(abc="".join(abc), contexto=E.CONTEXTO, ancho=E.ANCHO, cabezas=E.CABEZAS, capas=E.CAPAS, piezas=tabla), ensure_ascii=False, indent=1), "utf-8")

texto = E.lee_texto(); num = {c: i for i, c in enumerate(abc)}; datos = torch.tensor([num[c] for c in texto]); guarda = datos[int(len(datos) * .95):]
@torch.no_grad()
def mide(m):
    n = len(guarda) // E.CONTEXTO - 1; x = guarda[:n * E.CONTEXTO].view(n, -1); y = guarda[1:n * E.CONTEXTO + 1].view(n, -1)
    return sum(F.cross_entropy(m(a).reshape(-1, len(abc)), b.reshape(-1), reduction="sum").item() for a, b in zip(x.split(32), y.split(32))) / x.numel()
antes = mide(m); casos = ["El caballero entró en la vent", "—¿Qué gigantes? —dijo Sancho", "En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que"] + (["—¿Cuál es el plural de «luz»?\n—", "—Me llamo Rodrigo.\n—Mucho gusto, Rodrigo.\n—¿Cómo me llamo?\n—Te llamas "] if NOM != "quijote" else [])
prob = lambda m, s: F.softmax(m(torch.tensor([[num[c] for c in s]]))[0, -1], -1)
with torch.no_grad(): p1 = [prob(m, s) for s in casos]
m.load_state_dict(corto); despues = mide(m)
with torch.no_grad(): p2 = [prob(m, s) for s in casos]
print(f"{pos/1e6:.2f} MB · error con texto nuevo: {antes:.4f} antes, {despues:.4f} con un byte por número · mayor cambio en una probabilidad: {max((a-b).abs().max().item() for a, b in zip(p1, p2)):.4f}")
(AQUI / ("casos.json" if NOM == "quijote" else f"casos-{NOM}.json")).write_text(json.dumps([dict(texto=s, prob=[round(x, 7) for x in p.tolist()]) for s, p in zip(casos, p2)], ensure_ascii=False))
