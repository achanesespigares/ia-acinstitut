from collections import Counter

frase = "el perro de san roque no tiene rabo porque ramón ramírez se lo ha robado"
palabras = [list(p) for p in frase.split()]

for _ in range(5):
    parejas = Counter(par for p in palabras for par in zip(p, p[1:]))
    (a, b), veces = parejas.most_common(1)[0]
    print(a, "+", b, "·", veces, "veces")
    for p in palabras:
        for i in range(len(p) - 2, -1, -1):
            if (p[i], p[i + 1]) == (a, b):
                p[i:i + 2] = [a + b]

print(" ".join("|".join(p) for p in palabras))
