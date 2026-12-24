from collections import Counter
from math import sqrt

texto = """el gato come pescado . el perro come carne . el gato duerme en casa .
el perro duerme en casa . ana toca el piano . luis toca el violín .
ana afina el piano . luis afina el violín ."""
palabras = texto.split()

cerca = {p: Counter() for p in palabras}
for i, p in enumerate(palabras):
    for q in palabras[max(0, i - 2):i] + palabras[i + 1:i + 3]:
        cerca[p][q] += 1

def largo(v):
    return sqrt(sum(x * x for x in v.values()))

def parecido(a, b):
    u, v = cerca[a], cerca[b]
    return sum(u[k] * v[k] for k in u) / (largo(u) * largo(v))

for a, b in [("gato", "perro"), ("piano", "violín"), ("gato", "piano")]:
    print(a, b, round(parecido(a, b), 2))
