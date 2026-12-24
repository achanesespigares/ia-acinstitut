def reparte(probabilidades, temperatura):
    nuevas = [p ** (1 / temperatura) for p in probabilidades]
    total = sum(nuevas)
    return [n / total for n in nuevas]


for t in (0.5, 1, 2):
    print(t, [round(p, 2) for p in reparte([0.60, 0.30, 0.10], t)])
