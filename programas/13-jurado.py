import math

# quién ha ganado a quién, y cuántas veces
votos = {("A", "B"): 7, ("B", "A"): 3, ("B", "C"): 8,
         ("C", "B"): 2, ("A", "C"): 9, ("C", "A"): 1}

nota = {"A": 0, "B": 0, "C": 0}
for paso in range(2000):
    empuja = {x: -0.01 * nota[x] for x in nota}    # que no se disparen
    for (gana, pierde), veces in votos.items():
        p = 1 / (1 + math.exp(nota[pierde] - nota[gana]))
        empuja[gana] += veces * (1 - p)            # lo que faltaba
        empuja[pierde] -= veces * (1 - p)
    for x in nota:
        nota[x] += 0.05 * empuja[x]

print({x: round(n, 2) for x, n in nota.items()})
p = 1 / (1 + math.exp(nota["C"] - nota["A"]))
print(f"A ganaría a C el {p:.0%} de las veces")
