#!/usr/bin/env python3
"""Los dos mapas del capítulo 7: dónde ha puesto el modelo cada letra, y dónde quedan las palabras del Quijote
si se cuenta con quién va cada una. → datos/mapa-letras.json, datos/mapa-palabras.json

    pip install torch scipy scikit-learn && python3 modelo/vectores.py

Letras: son la primera tabla del modelo (letra.weight, 75 filas de 192 números), tal como quedó al entrenarlo.
Palabras: no salen del modelo, que solo lee letras. Se cuenta qué palabras aparecen a cuatro o menos de cada una, se compara
con lo que saldría por azar (PPMI) y se resume en 80 números (SVD).
"""
import base64, json, pathlib, re, sys
from collections import Counter
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, torch
from sklearn.manifold import TSNE
sys.argv = sys.argv[:1]; AQUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(AQUI))
import entrena as E
MINIMO, CERCA, ANCHO = 20, 4, 80
uno = lambda W: W / np.linalg.norm(W, axis=1, keepdims=True)


def palabras(texto):
    """Palabras que salen al menos MINIMO veces, y un vector de ANCHO números (de largo 1) para cada una."""
    P = re.findall(r"[a-záéíóúüñ]+", texto.lower()); C = Counter(P)
    V, contexto = [w for w, c in C.most_common() if c >= MINIMO], [w for w, c in C.most_common() if c >= 5]
    fila, col = {w: i for i, w in enumerate(V)}, {w: i for i, w in enumerate(contexto)}
    a, b = np.array([fila.get(w, -1) for w in P]), np.array([col.get(w, -1) for w in P]); M = sp.csr_matrix((len(V), len(contexto)))
    for d in range(1, CERCA + 1):                                       # las de al lado cuentan más que las lejanas
        for x, y in ((a[:-d], b[d:]), (a[d:], b[:-d])):
            k = (x >= 0) & (y >= 0); M = M + sp.csr_matrix((np.full(k.sum(), (CERCA + 1 - d) / CERCA), (x[k], y[k])), shape=M.shape)
    M = M.tocoo(); r, c = np.asarray(M.sum(1)).ravel(), np.asarray(M.sum(0)).ravel() ** .75
    raro = np.log(M.data * c.sum() / (r[M.row] * c[M.col])); k = raro > 0      # ¿van juntas más de lo que tocaría por azar?
    u, s, _ = sl.svds(sp.csr_matrix((raro[k], (M.row[k], M.col[k])), shape=M.shape), k=ANCHO, random_state=0); o = np.argsort(-s)
    return V, uno(u[:, o] * np.sqrt(s[o])), C


def letras():
    g = torch.load(AQUI / "quijote.pt"); return g["abc"], uno(g["pesos"]["letra.weight"].numpy())


def plano(W, vecinos):
    p = TSNE(2, metric="cosine", perplexity=vecinos, init="random", random_state=3).fit_transform(W); p -= p.min(0); return (p / p.max(0) * 1000).round().astype(int).tolist()


def separa(xy, hueco):
    """Aparta las que se pisan en el dibujo, moviéndolas lo justo."""
    p = np.array(xy, float); azar = np.random.default_rng(0)
    for _ in range(3000):
        d = p[:, None] - p[None]; r = np.hypot(*d.transpose(2, 0, 1)); np.fill_diagonal(r, 9e9); malas = r < hueco
        if not malas.any(): break
        p += (np.where(malas[..., None], d / np.maximum(r, 1)[..., None] * (hueco + 1 - r)[..., None] / 2, 0)).sum(1) * .5 + azar.normal(size=p.shape) * .2; p = p.clip(0, 1000)
    return p.round().astype(int).tolist()


def guarda(fichero, nombres, W, xy, **mas):
    q = np.round(W / np.abs(W).max() * 127).astype(np.int8)
    (AQUI.parent / "datos" / fichero).write_text(json.dumps(dict(nombres=nombres, ancho=W.shape[1], xy=xy, vectores=base64.b64encode(q.tobytes()).decode(), **mas), ensure_ascii=False, separators=(",", ":")), "utf-8")


if __name__ == "__main__":
    abc, L = letras(); guarda("mapa-letras.json", abc, L, separa(plano(L, 6), 74))
    V, W, C = palabras(E.lee_texto()); guarda("mapa-palabras.json", V, W, plano(W, 18), veces=[C[w] for w in V])
    print(len(abc), "letras ·", len(V), "palabras")
