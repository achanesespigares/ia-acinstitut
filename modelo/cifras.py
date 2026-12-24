#!/usr/bin/env python3
"""Las cifras escritas a mano de los capítulos 3, 4 y 5: una neurona que busca ceros, una red que lee las diez y cuánto mejora con más ejemplos.
Los datos vienen con scikit-learn (load_digits): 1797 cifras de 8×8 del repositorio de la UCI (Alpaydin y Kaynak, CC BY 4.0).

    pip install scikit-learn && python3 modelo/cifras.py        (escribe datos/cifras.json)
"""
import json, pathlib, warnings, numpy as np
from sklearn.datasets import load_digits; from sklearn.linear_model import LogisticRegression; from sklearn.neural_network import MLPClassifier
warnings.filterwarnings("ignore"); D = load_digits(); r = np.random.default_rng(1); o = r.permutation(len(D.target)); X, y = D.data[o] / 16, D.target[o]
APR = 1437; A, a, B, b = X[:APR], y[:APR], X[APR:], y[APR:]                       # 360 cifras apartadas, que no ve nunca
R = lambda z: np.round(z, 3).tolist()
una = LogisticRegression(C=.05, max_iter=5000).fit(A, a == 0); pu = una.predict_proba(B)[:, 1]
capa = LogisticRegression(max_iter=5000).fit(A, a); red = MLPClassifier((16,), max_iter=3000, random_state=3, alpha=.01).fit(A, a); p = red.predict(B); seguro = red.predict_proba(B).max(1)
print("una neurona, ¿es un 0?", una.score(B, b == 0), "fallos", int(((pu > .5) != (b == 0)).sum())); print("sin capa en medio", capa.score(B, b), "· red de 16", red.score(A, a), red.score(B, b), "fallos", int((p != b).sum()), "pesos", sum(c.size for c in red.coefs_ + red.intercepts_))
W = [np.round(c, 3) for c in red.coefs_ + red.intercepts_]; h = np.maximum(0, B @ W[0] + W[2]); q = h @ W[1] + W[3]; print("redondeado a tres decimales:", int((q.argmax(1) != b).sum()), "fallos")
mal = [int(i) for i in np.where(p != b)[0]]; bien = [int(np.where((b == k) & (p == b) & (seguro > .97))[0][j]) for j in range(2) for k in range(10)]
tabla = []
for n in (20, 50, 100, 200, 500, 1437):
    s = [];
    for sd in range(5): i = np.random.default_rng(sd).choice(APR, n, replace=False); m = MLPClassifier((32,), max_iter=3000, random_state=sd).fit(A[i], a[i]); s.append((m.score(A[i], a[i]), m.score(B, b)))
    s = np.mean(s, 0); tabla.append(dict(ejemplos=n, vistas=round(s[0], 4), nuevas=round(s[1], 4))); print(tabla[-1])
json.dump(dict(una=dict(w=R(una.coef_[0]), b=round(float(una.intercept_[0]), 3)), red=dict(w1=R(red.coefs_[0].T), b1=R(red.intercepts_[0]), w2=R(red.coefs_[1].T), b2=R(red.intercepts_[1])),
    muestras=[dict(x=(B[i] * 16).astype(int).tolist(), y=int(b[i])) for i in bien + mal[:8]], fallos=len(mal[:8]), tabla=tabla), open(pathlib.Path(__file__).resolve().parent.parent / "datos/cifras.json", "w"), separators=(",", ":"))
