texto = "En un lugar de la Mancha"
abc = sorted(set(texto))
numero = {letra: i for i, letra in enumerate(abc)}

print(abc)
print([numero[letra] for letra in texto])
