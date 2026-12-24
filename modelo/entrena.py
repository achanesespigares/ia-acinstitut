#!/usr/bin/env python3
"""Entrena el modelo del libro: letra a letra, con el Quijote, y sin tarjeta gráfica.

    pip install torch
    python3 modelo/entrena.py                      (guarda modelo/quijote.pt y modelo/entrenamiento.json)
    python3 modelo/entrena.py 500                  (solo 500 pasos: unos minutos)
    python3 modelo/entrena.py 2000 mi_texto.txt    (con otro texto; guarda modelo/mi_texto.pt)
    python3 modelo/escribe.py "Sancho miró a su amo y"

Es un transformer pequeño. Se explica pieza a pieza en los capítulos 8, 9 y 10.
"""
import json, math, pathlib, re, sys, time
import torch, torch.nn as nn, torch.nn.functional as F

AQUI = pathlib.Path(__file__).resolve().parent
CONTEXTO, ANCHO, CABEZAS, CAPAS, OLVIDO = 256, 192, 6, 4, 0.15     # OLVIDO: qué parte se apaga al azar mientras aprende
PASOS, LOTE, RITMO = int(sys.argv[1]) if len(sys.argv) > 1 else 5000, 16, 2e-3
TEXTO = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else AQUI.parent / "textos/quijote.txt"


def lee_texto():
    """El Quijote desde la tasa hasta el «Vale», con cada párrafo en una sola línea."""
    t = TEXTO.read_text("utf-8"); t = t[max(0, t.find("TASA")):] if TEXTO.stem == "quijote" else t
    t = t.removesuffix("\n").removesuffix("Fin").rstrip()
    t = "\n".join(re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", t) if p.strip())
    t = re.sub(r"\n— ", "\n—", t).replace("''", '"')
    raros = {c for c in set(t) if t.count(c) < 10}
    return "".join(c for c in t if c not in raros)


class Bloque(nn.Module):
    def __init__(s):
        super().__init__()
        s.norma1, s.norma2 = nn.LayerNorm(ANCHO), nn.LayerNorm(ANCHO)
        s.qkv, s.sale = nn.Linear(ANCHO, 3 * ANCHO), nn.Linear(ANCHO, ANCHO)
        s.sube, s.baja = nn.Linear(ANCHO, 4 * ANCHO), nn.Linear(4 * ANCHO, ANCHO)
        s.olvido = nn.Dropout(OLVIDO)

    def forward(s, x):
        b, n, _ = x.shape
        q, k, v = (z.view(b, n, CABEZAS, -1).transpose(1, 2) for z in s.qkv(s.norma1(x)).chunk(3, -1))
        mira = F.scaled_dot_product_attention(q, k, v, is_causal=True)          # cada letra mira a las de antes
        x = x + s.olvido(s.sale(mira.transpose(1, 2).reshape(b, n, ANCHO)))
        return x + s.olvido(s.baja(F.relu(s.sube(s.norma2(x)))))


class Modelo(nn.Module):
    def __init__(s, letras):
        super().__init__()
        s.letra, s.lugar = nn.Embedding(letras, ANCHO), nn.Embedding(CONTEXTO, ANCHO)
        s.bloques = nn.ModuleList(Bloque() for _ in range(CAPAS))
        s.norma, s.final = nn.LayerNorm(ANCHO), nn.Linear(ANCHO, letras)
        s.olvido = nn.Dropout(OLVIDO)
        for m in s.modules():
            if isinstance(m, (nn.Linear, nn.Embedding)): nn.init.normal_(m.weight, std=0.02)
            if isinstance(m, nn.Linear): nn.init.zeros_(m.bias)

    def forward(s, x):
        x = s.olvido(s.letra(x) + s.lugar(torch.arange(x.shape[1])))
        for b in s.bloques: x = b(x)
        return s.final(s.norma(x))                                              # una nota para cada letra posible


def main(copias=None):
    """Con «copias» (una carpeta), guarda ahí el modelo en cada medida y no toca el del libro: es lo que usan etapas.py y tamanos.py."""
    torch.manual_seed(7)
    texto = lee_texto(); abc = sorted(set(texto)); num = {c: i for i, c in enumerate(abc)}
    datos = torch.tensor([num[c] for c in texto]); corte = int(len(datos) * .95)
    aprende, guarda = datos[:corte], datos[corte:]                              # el 5 % final no lo ve nunca
    m = Modelo(len(abc)); n = sum(p.numel() for p in m.parameters())
    print(f"{len(texto)} letras de texto, {len(abc)} distintas, {n} parámetros", flush=True)
    opt = torch.optim.AdamW(m.parameters(), RITMO, betas=(.9, .98), weight_decay=.05)

    def lote(z, azar=None, cuantos=LOTE):
        i = torch.randint(len(z) - CONTEXTO - 1, (cuantos,), generator=azar)
        return torch.stack([z[j:j + CONTEXTO] for j in i]), torch.stack([z[j + 1:j + CONTEXTO + 1] for j in i])

    def fallo(x, y):
        with torch.autocast("cpu", dtype=torch.bfloat16): notas = m(x)
        return F.cross_entropy(notas.float().reshape(-1, len(abc)), y.reshape(-1))

    @torch.no_grad()
    def mide(z):
        m.eval(); azar = torch.Generator().manual_seed(1)
        r = sum(fallo(*lote(z, azar)).item() for _ in range(30)) / 30
        m.train(); return round(r, 4)

    historia, t0 = [dict(paso=0, aprende=mide(aprende), guarda=mide(guarda))], time.time()
    for p in range(1, PASOS + 1):
        r = RITMO * min(1, p / 200) * (.03 + .97 * .5 * (1 + math.cos(math.pi * p / PASOS)))
        for g in opt.param_groups: g["lr"] = r
        f = fallo(*lote(aprende)); opt.zero_grad(); f.backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1); opt.step()
        if p in (100, 300, 1000) or p % 500 == 0 or p == PASOS:
            historia.append(dict(paso=p, aprende=mide(aprende), guarda=mide(guarda))); print(historia[-1], round(time.time() - t0), "s", flush=True)
            torch.save(dict(pesos=m.state_dict(), abc=abc), copias / f"{p}.pt" if copias else AQUI / f"{TEXTO.stem}.pt")
    cuenta = dict(parametros=n, letras=len(texto), distintas=len(abc), segundos=round(time.time() - t0), historia=historia)
    if copias or TEXTO.stem != "quijote": return cuenta
    (AQUI / "entrenamiento.json").write_text(json.dumps(cuenta, ensure_ascii=False, indent=1))


if __name__ == "__main__": main()
