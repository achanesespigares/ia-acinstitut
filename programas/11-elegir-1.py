import random

letras = ["a", "e", "u"]
papeletas = [60, 30, 10]

for vez in range(10):
    print(random.choices(letras, papeletas)[0], end=" ")
