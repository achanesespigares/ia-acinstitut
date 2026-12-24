#!/usr/bin/env python3
"""El mismo tipo de modelo que modelo/entrena.py, más pequeño y con poquísimo texto: 10.000 letras del Quijote. Capítulo 5.
Guarda en datos/memoria.json cómo se equivoca en lo que ha leído y en lo que no, y qué escribe al final.

    python3 modelo/memoria.py            (unos minutos, sin tarjeta gráfica)
"""
import json, pathlib, torch, torch.nn.functional as F
import entrena as E
E.CONTEXTO, E.ANCHO, E.CABEZAS, E.CAPAS, E.OLVIDO = 64, 128, 4, 3, 0.0
LETRAS, PASOS, LOTE, RITMO = 10_000, 1500, 32, 1e-3

def main():
    torch.manual_seed(7); t = E.lee_texto(); abc = sorted(set(t)); num = {c: i for i, c in enumerate(abc)}
    i = t.index("En un lugar de la Mancha"); j = t.index("Capítulo", len(t) // 2) if "Capítulo" in t else len(t) // 2
    lee, no = t[i:i + LETRAS], t[j:j + LETRAS]; A, B = (torch.tensor([num[c] for c in x]) for x in (lee, no))
    m = E.Modelo(len(abc)); opt = torch.optim.AdamW(m.parameters(), RITMO)
    def lote(z, azar=None, n=LOTE):
        k = torch.randint(len(z) - E.CONTEXTO - 1, (n,), generator=azar); return torch.stack([z[a:a + E.CONTEXTO] for a in k]), torch.stack([z[a + 1:a + E.CONTEXTO + 1] for a in k])
    fallo = lambda x, y: F.cross_entropy(m(x).reshape(-1, len(abc)), y.reshape(-1))
    @torch.no_grad()
    def mide(z): g = torch.Generator().manual_seed(1); return round(sum(fallo(*lote(z, g)).item() for _ in range(12)) / 12, 4)
    @torch.no_grad()
    def sigue(p, n):
        x = [num[c] for c in p]
        for _ in range(n): x.append(int(m(torch.tensor([x[-E.CONTEXTO:]]))[0, -1].argmax()))
        return "".join(abc[k] for k in x)
    H = [dict(paso=0, aprende=mide(A), guarda=mide(B))]; P = {}
    for p in range(1, PASOS + 1):
        f = fallo(*lote(A)); opt.zero_grad(); f.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1); opt.step()
        if p % 50 == 0: H.append(dict(paso=p, aprende=mide(A), guarda=mide(B))); print(H[-1], flush=True)
    s = sigue("En un lugar de la Mancha", 400); iguales = next((k for k, (a, b) in enumerate(zip(s, lee)) if a != b), len(s))
    otro = sigue("La princesa le contestó que", 120)
    D = dict(letras=LETRAS, parametros=sum(q.numel() for q in m.parameters()), historia=H, principio="En un lugar de la Mancha", escribe=s, iguales=iguales, otro=otro)
    (E.AQUI.parent / "datos/memoria.json").write_text(json.dumps(D, ensure_ascii=False, indent=1)); print(iguales, "letras iguales de", len(s)); print(s); print(otro)
if __name__ == "__main__": main()
