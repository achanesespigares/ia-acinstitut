import math

def neurona(entradas, pesos, sesgo):
    suma = sesgo + sum(x * p for x, p in zip(entradas, pesos))
    return 1 / (1 + math.exp(-suma))

print(round(neurona([6, 5], [0.8, -0.6], -1), 2))
