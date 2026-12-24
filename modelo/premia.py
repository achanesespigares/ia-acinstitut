#!/usr/bin/env python3
"""Premia al modelo por escribir palabras que existen, y mira en qué acaba: datos/premio.json (capítulo 13).

    python3 modelo/premia.py            (dos veces 60 pasos, sin correa y con correa: un par de minutos)

En cada paso escribe 64 textos. Los que tienen más palabras del libro que la media se hacen más probables; los demás, menos
(gradiente de política, REINFORCE). La «correa» le cobra por alejarse del modelo de partida (divergencia KL).
"""
import copy, json, math, pathlib, re, sys, time
import torch, torch.nn.functional as F
AQUI = pathlib.Path(__file__).resolve().parent; PASOS = int(sys.argv[1]) if len(sys.argv) > 1 else 60; sys.argv = sys.argv[:1]; sys.path.insert(0, str(AQUI)); import entrena as E, escribe as W
texto = E.lee_texto(); abc = sorted(set(texto)); num = {c: i for i, c in enumerate(abc)}; PALABRA = r"[^\W\d_]+"; conoce = {p.lower() for p in re.findall(PALABRA, texto)}
INICIOS = ["Sancho miró a su amo y", "El ventero, que estaba", "Aquella noche, don Quijote", "—Señor —dijo Sancho—,", "La duquesa mandó que", "En esto, vieron venir", "Con esto, se pusieron en", "El cura y el barbero"]
CUANTAS, TEXTOS = 64, 64


@torch.no_grad()
def escribe(m, inicio, n, k, T=1., azar=None):
    """n textos a la vez, recordando lo ya leído para no repetir cuentas."""
    x = torch.tensor([[num[c] for c in inicio]] * n); K = [None] * E.CAPAS; V = [None] * E.CAPAS; sal = x; entra, p = x, 0
    for _ in range(k):
        h = m.letra(entra) + m.lugar(torch.arange(p, p + entra.shape[1])); p += entra.shape[1]
        for l, b in enumerate(m.bloques):
            B, L, _ = h.shape; q, kk, v = (z.view(B, L, E.CABEZAS, -1).transpose(1, 2) for z in b.qkv(b.norma1(h)).chunk(3, -1))
            K[l] = kk if K[l] is None else torch.cat([K[l], kk], 2); V[l] = v if V[l] is None else torch.cat([V[l], v], 2)
            a = F.scaled_dot_product_attention(q, K[l], V[l], is_causal=L > 1); h = h + b.sale(a.transpose(1, 2).reshape(B, L, -1)); h = h + b.baja(F.relu(b.sube(b.norma2(h))))
        entra = torch.multinomial((m.final(m.norma(h[:, -1])) / T).softmax(-1), 1, generator=azar); sal = torch.cat([sal, entra], 1)
    return sal


def palabras(t): return re.findall(PALABRA, t)[:-1]                                    # la última puede estar a medias
def premio(t): w = palabras(t); return sum(p.lower() in conoce for p in w) / len(w) if w else 0.
de = lambda f, inicio: "".join(abc[i] for i in f[len(inicio):].tolist())


def mide(m, m0):
    """Con 16 textos de cada principio: premio, palabras distintas, letras por palabra y cuánto se ha alejado del de partida."""
    azar = torch.Generator().manual_seed(1); T, aleja = [], []
    for s in INICIOS:
        x = escribe(m, s, 16, 120, azar=azar); T += [de(f, s) for f in x]
        with torch.no_grad(): a, b = (z(x[:, :-1])[:, len(s) - 1:].log_softmax(-1) for z in (m, m0)); aleja.append((a.exp() * (a - b)).sum(-1).mean().item())
    w = [[p.lower() for p in palabras(t)] for t in T]
    return dict(premio=round(sum(map(premio, T)) / len(T), 3), distintas=round(sum(len(set(z)) / len(z) for z in w if z) / len(w), 3), largo=round(sum(len(p) for z in w for p in z) / sum(map(len, w)), 2), aleja=round(sum(aleja) / len(aleja), 3), textos=[T[0], T[1], T[16]])


def corre(correa, pasos=PASOS, ritmo=3e-4, cada=10):
    torch.manual_seed(3); m0, _ = W.abre(AQUI / "quijote.pt"); m = copy.deepcopy(m0); opt = torch.optim.AdamW(m.parameters(), ritmo, betas=(.9, .98), weight_decay=0); h = []; t0 = time.time()
    for p in range(pasos + 1):
        if p % cada == 0: h.append(dict(paso=p, **mide(m, m0))); print(correa, {k: v for k, v in h[-1].items() if k != "textos"}, round(time.time() - t0), "s\n   ", h[-1]["textos"][0].replace("\n", "¶"), flush=True)
        if p == pasos: return h, m
        s = INICIOS[p % len(INICIOS)]; x = escribe(m, s, TEXTOS, CUANTAS); r = torch.tensor([premio(de(f, s)) for f in x]); r = (r - r.mean()) / (r.std() + 1e-4)
        z = m(x[:, :-1])[:, len(s) - 1:].log_softmax(-1); dicho = z.gather(-1, x[:, len(s):, None])[..., 0].sum(1); f = -(r * dicho).mean()
        if correa:
            with torch.no_grad(): z0 = m0(x[:, :-1])[:, len(s) - 1:].log_softmax(-1)
            f = f + correa * (z.exp() * (z - z0)).sum(-1).sum(1).mean()
        opt.zero_grad(); f.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1); opt.step()


if __name__ == "__main__":
    D = {}
    for nom, c in (("suelto", 0), ("correa", .25)): D[nom], _ = corre(c)
    (AQUI.parent / "datos/premio.json").write_text(json.dumps(dict(inicio=INICIOS[0], inicios=[INICIOS[0], INICIOS[0], INICIOS[1]], **D), ensure_ascii=False, separators=(",", ":")))
