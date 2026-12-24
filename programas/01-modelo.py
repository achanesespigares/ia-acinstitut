def masa(aleta, pendiente=50, altura=4150):
    return altura + pendiente * (aleta - 200)

print(masa(190), masa(215))
