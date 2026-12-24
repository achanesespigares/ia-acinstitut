import csv

with open("pinguinos.csv", encoding="utf-8") as f:
    filas = [r for r in csv.DictReader(f) if r["masa_corporal_g"] not in ("", "NA")]

aletas = [(float(r["largo_aleta_mm"]) - 200) / 10 for r in filas]   # en centímetros, contados desde 20
masas = [float(r["masa_corporal_g"]) / 1000 for r in filas]         # en kilos
n = len(filas)

pendiente = altura = 0
for paso in range(100):
    errores = [altura + pendiente * x - y for x, y in zip(aletas, masas)]
    pendiente -= 0.1 * 2 * sum(e * x for e, x in zip(errores, aletas)) / n
    altura -= 0.1 * 2 * sum(errores) / n

print(round(pendiente * 100, 1), "g por milímetro;", round(altura * 1000), "g con 200 mm")
