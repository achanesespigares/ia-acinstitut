from math import exp

# etiqueta y lo que da cada palabra: (de beber, de moverse)
palabras = {
    "Sancho": ((1, 0), (0, 0)),
    "bebió": ((0, 1), (4, 0)),
    "vino": ((1, 0), (2, 2)),
}
pregunta = (0, 3)

notas = [pregunta[0] * e[0] + pregunta[1] * e[1] for e, _ in palabras.values()]
suma = sum(exp(n) for n in notas)
partes = [exp(n) / suma for n in notas]

sale = [sum(p * da[i] for p, (_, da) in zip(partes, palabras.values())) for i in range(2)]

print([round(p, 3) for p in partes])
print([round(x, 2) for x in sale])
