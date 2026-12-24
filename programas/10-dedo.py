import re
import numpy as np

# solo letras y espacios
texto = open("textos/quijote.txt", encoding="utf-8").read().lower()
texto = re.sub(r"[^a-záéíóúüñ]+", " ", texto)
abc = sorted(set(texto))
num = {c: i for i, c in enumerate(abc)}
x = np.array([num[c] for c in texto])
n = len(abc)

# una fila por letra leída, una nota por letra posible
tabla = np.zeros((n, n))
azar = np.random.default_rng(1)
for paso in range(3001):
    i = azar.integers(0, len(x) - 1, 4096)      # 4.096 preguntas
    lee, viene = x[i], x[i + 1]
    p = np.exp(tabla[lee])
    p /= p.sum(1, keepdims=True)
    if paso % 1000 == 0:
        print(paso, round(-np.log(p[range(4096), viene]).mean(), 2))
    p[range(4096), viene] -= 1                  # apostó − tocaba
    np.add.at(tabla, lee, -20 * p / 4096)       # un paso en contra

# y ahora, contando
veces = np.ones((n, n))
np.add.at(veces, (x[:-1], x[1:]), 1)
veces /= veces.sum(1, keepdims=True)
q, u = num["q"], num["u"]
juega = np.exp(tabla[q]) / np.exp(tabla[q]).sum()
print(f"u tras la q: {juega[u]:.1%} jugando, {veces[q, u]:.1%} contando")
print("contando:", round(-np.log(veces[x[:-1], x[1:]]).mean(), 2))
