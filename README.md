# Mirar y ver · IA · cómo piensa un modelo

[![DOI](https://zenodo.org/badge/github/1510484073.svg)](https://doi.org/10.5281/zenodo.25640930)

Libro de inteligencia artificial de la colección «Mirar y ver» (AC Institut): Jupyter Book 2 (motor MyST), dos rutas (base y «A fondo») y publicación en GitHub Pages, en <https://ia.antonychanes.com>.

Está entero: 25 capítulos en cinco partes. La V es un cuaderno vivo, y sus datos están en `datos/vivo/`.

El modelo del libro es un transformer de 1 857 867 parámetros, entrenado letra a letra con el *Quijote* en unos 35 minutos y sin tarjeta gráfica. Funciona dentro del navegador del lector: baja 1,9 MB una vez y no envía nada a ningún sitio.

```
capitulos/                        un fichero por capítulo
textos/quijote.txt                con lo que aprende (dominio público, ver LEEME.md)
modelo/entrena.py                 lo entrena (PyTorch) → modelo/quijote.pt, entrenamiento.json. También con un texto tuyo
modelo/escribe.py                 escribe con un modelo entrenado
modelo/etapas.py                  lo que escribe en cada momento del entrenamiento → datos/etapas.json
modelo/tamanos.py                 el mismo entrenamiento con modelos más pequeños → modelo/tamanos.json
modelo/fichas.py                  4.000 uniones de fichas con el Quijote → datos/fichas.json
modelo/vectores.py                los mapas de letras y de palabras → datos/mapa-letras.json, mapa-palabras.json
modelo/responde.py                le enseña a contestar siete clases de pregunta → modelo/responde.pt (y prudente.pt, decero.pt)
modelo/premia.py                  lo premia por una sola cosa, con correa y sin ella → datos/premio.json
modelo/examina.py                 las medidas de la parte III → datos/{clases,examen,arena}.json, modelo/medidas.json
modelo/lector.py                  le enseña a contestar con notas y a pedir herramientas → modelo/lector.pt, lector.json
modelo/exporta.py                 lo pasa a lo que lee el navegador → datos/modelo/
widgets/motor.mjs                 las mismas cuentas, en JavaScript
widgets/letras.mjs                las probabilidades, la rifa y la temperatura
widgets/{recta,baja,neurona,capa,cifras,grado,curvas}.mjs   los modelos de la parte I, que se entrenan o responden en el navegador
widgets/{fichas,flechas,mapa,mirada,atencion,capas,piezas,dedo,etapas}.mjs   los de la parte II
widgets/{chat,clases,prefiere,premio,ventana,umbral,arena,suerte}.mjs   los de la parte III
widgets/{descarta,pedido,documentos,agente,borra,coste,ley,practica,detector}.mjs   los de la parte IV
widgets/{modelos,ciegas,vidas,elige,tabla,pesa,calendario,edad,diario}.mjs   los de la parte V (y ley.mjs, que también reparte titulares)
widgets/base.mjs                  lo que comparten casi todos
modelo/cifras.py                  las redes que leen cifras → datos/cifras.json
modelo/memoria.py                 un modelo que memoriza 10.000 letras → datos/memoria.json
datos/notas.json                  las 40 notas de los capítulos 18 y 19
datos/precios.json                lo que cuesta un millón de fichas, con su fecha (capítulo 20): se revisa a mano
datos/vivo/*.json                 lo que caduca de la parte V: modelos, retiradas, herramientas, lo que ocupan, normas y cambios. Con fecha y fuentes; se revisa a mano
datos/pinguinos.json              342 pingüinos de la estación Palmer
programas/                        los programas en Python que cita el texto
herramientas/comprueba-motor.mjs  ¿da el navegador lo mismo que Python? También por dentro: cabezas, bloques y piezas
herramientas/repartos.mjs         cómo corta unos ejemplos un modelo comercial → datos/repartos.json
herramientas/cuenta-quijote.mjs   cuántas fichas tiene el Quijote
herramientas/revisa.py            qué se ha quedado viejo, qué está a punto de llegar y qué enlaces se han roto
herramientas/vista.py             una vista previa en una sola página
comprobaciones/                   lo que afirman el texto y los solucionarios, calculado
```

```bash
npm ci
npx myst build --html       # y copiar datos/ y widgets/{base,motor}.mjs como en .github/workflows/publicar.yml
pip install torch
python3 modelo/entrena.py && python3 modelo/exporta.py && node herramientas/comprueba-motor.mjs
python3 modelo/fichas.py && python3 modelo/vectores.py
python3 modelo/etapas.py /tmp/copias && python3 modelo/tamanos.py /tmp/tamanos      # vuelven a entrenar: alrededor de una hora
python3 modelo/responde.py && python3 modelo/responde.py --prudente && python3 modelo/responde.py --desde-cero      # media hora larga
python3 modelo/responde.py 600 --corto && python3 modelo/responde.py 500 --corto && for a in 24 48 96; do cp /tmp/tamanos/$a/5000.pt modelo/tamanos-$a.pt; done
python3 modelo/premia.py && python3 modelo/exporta.py responde && python3 modelo/exporta.py prudente && python3 modelo/examina.py
python3 comprobaciones/parte3.py > comprobaciones/parte3.txt
python3 modelo/lector.py && python3 modelo/exporta.py lector && python3 comprobaciones/parte4.py > comprobaciones/parte4.txt      # otra media hora
npm i --no-save gpt-tokenizer@4.1.2 && node herramientas/repartos.mjs && node herramientas/cuenta-quijote.mjs
python3 comprobaciones/11.py > comprobaciones/11.txt && python3 comprobaciones/10.py /tmp/copias > comprobaciones/10.txt && python3 comprobaciones/parte2.py > comprobaciones/parte2.txt
python3 comprobaciones/parte1.py > comprobaciones/parte1.txt && node comprobaciones/redes.mjs > comprobaciones/redes.txt
```

## Cómo citarlo

Chanes Espigares, A. (2026). *Mirar y ver · IA · cómo piensa un modelo* (versión 0.1.0). AC Institut. <https://doi.org/10.5281/zenodo.25640931>

Ese DOI lleva siempre a la 0.1.0. Para recomendar el libro en general, usa <https://doi.org/10.5281/zenodo.25640930>, que lleva a la última versión.

## Versiones

Cada versión numerada se publica como *release* y queda archivada en Zenodo con su DOI. Guarda también el cuaderno vivo tal como estaba ese día. Antes de cada una se cambian `version` y la fecha en `CITATION.cff`, y `version` en `.zenodo.json` y en `package.json`. Las revisiones mensuales no llevan número: su fecha está en `datos/vivo/`.

## Datos y licencia

Datos: pingüinos de la estación Palmer (Horst, Hill y Gorman, *palmerpenguins*, CC0); cifras escritas a mano (E. Alpaydin y C. Kaynak, [UCI](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), CC BY 4.0).

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es), con el texto completo en `LICENSE`. Los programas escritos para el libro pueden copiarse, modificarse y compartirse libremente para aprender o enseñar. © Antonio Chanes Espigares · AC Institut.
