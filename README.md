# Mirar y ver · IA · cómo piensa un modelo

Libro de inteligencia artificial de la colección «Mirar y ver» (AC Institut): Jupyter Book 2 (motor MyST), dos rutas (base y «A fondo») y publicación en GitHub Pages, en <https://ia.antonychanes.com>.

De momento, la parte I (capítulos 1 a 5) y el capítulo 11.

El modelo del libro es un transformer de 1 857 867 parámetros, entrenado letra a letra con el *Quijote* en unos 35 minutos y sin tarjeta gráfica. Funciona dentro del navegador del lector: baja 1,9 MB una vez y no envía nada a ningún sitio.

```
capitulos/                        un fichero por capítulo
textos/quijote.txt                con lo que aprende (dominio público, ver LEEME.md)
modelo/entrena.py                 lo entrena (PyTorch) → modelo/quijote.pt, entrenamiento.json
modelo/exporta.py                 lo pasa a lo que lee el navegador → datos/modelo/
widgets/motor.mjs                 las mismas cuentas, en JavaScript
widgets/letras.mjs                las probabilidades, la rifa y la temperatura
widgets/{recta,baja,neurona,capa,cifras,grado,curvas}.mjs   los modelos de la parte I, que se entrenan o responden en el navegador
widgets/base.mjs                  lo que comparten los de la parte I
modelo/cifras.py                  las redes que leen cifras → datos/cifras.json
modelo/memoria.py                 un modelo que memoriza 10.000 letras → datos/memoria.json
datos/pinguinos.json              342 pingüinos de la estación Palmer
programas/                        los programas en Python que cita el texto
herramientas/comprueba-motor.mjs  ¿da el navegador lo mismo que Python?
herramientas/vista.py             una vista previa en una sola página
comprobaciones/                   lo que afirman el texto y los solucionarios, calculado
```

```bash
npm ci
npx myst build --html       # y copiar datos/ y widgets/{base,motor}.mjs como en .github/workflows/publicar.yml
pip install torch
python3 modelo/entrena.py && python3 modelo/exporta.py && node herramientas/comprueba-motor.mjs
python3 comprobaciones/11.py > comprobaciones/11.txt
python3 comprobaciones/parte1.py > comprobaciones/parte1.txt && node comprobaciones/redes.mjs > comprobaciones/redes.txt
```

Datos: pingüinos de la estación Palmer (Horst, Hill y Gorman, *palmerpenguins*, CC0); cifras escritas a mano (E. Alpaydin y C. Kaynak, [UCI](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), CC BY 4.0).

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Los programas escritos para el libro pueden copiarse, modificarse y compartirse libremente para aprender o enseñar. © Antonio Chanes Espigares · AC Institut.
