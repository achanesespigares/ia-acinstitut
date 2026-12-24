---
title: "Elegir la siguiente letra"
subtitle: ¿Y si gana siempre la favorita?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Abre un chat en el móvil, escribe «Hoy» y mira encima del teclado. Hay tres palabras sugeridas.

Toca siempre la del medio, diez o quince veces, sin pensar.

Al principio parece una frase. Al cabo de un rato, lo normal es que dé vueltas sobre lo mismo.

## La pregunta

En el capítulo anterior entrenamos un modelo con el *Quijote*. Le das un principio y te devuelve una lista: cada letra, con lo probable que le parece que venga después.

Pero una lista no es una letra. **Alguien tiene que elegir.** ¿No basta con coger siempre la más probable?

## La idea

Piensa en una rifa. Quien compra más papeletas tiene más opciones, pero no gana siempre.

| La rifa | El modelo |
|---|---|
| Las papeletas de cada vecino | La **probabilidad** de cada letra |
| Sacar una papeleta | **Sortear** la letra siguiente |
| Darle el premio, sin sortear, a quien más compró | Elegir siempre **la más probable** |
| Cambiar cuánto pesa haber comprado muchas | La **temperatura** |
| Dejar fuera a quien compró muy pocas | Quedarse con **las primeras** |

El modelo pone las papeletas. No elige.

## Construcción

### 1 · Una lista de 75

El modelo conoce 75 letras, contando espacios, signos y mayúsculas. Cada vez les reparte el 100 % entre todas.

:::{tip} Predice
«El caballero entró en la vent…». ¿Qué letra pondrías tú? ¿Cuántas te parecen posibles?
:::

```{anywidget} ../widgets/letras.mjs
{"principio":"El caballero entró en la vent","titulo":"Lo que cree que viene después","etiqueta":"1 · La lista","idea":"El modelo está funcionando aquí, en tu navegador. Pulsa «Sortear» para elegir una letra y «Seguir» para ver la lista siguiente.",
"nota":"Tres letras se reparten casi todo: la `a` (venta, ventana), la `e` (ventera) y la `u` (ventura). Las otras 72 apenas cuentan.",
"controles":["principio"]}
```

Avanza unas cuantas letras y fíjate en **dónde duda**. Al empezar una palabra casi todo le vale. Cuando ya lleva media, lo tiene claro.

Lo hemos medido con una parte del libro que el modelo no había visto. Antes de la primera letra de una palabra, su favorita tiene de media un 24 %. Con cuatro letras ya leídas, un 82 %.

Tú también acabas las frases de los demás. Y casi nunca adivinas cómo empiezan.

### 2 · Siempre la favorita

Quitemos la rifa. Que gane siempre la que más tiene.

:::{tip} Predice
El modelo elegirá, cada vez, la mejor opción. ¿Saldrá el mejor texto?
:::

```{anywidget} ../widgets/letras.mjs
{"principio":"La luna","titulo":"El que nunca se arriesga","etiqueta":"2 · Sin sortear","idea":"Pulsa «Escribir 120».","azar":false,
"nota":"Sin sorteo: gana siempre la más alta."}
```

«De la cabeza de la cabeza de la cabeza.» No está roto. Mira por qué pasa:

1. Después de «de la», lo más probable es «cabeza».
2. Después de «cabeza», lo más probable es «de la».
3. Y vuelta a empezar.

De vez en cuando gana otra cosa, una coma, y parece que se escapa. Pero al poco vuelve a caer en lo mismo. Como nunca se arriesga, **siempre acaba pasando por los mismos sitios**.

Pulsa «Empezar de nuevo» y repítelo. Sale lo mismo, letra por letra: sin rifa no hay sorpresa posible.

Elegir lo mejor en cada paso no da lo mejor al final. Te pasa igual si en cada cruce tomas la calle más ancha: puedes acabar dando vueltas a la manzana.

### 3 · La rifa

Ahora, con papeletas. Pon todas las letras en una tira, cada una con un trozo tan largo como su probabilidad. Tira un alfiler a ciegas y mira dónde cae.

:::{tip} Predice
Si escribes dos veces 120 letras desde el mismo principio, ¿cuánto tardarán los dos textos en separarse?
:::

```{anywidget} ../widgets/letras.mjs
{"principio":"Sancho miró a su amo y","titulo":"El alfiler y la tira","etiqueta":"3 · Se sortea","idea":"La tira de arriba es la rifa. El alfiler cae en un punto cualquiera, y gana la letra que haya debajo.",
"nota":"Mira los tamaños antes de sortear. El trozo largo gana más veces, pero no siempre."}
```

En Python son dos líneas, porque `random.choices` ya sabe hacer rifas:

```{literalinclude} ../programas/11-elegir-1.py
:language: python
```

Ejecútalo varias veces. Con diez letras puede salir cualquier cosa. En cien mil rifas, la `a` nos ha salido el 60,2 % de las veces; la `e`, el 29,7 %, y la `u`, el 10,2 %.

Por eso, si haces dos veces la misma pregunta a un asistente, puede contestarte distinto. No ha cambiado de opinión: **ha vuelto a tirar el alfiler**.

### 4 · La temperatura

El texto sorteado ya no da vueltas, pero a ratos desvaría. ¿Se puede sortear con más prudencia?

Sí: cambiando los trozos de la tira antes de tirar. Eso hace la **temperatura**. Prueba con tres letras y sin ordenador:

| Letra | Tal cual | Fría (½): eleva al cuadrado | Caliente (2): haz la raíz |
|---|---|---|---|
| a | 60 % | 0,36 → **78 %** | 0,77 → **47 %** |
| e | 30 % | 0,09 → **20 %** | 0,55 → **33 %** |
| u | 10 % | 0,01 → **2 %** | 0,32 → **19 %** |

La flecha es repartir otra vez el 100 %. En la columna fría, 0,36 + 0,09 + 0,01 suman 0,46, y 0,36 de 0,46 es el 78 %.

- **En frío**, la que iba ganando gana más. Muy en frío, siempre: es el apartado 2.
- **En caliente**, se igualan. Muy en caliente, da lo mismo una letra que otra.
- **Con temperatura 1**, se queda como estaba.

El orden no cambia nunca. Cambia la distancia.

```{anywidget} ../widgets/letras.mjs
{"principio":"El caballero entró en la vent","titulo":"Estirar y aplastar la tira","etiqueta":"4 · Temperatura","idea":"Mueve la temperatura y mira las barras. Después, escribe 120 letras con cada una.",
"nota":"A temperatura 1, las probabilidades tal como las da el modelo.","controles":["temperatura"]}
```

Y ahora, las tres a la vez, desde el mismo principio:

```{anywidget} ../widgets/letras.mjs
{"principio":"Sancho miró a su amo y","titulo":"Frío, templado y caliente","etiqueta":"4 · Las tres","idea":"El mismo modelo y el mismo principio. Solo cambia la temperatura.","compara":[0.2,0.8,1.6]}
```

El frío se repite. El caliente inventa palabras. En medio está lo que suena a *Quijote*.

### 5 · Las que casi nunca

Queda un problema pequeño que se hace grande. Hay muchas letras con una probabilidad ridícula, pero son muchas, y el alfiler cae muchas veces.

:::{tip} Predice
Si en cada letra hay un 2 % de opciones de que salga una rara, ¿qué opciones hay de que en 120 letras no salga ninguna?
:::

Un 2 % parece poco. Pero para que no salga ninguna tienes que librarte **120 veces seguidas**: 0,98 multiplicado por sí mismo 120 veces es 0,09. Nueve de cada cien.

El 2 % no es inventado. En 8.000 letras sorteadas con nuestro modelo, unas dos de cada cien tenían menos del 1 % de probabilidad. Y una sola letra rara estropea lo que viene detrás, porque el modelo la toma por buena y sigue desde ahí.

El remedio: que solo entren en la rifa las primeras, y repartir otra vez el 100 % entre ellas.

```{anywidget} ../widgets/letras.mjs
{"principio":"Don Quijote de la Mancha ","titulo":"Solo entran las primeras","etiqueta":"5 · Dejar fuera la cola","idea":"Empieza con todas. Después deja entrar solo a cinco y compara.",
"nota":"Aquí empieza una palabra, y el modelo reparte mucho. Fíjate en cuánto suman «las otras».","controles":["quedan"]}
```

Se llama *top-k*, «las k primeras». Con `k = 1` vuelves al apartado 2: la favorita y sus vueltas.

### 6 · La favorita no es la verdad

Este es el malentendido más común: «le bajo la temperatura para que no se equivoque».

```{anywidget} ../widgets/letras.mjs
{"principio":"La capital de España es ","titulo":"Frío y seguro de sí mismo","etiqueta":"6 · Cuidado","idea":"Temperatura 0,1: el modelo dice lo que le parece más probable, casi sin sorteo. Pulsa «Escribir 120».",
"nota":"Le hemos preguntado a un modelo que solo ha leído el Quijote.","temperatura":0.1,"controles":["temperatura","principio"]}
```

No ha dicho «Madrid». Nunca ha tenido por qué saberlo: solo sabe qué letras suelen ir detrás de otras en el *Quijote*.

La temperatura decide **cuánto se arriesga**, no cuánto sabe. En frío, un modelo que se equivoca se equivoca siempre igual y con el mismo aplomo.

Los modelos grandes han leído muchísimo más y aciertan esta y muchas otras. Pero el mecanismo es el mismo, y el aviso también.

### 7 · Probarlo en tu ordenador

El reparto de la temperatura cabe en tres líneas:

```{literalinclude} ../programas/11-elegir-2.py
:language: python
```

```text
0.5 [0.78, 0.2, 0.02]
1 [0.6, 0.3, 0.1]
2 [0.47, 0.33, 0.19]
```

`p ** (1 / temperatura)` es la cuenta de la tabla. Con temperatura ½ el exponente es 2, el cuadrado. Con temperatura 2 es ½, la raíz.

::::{div}
:class: afondo
### 8 · De dónde salen las papeletas

El modelo no escribe probabilidades. Escribe **notas**: un número por letra, que puede ser negativo y no tiene tope. Para convertirlas se usa la función exponencial:

```{math}
p_i = \frac{e^{\,z_i/T}}{\sum_j e^{\,z_j/T}}
```

Aquí $z_i$ es la nota de cada letra y $T$, la temperatura. Se llama *softmax*. La exponencial hace que todo salga positivo; dividir por la suma hace que todo sume 1.

¿Y nuestra cuenta de elevar a $1/T$? Es la misma. Con temperatura 1, la probabilidad es $e^{z_i}$ dividido por la suma. Si la elevas a $1/T$, el exponente queda en $z_i/T$, y al repartir otra vez el 100 % lo demás se va.

Si has estudiado física, ya habías visto esta fórmula. Es la **distribución de Boltzmann**: cómo se reparten las partículas entre niveles de energía según la temperatura. En frío, casi todas en el nivel más bajo. En caliente, por todas partes. De ahí viene el nombre.
::::

:::{note} Con fecha: 24 de diciembre de 2026
La temperatura fue durante años un mando que cualquiera podía tocar al programar con estos modelos. En varios de los actuales ya no lo es:

- **Claude Opus 5.6:** la [guía de Anthropic](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide) pide no enviarla. La petición puede dar error, aunque lleves el valor de siempre.
- **Gemini 3:** la [guía de Google](https://ai.google.dev/gemini-api/docs/gemini-3) recomienda dejarla en 1. Avisa de que, por debajo, el modelo puede empezar a dar vueltas. Ya sabes por qué.

Esto cambia cada pocos meses. Por eso va aquí, con su fecha, y no en el texto. En el cuaderno vivo estará al día.
:::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El teclado del móvil | Nuestro modelo | Un asistente |
|---|---|---|---|
| Qué pieza elige | Una palabra | Una letra | Una ficha: un trozo de palabra |
| Cuántas hay | Te enseña tres | 75 | Decenas o cientos de miles |
| Quién elige | Tú | El alfiler | El alfiler |
:::

## Conexiones

- En **probabilidad**, la tira y el alfiler son una manera general de sortear cualquier cosa. Tiras un número entre 0 y 1 y miras en qué tramo de las probabilidades acumuladas cae.
- En **física**, la temperatura de este capítulo es la de verdad: la misma fórmula, con letras en lugar de partículas.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/csv-math-random","texto":"El módulo random: azar que se puede repetir."},
{"libro":"r","ruta":"/capitulos/distribuciones","texto":"Qué es una distribución, y cómo se sortea con ella."},
{"libro":"julia","ruta":"/capitulos/probabilidad","texto":"Simular miles de veces para ver a qué tiende el azar."}
]}
```

## La grieta

Vuelve al primer visualizador y escribe como principio `¿Cómo te llamas?`

No contesta. Sigue escribiendo su novela, porque es lo único que ha aprendido: continuar.

Un asistente también continúa. Entonces, ¿por qué a ti sí te responde?

## Ejercicios

1. **El alfiler.** La tira está en este orden: `a` 50 %, `e` 30 %, `o` 15 %, `u` 5 %. El alfiler es un número entre 0 y 1. ¿Qué letra sale con 0,62? ¿Y con 0,97?

2. **Temperatura a mano.** Un modelo duda entre dos letras: 80 % y 20 %. ¿Cómo quedan con temperatura ½? ¿Y con temperatura 2? Antes de calcular, di cuál de las dos se acercará más al 50 %.

3. **¿Cuál es cuál?** Los tres siguen a «Sancho miró a su amo y». Uno se escribió con temperatura 0,2, otro con 0,8 y otro con 1,6.
   - A: *a consejo a los ojos, atento a saber por amor de que no tuviese habiendo pasado en posturas*
   - B: *Salso; lo cual, plrezcando! Y es Anselmo, entonces, enemoseréma, verdadero*
   - C: *a la cabeza de la cabeza de la mano, y de la cual se le pusiera en la cabeza de la mano*

4. **La mala suerte se acumula.** En cada letra hay un 2 % de opciones de que salga una rara. ¿Qué opciones hay de que salga alguna en 50 letras?

5. **Buscar la duda.** En el primer visualizador, prueba con `Don Quijote de la Manch` y luego con `Don Quijote de la Mancha ` (acaba en un espacio). ¿Cuánto tiene la favorita en cada caso? ¿Por qué cambia tanto?

6. **¿Verdadero o falso?**
   - a) Si gana siempre la más alta, el mismo principio da siempre el mismo texto.
   - b) Con temperatura 1 gana siempre la favorita.
   - c) Bajar la temperatura hace que el modelo diga más verdades.
   - d) Con una temperatura altísima, todas las letras tienen casi las mismas opciones.

::::{div}
:class: afondo
7. **Al revés.** Con temperatura ½, dos letras han quedado en 90 % y 10 %. ¿Cuánto tenían antes?

8. **Las que juntan el 90 %.** Otra manera de recortar, *top-p*: entran las más altas hasta que entre todas sumen al menos el 90 %. Con la lista del ejercicio 1, ¿cuáles entran? ¿Con qué probabilidades quedan?
::::

## Solucionario

1. Con 0,62 sale la `e`: su trozo va de 0,50 a 0,80. Con 0,97 sale la `u`, que ocupa el final, de 0,95 a 1.
2. Se acerca al 50 % la caliente, porque iguala.
   - **½:** los cuadrados son 0,64 y 0,04, que suman 0,68. Quedan en **94,1 %** y **5,9 %**.
   - **2:** las raíces son 0,894 y 0,447: una es el doble de la otra. Quedan en **66,7 %** y **33,3 %**.
3. C es la fría (0,2): da vueltas. B es la caliente (1,6): inventa palabras. A es la templada (0,8): no quiere decir nada, pero suena a *Quijote*.
4. De que no salga ninguna, 0,98 elevado a 50: un 36,4 %. De que salga alguna, el resto: **63,6 %**.
5. En `Manch`, la `a` tiene más del 99 %: solo cabe una palabra. Después del espacio, la favorita ronda el 13 %, porque ahí empieza una palabra nueva y puede ser casi cualquiera.
6. a) **Verdadero.** No hay sorteo. b) **Falso.** Gana según su probabilidad; pierde muchas veces. c) **Falso.** Solo se arriesga menos. d) **Verdadero.**

::::{div}
:class: afondo
7. La temperatura ½ elevó al cuadrado, así que hay que hacer la raíz: 0,949 y 0,316. Suman 1,265. Tenían **75 %** y **25 %**. Compruébalo: 0,75² es nueve veces 0,25², y 90 es nueve veces 10.
8. `a` y `e` suman 80 %, y no llegan. Con la `o` suman 95 %, y ya basta. La `u` se queda fuera. Repartiendo otra vez entre las tres: **52,6 %**, **31,6 %** y **15,8 %**.
::::
