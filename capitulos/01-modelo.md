---
title: "Qué es un modelo"
subtitle: ¿Qué hay dentro de una predicción?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

La frutera coge un melón, lo mira un segundo y dice: «Dos kilos y medio». Lo pone en la báscula y acierta, gramo más, gramo menos.

No lo ha pesado con la mano. Ha visto miles de melones, y cada uno pasó después por la báscula.

Si le preguntas cómo lo hace, no sabrá decirte. Pero tiene una regla en la cabeza: cuanto más grande, más pesa. Y sabe **cuánto** más.

## La pregunta

En la Antártida es fácil medirle la aleta a un pingüino. Subirlo a una báscula cuesta bastante más.

Tenemos la aleta y la masa de 342. Llega uno nuevo, y su aleta mide 200 mm. ¿Cuánto dirías que pesa?

## La idea

| La frutera | Un modelo |
|---|---|
| Lo que mira: el tamaño | La **entrada** |
| Lo que dice: dos kilos y medio | La **predicción** |
| Su regla | Una **cuenta** |
| «Cuánto más» pesa si es más grande | Los **parámetros**: los mandos de esa cuenta |
| Los miles de melones | Los **datos** |
| Lo que se desvía de la báscula | El **error** |

Un modelo es eso: **una cuenta con mandos**. Los datos dicen dónde hay que poner cada mando.

## Construcción

### 1 · Una regla con dos mandos

La regla más sencilla que se nos ocurre: tanta masa para una aleta de 200 mm, y tantos gramos más por cada milímetro que pase de ahí.

> masa = **altura** + **pendiente** × (aleta − 200)

Dos mandos, *altura* y *pendiente*. Con una altura de 3.500 g y una pendiente de 50 g, un pingüino con una aleta de 210 mm pesaría 3.500 + 50 × 10, o sea, 4.000 g.

:::{tip} Predice
¿Cuántos gramos crees que pesa de más un pingüino por cada milímetro de aleta? ¿Cinco? ¿Cincuenta? ¿Quinientos? Dilo antes de tocar nada.
:::

```{anywidget} ../widgets/recta.mjs
{"modo":"mano","titulo":"Ajústala tú","etiqueta":"1 · A mano","idea":"Mueve los dos mandos hasta que la recta pase por el medio de la nube.",
"nota":"Cada punto es un pingüino. Cada raya rosa, lo que se equivoca la regla con él."}
```

Acabas de hacer, a mano, lo que se llama **entrenar un modelo**: mover los mandos hasta que falle poco.

### 2 · Cuánto se equivoca

Para saber si una recta es mejor que otra hay que medirlo. Con cada pingüino se mira cuánto se desvía, sin importar si es por arriba o por abajo, y se hace la media.

Con altura 3.500 y pendiente 50, tres pingüinos de verdad:

| Aleta | La regla dice | Pesaba | Se equivoca en |
|---|---|---|---|
| 181 mm | 2.550 g | 3.750 g | 1.200 g |
| 193 mm | 3.150 g | 3.450 g | 300 g |
| 215 mm | 4.250 g | 5.300 g | 1.050 g |

Un error suelto no dice mucho. La media de los 342, sí: 665 g.

¿Es poco o es mucho? Para saberlo hace falta con qué comparar. Si a todos les dijéramos «4.202 g», que es la masa media, sin mirar la aleta, fallaríamos en 676 g. Así que esa recta **casi no ha servido de nada**.

Una bien puesta baja a 313 g. Ha partido el error por la mitad.

### 3 · Todos fallan

Hay cuatro pingüinos con la aleta de 200 mm justos. Pesaban 3.400, 3.800, 3.975 y 4.050 g.

:::{tip} Predice
¿Puede haber una regla que mire solo la aleta y acierte con los cuatro?
:::

No. A la misma entrada, la misma respuesta. Y son cuatro masas distintas.

Por eso el error no llega nunca a cero, y no es culpa de la recta. Es que la masa depende de más cosas: la especie, el sexo, si ha comido hoy. **La aleta no lo cuenta todo.**

Un modelo no es una copia de la realidad. Es una simplificación, y la pregunta útil no es «¿es verdad?», sino «¿falla poco para lo que lo necesito?».

### 4 · Fuera de lo que ha visto

La aleta más corta de nuestros datos mide 172 mm, y la más larga, 231.

:::{tip} Predice
¿Qué dirá la regla de una aleta de 100 mm? ¿Avisará de que no ha visto ninguna así?
:::

```{anywidget} ../widgets/recta.mjs
{"modo":"fuera","titulo":"Donde no hay datos","etiqueta":"4 · Fuera","idea":"Mueve el largo de la aleta y sal de la zona blanca.",
"nota":"En la zona blanca hay pingüinos medidos. En la gris, no."}
```

Un pingüino de −812 g. Y lo dice igual que lo demás, sin dudar.

Guarda esta imagen. Te servirá para el resto del libro, y para todos los asistentes que uses: **un modelo contesta siempre**. No sabe dónde acaba lo que ha visto.

### 5 · No dice por qué

La recta acierta bastante, así que es tentador leerla como una causa: «le crece la aleta y por eso pesa más».

El modelo no ha dicho eso. Los pingüinos grandes tienen grandes las dos cosas. Si a uno le estirases la aleta, no engordaría.

Que dos cosas vayan juntas basta para **predecir**. Para **explicar**, no.

### 6 · ¿Y los que hablan?

Son lo mismo, con más mandos.

| | La recta | El modelo del capítulo 11 | Un asistente |
|---|---|---|---|
| Entrada | Una aleta | Un trozo de texto | Tu pregunta y todo lo anterior |
| Predicción | Una masa | La letra siguiente | El siguiente trozo de palabra |
| Datos | 342 pingüinos | El *Quijote* | Una parte enorme de internet, libros y código |
| Mandos | 2 | 1.857.867 | Miles de millones |

Cambia lo que entra, lo que sale y cuántos mandos hay. No cambia la idea. Y tampoco los avisos de los apartados 3, 4 y 5.

### 7 · Probarlo en tu ordenador

El modelo entero son dos líneas:

```{literalinclude} ../programas/01-modelo.py
:language: python
```

Escribe `3650 4900`. Los mandos son `pendiente` y `altura`; lo demás no cambia nunca.

::::{div}
:class: afondo
### 8 · La mejor respuesta sin mirar nada

Si la recta está tumbada, a todos les dice lo mismo. ¿Qué número conviene decir?

Hemos dicho la media, 4.202 g, y el error es 676 g. Pero con la **mediana**, 4.050 g, baja a 666 g.

No es casualidad. Si mides el error quitando el signo, lo mejor es la mediana: el valor que deja a la mitad por encima y a la mitad por debajo. Muévete un gramo hacia arriba desde ahí y te alejas de más pingüinos de los que te acercas.

La media es la mejor respuesta cuando los errores se elevan **al cuadrado**, que es lo que haremos en el capítulo 2. La manera de medir el error decide qué respuesta es «la mejor». Conviene saber cuál está usando quien te enseña un modelo.
::::

## Conexiones

- En matemáticas, un modelo es una **función con parámetros**. Con $f(x) = mx + n$ llevas años usando uno; ahora $m$ y $n$ no te los da el enunciado, los dan los datos.
- En física, la ley de Hooke es un modelo con un solo mando, la constante del muelle. También falla fuera de donde se midió: estira demasiado y el muelle no vuelve.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"r","ruta":"/capitulos/modelos","texto":"La misma recta, ajustada con una sola orden."},
{"libro":"r","ruta":"/capitulos/proyecto-pinguinos","texto":"De dónde salen estos pingüinos, y cómo se limpian los datos."}
]}
```

## La grieta

Has tardado un rato en colocar **dos** mandos. Mover uno estropeaba el otro.

El modelo del *Quijote* tiene 1.857.867.

Nadie los ha puesto a mano. ¿Quién, entonces?

## Ejercicios

1. **Usar la regla.** Con altura 4.150 g y pendiente 50 g, ¿cuánto pesaría un pingüino con una aleta de 190 mm? ¿Y de 215?

2. **Medir el error.** Con esa misma regla, dos pingüinos de 190 y 215 mm pesaban en realidad 3.800 y 4.700 g. ¿Cuál es el error medio?

3. **Nombrar las piezas.** Una aplicación calcula lo que tardarás en llegar a casa según la distancia y la hora. Di cuál es la entrada, cuál la predicción, qué datos necesita y qué sería el error.

4. **¿Con qué lo comparas?** Un anuncio dice: «Nuestro sistema adivina si lloverá mañana, y acierta el 90 % de los días». En esa ciudad llueve uno de cada diez. ¿Es bueno?

5. **Fuera de rango.** Una regla calcula la altura de una persona según su edad, y se ha hecho con niños de 4 a 14 años: 6 cm más cada año, y 100 cm a los 4. ¿Qué altura da a los 40? ¿Qué ha pasado?

6. **¿Verdadero o falso?**
   - a) Si un modelo falla, es que está mal hecho.
   - b) Los parámetros los deciden los datos.
   - c) Un modelo avisa cuando le preguntas algo que no ha visto.
   - d) Si dos cosas van juntas, una es la causa de la otra.

::::{div}
:class: afondo
7. **Media o mediana.** Cinco amigos tardan en llegar 10, 11, 12, 13 y 54 minutos. Si tienes que decir un solo número y te cobran un euro por cada minuto de error, ¿cuál dices? ¿Cuánto pagas? ¿Y si dices la media?

8. **¿Dónde se vuelve absurda?** Con pendiente 49,69 y altura 4.156, ¿para qué aleta predice exactamente 0 g?
::::

## Solucionario

1. 4.150 + 50 × (−10) = **3.650 g**. 4.150 + 50 × 15 = **4.900 g**.
2. Se equivoca en 150 g y en 200 g. La media es **175 g**.
3. Entrada: la distancia y la hora. Predicción: los minutos. Datos: muchos viajes anteriores, con lo que se tardó en cada uno. Error: la diferencia entre lo que dijo y lo que tardaste.
4. No. Quien diga **siempre «no lloverá»** acierta también el 90 %. Sin comparar con lo más tonto que se puede hacer, un porcentaje no dice nada.
5. 100 + 6 × 36 = **316 cm**. La regla vale entre los 4 y los 14 años. Fuera de ahí sigue sumando, porque nadie le ha dicho que se deja de crecer.
6. a) **Falso.** Todos fallan. Importa cuánto y dónde. b) **Verdadero.** c) **Falso.** Contesta igual. d) **Falso.** Puede haber algo detrás de las dos.

::::{div}
:class: afondo
7. La mediana, **12**: pagas 2 + 1 + 0 + 1 + 42 = 46 €. La media es 20, y pagarías 10 + 9 + 8 + 7 + 34 = 68 €. El que llega tardísimo arrastra a la media, pero no a la mediana.
8. Hay que bajar 4.156 g a razón de 49,69 g por milímetro: 4.156 / 49,69 = 83,6 mm menos. Es decir, para una aleta de **116,4 mm**.
::::
