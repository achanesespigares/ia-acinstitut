---
title: "Una neurona"
subtitle: ¿Cómo se convierte una suma en un sí o un no?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

El camarero pregunta: «¿Vais a tomar postre?».

El hambre que te queda empuja hacia el sí. El precio empuja hacia el no. Y luego estás tú: hay quien dice que sí antes de abrir la carta.

No haces la cuenta en voz alta, pero la haces. Pones en la balanza lo que empuja a un lado y a otro, y sale un «venga» o un «no, gracias».

## La pregunta

Un pingüino de Adelia y uno de Papúa tienen el pico distinto. Tienes las medidas del pico: largo y alto.

La recta del capítulo 2 da números sin tope: −4, 0,3, 1,8. Y aquí hace falta decidir entre dos.

¿Cómo se pasa de una suma cualquiera a «sí, con un 90 % de seguridad»?

## La idea

| El postre | La neurona |
|---|---|
| El hambre, el precio | Las **entradas** |
| Cuánto te importa cada cosa | Los **pesos**. Positivos a favor, negativos en contra |
| Lo goloso que eres de entrada | El **sesgo** |
| Ponerlo todo en la balanza | Multiplicar cada entrada por su peso, y **sumar** |
| «Venga» o «no, gracias» | **Aplastar** la suma entre 0 y 1 |

Multiplicar, sumar y aplastar. Una neurona artificial no hace nada más.

## Construcción

### 1 · Multiplicar y sumar

Del 0 al 10, tienes un 6 de hambre, y el postre cuesta 5 €. El hambre te pesa 0,8, y el precio, −0,6. Y hoy no estás muy goloso: −1.

> 0,8 × 6 − 0,6 × 5 − 1 = **0,8**

Sale positivo: gana el sí, por poco.

:::{tip} Predice
Si el postre sube a 8 €, ¿cuánto dará la suma? Calcúlalo antes de mover el mando.
:::

```{anywidget} ../widgets/neurona.mjs
{"modo":"suma","entradas":[{"nombre":"Hambre","min":0,"max":10,"valor":6,"peso":0.8},{"nombre":"Precio","unidad":" €","min":0,"max":12,"valor":5,"peso":-0.6}],"sesgo":-1,"pregunta":"¿Pides postre?",
"titulo":"Una neurona golosa","etiqueta":"1 · La suma","idea":"Aquí los pesos los pones tú. Mueve las entradas, después los pesos, y mira qué cambia más.",
"nota":"A la izquierda, lo que aporta cada cosa. A la derecha, la suma convertida en porcentaje."}
```

Prueba a poner el peso del precio a cero. El precio puede ser cualquiera: a la neurona le da igual. **Un peso es cuánta atención se le presta a algo.**

### 2 · Aplastar

La suma puede ser cualquier número. Un porcentaje, no. Hace falta algo que convierta cualquier suma en un número entre 0 y 1. Se usa esta curva en forma de S:

| La suma | −6 | −4 | −2 | 0 | 2 | 4 | 6 |
|---|---|---|---|---|---|---|---|
| Aplastada | 0,2 % | 2 % | 12 % | **50 %** | 88 % | 98 % | 99,8 % |

Mírala con calma, porque tiene dos zonas:

- **En el centro**, un cambio pequeño mueve mucho el resultado. Ahí la neurona está dudando.
- **En los extremos**, casi nada lo mueve. Ya está convencida.

Se llama **sigmoide**. Y a la operación de aplastar, sea con esta curva o con otra, se la llama **función de activación**.

### 3 · Que aprenda sola

Vamos con los pingüinos. Son 274, de dos especies. La neurona empieza con los pesos a cero y baja por la cuesta del error, igual que la recta.

:::{tip} Predice
Dale primero solo el largo del pico, después solo el alto y después los dos. ¿Con cuál se equivocará menos? ¿Cuánta diferencia esperas?
:::

```{anywidget} ../widgets/neurona.mjs
{"modo":"frontera","titulo":"Adelia o Papúa","etiqueta":"3 · Aprende","idea":"El color del fondo es lo que contesta la neurona en cada sitio. Donde cambia, está la frontera.",
"nota":"Sin aprender, no distingue nada. Elige qué le damos y pulsa «Aprender»."}
```

Con una sola medida se le escapan catorce o quince. **Con las dos, ninguno.**

Vale la pena pararse aquí. Ninguna de las dos medidas basta. Juntas, sí, porque la frontera puede inclinarse. Un pico de 45 mm puede ser de cualquiera de las dos especies; un pico de 45 mm **y además fino**, no.

### 4 · Leer los pesos

En una neurona sola, los pesos se pueden leer. Al acabar salen, más o menos, estos:

| | Peso | Se lee |
|---|---|---|
| Largo del pico | +1,5 por mm | Más largo, más Papúa |
| Alto del pico | −3,3 por mm | Más alto, más Adelia |

Ha aprendido que los de Papúa tienen el pico **largo y fino**. Nadie se lo ha dicho, y es lo mismo que te diría un biólogo.

Con cuidado: que un peso sea mayor no significa que esa medida importe más. Los picos varían varios milímetros de largo y solo uno o dos de alto. Para comparar pesos, las medidas tienen que ir en la misma escala.

### 5 · Sesenta y cuatro entradas

¿Y si en lugar de dos medidas le damos un dibujo? Una cifra escrita a mano, en una rejilla de 8 × 8. Son 64 cuadros, y cada uno es una entrada: cuánta tinta hay.

La neurona es la misma, con 64 pesos. Y como cada peso va con un cuadro, **los pesos también se pueden dibujar**.

:::{tip} Predice
Va a decidir si la cifra es un cero. ¿En qué cuadro crees que tendrá el peso más negativo?
:::

```{anywidget} ../widgets/cifras.mjs
{"modo":"una","titulo":"La neurona que busca ceros","etiqueta":"5 · 64 pesos","idea":"Elige una cifra, o píntala tú. La neurona multiplica cada cuadro por su peso y suma.",
"nota":"En el centro, lo que ha aprendido. Se parece a un cero visto en negativo: tinta en el anillo, y nada dentro."}
```

En 360 cifras que no había visto, se equivoca en una.

Pon tinta en el centro de un cero y mira cómo cae. Eso es lo que «sabe» esta neurona: que un cero está **vacío por dentro**. No sabe qué es un número, ni que el cero va antes del uno.

### 6 · ¿Por qué se llama neurona?

Porque quienes la inventaron, en los años cuarenta, se inspiraron en las del cerebro: recibe señales de otras, las junta, y si pasan de un punto, se dispara.

El parecido llega hasta ahí. Una neurona de verdad es una célula viva y muchísimo más complicada. Esta es una multiplicación, una suma y una curva. El nombre se quedó, y despista más de lo que ayuda.

### 7 · Probarlo en tu ordenador

```{literalinclude} ../programas/03-neurona.py
:language: python
```

Escribe `0.69`: un 69 % de postre. Con otra lista de pesos, la misma función distingue pingüinos o busca ceros.

::::{div}
:class: afondo
### 8 · Por qué la frontera es recta

La neurona duda, con un 50 %, justo cuando la suma vale cero:

```{math}
w_1 x + w_2 y + b = 0
```

Es la ecuación de una recta, y el vector $(w_1, w_2)$ es **perpendicular** a ella: señala hacia el lado del sí. Con tres entradas es un plano. Con 64 no se puede dibujar, pero la ecuación es la misma, y sigue partiendo el espacio en dos con un solo corte.

De ahí sale su límite. Lo que no se pueda separar con un corte recto, una neurona sola no lo puede aprender.

### 9 · Qué error se mide aquí

Para un sí o un no se usa otro error, la **entropía cruzada**. Si la respuesta correcta tenía una probabilidad $p$ según el modelo, el error es $-\ln p$.

Con $p = 1$, el error es cero. Con $p = 0{,}5$, es 0,69. Y con $p = 0{,}01$, estar muy seguro y equivocarse, sube a 4,6. Castiga sobre todo **el aplomo sin razón**.

Tiene, además, una propiedad muy bonita. Al derivar, la sigmoide se va, y la cuesta de cada peso queda en (predicho − real) × entrada. Es exactamente la del capítulo 2. La recta y la neurona aprenden con la misma regla.
::::

## Conexiones

- En matemáticas, multiplicar y sumar es un **producto escalar**. Mide cuánto se parecen dos vectores: la cifra y los pesos.
- La curva en forma de S es la misma que describe cómo se llena una pecera de peces o cómo corre un rumor: lento al principio, rápido en medio, lento al final. Se llama **curva logística**.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"r","ruta":"/capitulos/modelos","texto":"La regresión logística, que es una neurona con otro nombre."},
{"libro":"mojo","ruta":"/capitulos/vectorizar","texto":"Multiplicar y sumar muy deprisa: lo que más hace un ordenador al entrenar."}
]}
```

## La grieta

Un último encargo con los mismos pingüinos: **¿macho o hembra, sabiendo solo lo que pesa?**

Parece fácil. Los machos pesan más. Pero mira los datos:

| Pesa entre… | Son machos |
|---|---|
| 3,2 y 3,4 kg | 12 % |
| 4,0 y 4,2 kg | **91 %** |
| 4,8 y 5,0 kg | **12 %** |
| 5,4 y 5,6 kg | 100 % |

Sube, baja y vuelve a subir. La curva de una neurona solo sabe subir una vez.

## Ejercicios

1. **A mano.** Una neurona tiene pesos 0,5 y −1, y sesgo 1. Entran un 2 y un 3. ¿Cuánto da la suma? Con la tabla del apartado 2, ¿entre qué dos porcentajes estará el resultado?

2. **Elegir los signos.** Quieres una neurona que diga si mañana vas a llegar tarde. Entradas: minutos de tráfico, minutos de adelanto con que sales y número de alarmas que pones. ¿Qué signo tendrá cada peso?

3. **El sesgo.** Dos amigos tienen los mismos pesos para el postre. Con hambre 0 y precio 0, uno pide el 95 % de las veces, y el otro, el 5 %. ¿En qué se diferencian sus neuronas?

4. **¿Cuánto cambia?** La suma de una neurona pasa de 0 a 1. La de otra, de 5 a 6. ¿En cuál se mueve más la respuesta? ¿Por qué?

5. **Mirar los pesos.** Entrenas una neurona para reconocer si una cifra es un **1**. ¿Dónde esperas pesos positivos? ¿Y negativos? ¿Qué cifra crees que la confundirá más?

6. **¿Verdadero o falso?**
   - a) Un peso cero quiere decir que esa entrada no cuenta.
   - b) La neurona de los ceros sabe lo que es un cero.
   - c) Con dos entradas puede separar cosas que con una no se separan.
   - d) Una neurona artificial funciona como las del cerebro.

::::{div}
:class: afondo
7. **La frontera.** Una neurona tiene pesos 2 y −1, y sesgo −4. Escribe la ecuación de su frontera y di de qué lado cae el punto (3, 1).

8. **Aplomo.** Dos modelos dicen lo que creen de un pingüino que **es** de Papúa. El primero le da a Papúa un 40 %, y el segundo, un 2 %. Calcula la entropía cruzada de cada uno. ¿Cuántas veces mayor es la del segundo?
::::

## Solucionario

1. 0,5 × 2 − 1 × 3 + 1 = **−1**. Está entre −2 y 0, así que saldrá entre el 12 % y el 50 %. Exactamente, un 27 %.
2. Tráfico, **positivo**: empuja hacia llegar tarde. Adelanto, **negativo**. Alarmas, seguramente **negativo**. Aunque quizá quien pone cinco es porque se duerme: eso lo dirían los datos.
3. En el **sesgo**. El primero lo tiene positivo, alrededor de +3; el segundo, negativo, alrededor de −3.
4. En la primera: de 50 % a 73 %. La segunda pasa de 99,3 % a 99,8 %. En los extremos la curva es casi plana.
5. Positivos, en la columna del centro. Negativos, a los lados. La confundirán las cifras que son sobre todo un trazo vertical en el centro, como un 7 muy recto. O un 8 estrecho.
6. a) **Verdadero.** Multiplicado por cero, desaparece. b) **Falso.** Sabe dónde suele haber tinta. c) **Verdadero.** Es lo del apartado 3. d) **Falso.** Se inspiró en ellas, nada más.

::::{div}
:class: afondo
7. $2x - y - 4 = 0$. En (3, 1): 6 − 1 − 4 = 1, positivo. Cae del lado del **sí**.
8. −ln 0,4 = **0,92** y −ln 0,02 = **3,91**. Algo más de **cuatro** veces. Los dos se equivocan, pero el segundo estaba segurísimo.
::::
