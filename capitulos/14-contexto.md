---
title: "La ventana de contexto"
subtitle: ¿Qué recuerda de lo que le has dicho?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Un camarero con una libreta de **una sola página** y muy mala memoria.

Cada vez que le hablas, lee la página entera desde arriba y te atiende. Parece que se acuerda de todo. Hasta que la página se llena. Entonces arranca las primeras líneas para que quepan las nuevas.

Tú sigues hablando. Él ya no sabe que eras alérgico.

## La pregunta

Le dices a un asistente cómo te llamas y diez mensajes después te llama por tu nombre. Pero en el [capítulo 10](10-entrenar.md) vimos que un modelo solo aprende al entrenar, y contigo no está entrenando.

Entonces, ¿dónde lo guarda? ¿Y cuánto le cabe?

## La idea

| El camarero | El modelo |
|---|---|
| La página de la libreta | La **ventana de contexto** |
| Leerla entera antes de contestar | Volver a leer **toda la conversación**, en cada mensaje |
| Arrancar las primeras líneas | Lo más viejo **se cae** |
| Lo que sabe de su oficio | Los **números** del modelo: no cambian al hablar contigo |
| Una ficha de cliente en el cajón | La **memoria** de la aplicación: notas que se vuelven a poner en la página |

## Construcción

### 1 · Lo que cabe en la página

La ventana de nuestro modelo es de **256 letras**. Muy poco: tres o cuatro turnos. Así se ve lo que en un asistente grande tarda horas en pasar.

:::{tip} Predice
Le dices tu nombre y después habláis de otra cosa. ¿Cuántos turnos aguantará?
:::

```{anywidget} ../widgets/ventana.mjs
{"nombre":"Rodrigo","otras":["¿Con qué letra empieza «queso»?","¿Cuál es el plural de «ventana»?","¿Quién es Rocinante?","¿Cuántas letras tiene «molino»?","¿Quién es Dulcinea?","¿Con qué letra acaba «caballo»?"],
"titulo":"El camarero y su página","etiqueta":"1 · La ventana","idea":"Dile tu nombre, habla de otra cosa y pregúntale cómo te llamas. Lo que queda por encima de la raya ya no lo ve.",
"nota":"Pulsa «Me llamo…» para empezar. Está contestando el modelo del capítulo 12, aquí mismo."}
```

Mientras tu nombre está en la página, acierta. Lo hemos medido con 705 conversaciones, algunas con tres turnos por medio: contestó bien **704**.

Y cuando se cae, no dice «no me acuerdo». Dice otro nombre, tan tranquilo.

### 2 · Lo relee todo, cada vez

Mira el contador «Leídas en total». Sube mucho más deprisa que la conversación.

Con turnos de 40 letras:

| Turno | Lee en ese turno | Lleva leídas |
|---|---|---|
| 1 | 40 | 40 |
| 2 | 80 | 120 |
| 5 | 200 | 600 |
| 10 | 400 | 2.200 |
| 20 | 800 | 8.400 |

El doble de turnos, casi **cuatro veces** más lectura. Por eso una conversación larguísima va más lenta, gasta más y, en muchos planes, agota antes el límite.

Los sistemas de verdad se guardan parte de las cuentas para no repetirlas todas. Pero lo que hay que tener delante sigue creciendo.

### 3 · ¿De qué sirve tener mucho delante?

Lo hemos medido con el modelo del *Quijote*. Le damos trozos del final del libro y miramos cuánto acierta según las letras que lleva leídas:

| Letras que tiene delante | Su favorita es la correcta |
|---|---|
| 1 | 34 % |
| 4 o 5 | 54 % |
| 8 o 9 | 60 % |
| Unas 30 | 60 % |
| Unas 65 | 62 % |
| Más de 200 | 61 % |

Con diez letras ya sabe casi todo lo que va a saber. Ver doscientas no le ayuda casi nada más: para acertar la letra siguiente, lo que importa está **muy cerca**.

Pero hay preguntas en las que lo de lejos lo es todo: el nombre que dijiste en la página 1 o la condición del segundo párrafo.

### 4 · Caber no es atender

Que algo esté en la página no quiere decir que se fije en ello.

En 2023, un grupo de investigadores probó a esconder un dato en distintos sitios de un texto largo, y después preguntaba por él. Los modelos lo encontraban mejor si estaba **al principio o al final**. En medio, bastante peor. Lo llamaron [*Lost in the Middle*](https://arxiv.org/abs/2307.03172), «perdido en el medio».

Los modelos de hoy lo llevan mejor. Aun así, tres costumbres no fallan:

- Pon lo importante **al principio o al final**, no enterrado.
- Si algo no se puede olvidar, **repítelo** en el mensaje en que haga falta.
- Para un tema nuevo, **conversación nueva**. La página limpia.

### 5 · Hablar no es enseñarle

Pulsa «Conversación nueva» en el visualizador. No queda nada. Los 1.857.867 números son exactamente los mismos que antes de que le hablaras.

Hay tres sitios donde puede estar lo que un asistente parece saber:

| Dónde | Qué guarda | Hasta cuándo |
|---|---|---|
| **Los números** | Lo que aprendió al entrenar | Hasta que lo vuelvan a entrenar |
| **La ventana** | Esta conversación y los archivos que le pasas | Hasta que se cae o abres otra |
| **La memoria de la aplicación** | Notas sobre ti: tu nombre, tus gustos | Hasta que las borras |

La tercera no es magia. Es la ficha en el cajón: la aplicación guarda unas notas y, al empezar, **las vuelve a poner en la página**. Se pueden leer y borrar. Conviene mirarlas de vez en cuando.

¿Y no aprende de mis conversaciones? Hablando, no. Otra cosa es que la empresa las guarde y las use más adelante para entrenar el modelo siguiente. Eso depende del producto, del plan y de tus ajustes, y lo veremos en el capítulo 20.

:::{note} Con fecha: 24 de diciembre de 2026
La ventana se mide en fichas, no en letras. [Claude Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview) tiene una de **un millón**.

¿Cuánto es? Hemos pasado el *Quijote* entero por un repartidor de los que publica OpenAI: **558.553 fichas**. En un millón cabe casi dos veces. Cada modelo reparte a su manera, así que tómalo como una idea del tamaño.
:::

::::{div}
:class: afondo
### 6 · Por qué no es infinita

En la atención del [capítulo 8](08-atencion.md), cada letra mira a todas las de antes y a sí misma. Con $n$ letras, son

```{math}
1 + 2 + \dots + n = \frac{n(n+1)}{2}
```

miradas por cabeza. Con 256, son 32.896. Con un millón de fichas, medio billón. Doblar la ventana multiplica las miradas por cuatro.

Y hay otro tope, más tonto. Nuestro modelo aprendió una fila de números para cada **lugar**, del 1 al 256. Para el puesto 257 no hay fila. Los grandes usan maneras de decir el lugar que se pueden estirar, y ahorran miradas con varios trucos. Pero todos tienen un tope.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El camarero | Nuestro modelo | Un asistente |
|---|---|---|---|
| Cuánto cabe | Una página | 256 letras | De cientos de miles a un millón de fichas |
| Qué hace al llenarse | Arranca lo de arriba | Se cae el turno más viejo | Se cae, se resume o te avisa |
| Qué queda al irte | Nada | Nada | Nada, o las notas de la aplicación |
:::

## Conexiones

- En **psicología**, la memoria de trabajo también es pequeña: con un número de teléfono nuevo en la cabeza cabe poco más. Y también se recuerda mejor lo primero y lo último de una lista.
- En **informática**, es la diferencia entre la memoria y el disco. Lo que no se guarda, se pierde al apagar.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"git","ruta":"/capitulos/commit","texto":"Guardar de verdad: una foto que sigue ahí mañana."},
{"libro":"python","ruta":"/capitulos/ficheros","texto":"Lo que no se escribe en un archivo se pierde al cerrar."},
{"libro":"c","ruta":"/capitulos/pila","texto":"La pila: lo último que entra es lo primero que se va."}
]}
```

## La grieta

Abre una conversación nueva en el visualizador y, sin decirle nada, pregúntale `¿Cómo me llamo?`.

Podría contestar «no me lo has dicho». Es lo único cierto.

A nosotros nos ha dicho «Te llamas Ellama». ¿Por qué no dice que no lo sabe?

## Ejercicios

1. **La página.** Una ventana de 200 letras y turnos de 40, contando pregunta y respuesta. ¿Cuántos turnos caben? Si dices tu nombre en el primero, ¿en qué turno deja de verlo?

2. **Lo que se lee.** Cada turno son 100 fichas. ¿Cuántas se han leído en total después de 10 turnos? ¿Y después de 20? ¿Por cuánto se ha multiplicado?

3. **¿Cabe?** El *Quijote* son 558.553 fichas para el repartidor que hemos usado. ¿Qué parte cabe en una ventana de 200.000?

4. **¿Dónde lo guarda?** Di si está en los **números**, en la **ventana** o en las **notas** de la aplicación:
   - a) Sabe que Rocinante es un caballo.
   - b) Sabe que el texto que acabas de pegar tiene tres faltas.
   - c) Hoy, en una conversación nueva, sabe que das clase en 2.º de Bachillerato.
   - d) Escribe en castellano.

5. **Colocar.** Vas a pegar unos apuntes de 40 páginas y a pedir diez preguntas de examen, sin usar el tema 3. ¿Dónde pones esa condición, y por qué?

6. **¿Verdadero o falso?**
   - a) Si le corriges un error, el modelo ya no lo cometerá con nadie más.
   - b) Una conversación el doble de larga cuesta más del doble.
   - c) Si un dato cabe en la ventana, lo tendrá en cuenta seguro.
   - d) Al abrir una conversación nueva, los números del modelo vuelven a su sitio.

::::{div}
:class: afondo
7. **Miradas.** ¿Cuántas hace una cabeza con 1.000 fichas? ¿Y con 2.000? ¿Cuánto se ha multiplicado?

8. **Resumir.** Para no llenar la ventana, cada 10 turnos de 100 fichas se cambian por un resumen de 100. ¿Cuántas fichas lee en el turno 30, contando ese turno? ¿Y sin resumir? ¿Qué se pierde?
::::

## Solucionario

1. Caben **cinco**. En el **sexto** hace falta sitio para el nuevo, y se cae el primero.
2. 100 × (1 + 2 + … + 10) = **5.500**. Con 20, 100 × 210 = **21.000**. Se ha multiplicado por **3,8**.
3. 200.000 / 558.553 = 0,36. Algo más de **un tercio**: no llegaría ni a acabar la primera parte.
4. a) **Números.** b) **Ventana.** c) **Notas**, que la aplicación ha vuelto a poner en la ventana. d) **Números.**
5. Al final, detrás de los apuntes, junto a lo que pides. O al principio y al final. En medio de 40 páginas es donde más fácil es que se le pase.
6. a) **Falso.** Lo corriges en esta ventana. Los números no cambian. b) **Verdadero.** Casi el cuádruple de lectura. c) **Falso.** Caber no es atender. d) **Falso.** Nunca se habían movido.

::::{div}
:class: afondo
7. 1.000 × 1.001 / 2 = **500.500**. Con 2.000, **2.001.000**. Casi exactamente por **cuatro**.
8. Los turnos 1 a 10 y 11 a 20 son ya dos resúmenes: 200. Del 21 al 30 hay diez turnos: 1.000. En total, **1.200**, en lugar de 3.000. Se pierde lo que no entró en el resumen. Y quien resume no sabe qué vas a preguntar luego.
::::
