---
title: "Medir si es bueno"
subtitle: ¿Cómo se sabe cuál es mejor?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Buscas dónde cenar. Un sitio tiene un 4,9 con ocho opiniones. Otro, un 4,6 con dos mil trescientas.

¿A cuál vas?

Casi todo el mundo duda, y hace bien. Un 4,9 con ocho opiniones pueden ser ocho amigos.

## La pregunta

Cada semana sale un modelo «mejor que todos los demás», con su tabla y su porcentaje. ¿Qué hay detrás de ese número? ¿Cuándo hay que creérselo?

## La idea

| Los restaurantes | Los modelos |
|---|---|
| Un inspector con una lista | Un **examen** con las respuestas sabidas |
| La gente vota | Una **arena**: dos respuestas, a ciegas, y se elige |
| Ocho opiniones | Pocas preguntas: manda la **suerte** |
| Los amigos del dueño | Preguntas que ya había visto: examen **filtrado** |
| Una nota para la comida, el ruido y el precio | Un número que **esconde** lo que a ti te importa |

## Construcción

### 1 · Votar a ciegas

Para escribir bien no hay respuesta correcta, pero sí se puede elegir. Eso ya lo sabes del concurso de tortillas.

Hay seis autores: cuatro tamaños de nuestro modelo, el que solo cuenta de cinco en cinco letras del [capítulo 10](10-entrenar.md) y el propio Cervantes, con trozos del final del *Quijote*.

:::{tip} Predice
¿Reconocerás siempre a Cervantes? ¿Cuántos votos harán falta para que la clasificación se quede quieta?
:::

```{anywidget} ../widgets/arena.mjs
{"titulo":"La arena","etiqueta":"1 · Votar","idea":"Dos textos sin firma. Elige el que te parezca mejor escrito. Los autores salen después.",
"nota":"Son textos cortados a la misma longitud. Vota unas cuantas veces antes de mirar la clasificación."}
```

Dos cosas importan mucho aquí:

- **Que sea a ciegas.** Si supieras cuál es Cervantes, lo votarías por serlo.
- **Quién vota.** El programa de los 300 votos solo mira si las palabras existen. Con ese criterio, el que cuenta de cinco en cinco **puntúa más que Cervantes**: conoce el 97 % de las palabras que usa, y Cervantes, el 95 %. No escribe mejor. Copia trozos del libro, mientras que Cervantes, al final, todavía saca palabras que no había usado. Otro jurado, otro orden.

Así se compara a los asistentes grandes en la arena más conocida, que nació como [Chatbot Arena](https://arxiv.org/abs/2403.04132). Escribes lo que quieras, contestan dos modelos sin nombre y votas. Cuando lo contaron en un artículo, en 2024, llevaban más de 240.000 votos.

### 2 · La suerte

La otra manera es un examen. Preguntas con respuesta, y a corregir.

Hemos examinado a dos modelos a medio hacer. Aprenden a responder como el del capítulo 12, pero **A** ha practicado 600 pasos y **B**, 500. Con 1.000 preguntas de palabras nuevas, A acierta el **61 %** y B, el **56 %**.

A es mejor. Pero nadie hace mil preguntas para presumir.

:::{tip} Predice
Hacemos un examen de 20 preguntas. ¿Cuántas veces de cada cien **no** ganará A?
:::

```{anywidget} ../widgets/suerte.mjs
{"titulo":"El examen corto","etiqueta":"2 · Veinte preguntas","idea":"Cada examen coge al azar unas cuantas de las mil. Las respuestas son las que dieron de verdad.",
"nota":"A acierta el **{A}** y B el **{B}**. Haz unos cuantos exámenes de uno en uno, y después 500."}
```

| Preguntas del examen | De cada 100 exámenes, A no gana en… |
|---|---|
| 10 | 56 |
| 20 | **38** |
| 50 | 17 |
| 100 | 6 |
| 300 | menos de 1 |

Con veinte preguntas, el bueno se queda sin ganar **más de una de cada tres veces**. Y la diferencia existe: son casi cinco puntos. Si un titular sale de un examen así, vale muy poco.

### 3 · Más o menos

¿Cuánto hay que fiarse de un porcentaje? Hay una cuenta que se hace de cabeza. Divide 100 entre la raíz del número de preguntas:

| Preguntas | Margen |
|---|---|
| 25 | ± 20 puntos |
| 100 | ± 10 |
| 400 | ± 5 |
| 1.000 | ± 3 |
| 10.000 | ± 1 |

Un 82 % con 100 preguntas es «entre 72 y 92». Otro que saca un 85 % **no ha demostrado nada**.

Cuatro veces más preguntas solo parten el margen por la mitad. Es la raíz. Por eso medir bien es caro.

### 4 · El examen filtrado

En el capítulo 12 apartamos una de cada cinco palabras. ¿Y si no lo hubiéramos hecho?

| El modelo A | Con palabras que practicó | Con palabras nuevas |
|---|---|---|
| ¿Con qué letra empieza…? | 100 % | 99 % |
| ¿Cuántas letras tiene…? | 58 % | 53 % |
| ¿Cuál es el plural de…? | **87 %** | **49 %** |
| ¿Cómo me llamo? | **85 %** | **32 %** |

Es el mismo modelo, el mismo día. Con lo que ya había visto parece que sabe hacer plurales. Con palabras nuevas falla la mitad: **muchos se los había aprendido de memoria**. Es el [capítulo 5](05-memorizar.md) otra vez.

Los modelos grandes han leído una parte enorme de internet. Y los exámenes famosos **están en internet**, muchas veces con las soluciones. Nadie tiene por qué haber hecho trampa para que algunas preguntas se hayan colado entre lo leído.

Por eso se hacen exámenes nuevos, con preguntas que no se publican. Y por eso un examen público va perdiendo valor con el tiempo, como uno que ya circula por los grupos de clase.

### 5 · Un número esconde

Dos modelos más, con palabras nuevas. Uno había leído el *Quijote* y ha practicado 600 pasos: es A. El otro no había leído nada y ha practicado 1.000.

| | Leyó y practicó 600 | No leyó y practicó 1.000 |
|---|---|---|
| **De media** | **61 %** | **57 %** |
| Con qué letra empieza | 100 % | 99 % |
| Con qué letra acaba | 92 % | 74 % |
| Cuántas letras tiene | 55 % | **82 %** |
| El plural | **49 %** | 26 % |
| Al revés | 11 % | 7 % |

De media se parecen. Por dentro, no. El que había leído acierta casi el doble de plurales. El otro, que ha practicado más, cuenta mucho mejor. ¿Cuál es mejor? **Depende de si vas a contar o a hacer plurales.**

Pregunta siempre **de qué** es la nota. Un modelo puede ser el primero programando y malo en catalán. Puede acertar mucho y, como vimos en el [capítulo anterior](15-inventar.md), inventar mucho.

### 6 · Tu propio examen

El mejor examen es el tuyo. Se hace en una tarde:

1. **Junta veinte casos de verdad.** Cosas que le pides cada semana, no preguntas ingeniosas.
2. **Escribe antes** qué tendría que tener una buena respuesta. Si lo escribes después, te convencerá lo que te haya dado.
3. **Mezcla y tapa los nombres.** Que te los pase otra persona, o un programa.
4. **Apunta los fallos por clases.** ¿Se inventa datos? ¿No hace caso? ¿Se alarga?
5. **Guárdalo.** El mes que viene saldrá otro modelo, y en media hora sabrás si a ti te sirve.

Con veinte casos no distinguirás un 80 de un 85. Pero sí verás **en qué falla**, que es lo que necesitas saber.

::::{div}
:class: afondo
### 7 · De votos a puntos

La clasificación de la arena usa la cuenta del capítulo 13, la de Bradley y Terry, escrita con la escala del ajedrez:

```{math}
P(a \text{ gana a } b) = \frac{1}{1 + 10^{(R_b - R_a)/400}}
```

Es la misma curva en S, estirada: 400 puntos de diferencia son 10 a 1. Con 100 puntos de ventaja se gana el 64 % de las veces; con 200, el 76 %.

El visualizador busca los puntos que mejor explican todos los votos. Las rayas grises son el margen: dónde podría estar cada uno de verdad con un 95 % de confianza. Si las de dos autores se pisan mucho, **no se sabe** cuál es mejor.

### 8 · De dónde sale la raíz

Si un modelo acierta con probabilidad $p$ y le haces $n$ preguntas, el porcentaje que sale baila alrededor de $p$ con esta desviación:

```{math}
\sqrt{\frac{p(1-p)}{n}}
```

El 95 % de las veces cae a menos de unas dos desviaciones. Lo peor es $p = \tfrac12$: dos veces $\tfrac{1}{2\sqrt n}$, que es $\tfrac{1}{\sqrt n}$. De ahí, 100 entre la raíz.

Con porcentajes cerca del 0 o del 100, el margen es algo menor. Y para comparar dos modelos, mejor hacerles **las mismas** preguntas y mirar solo en cuáles se diferencian.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El restaurante | Nuestros modelos | Un asistente |
|---|---|---|---|
| Cómo se mide | Estrellas | Preguntas con palabras apartadas | Exámenes públicos, arenas y pruebas propias |
| Qué lo falsea | Ocho amigos | Veinte preguntas | Pocas preguntas, o filtradas |
| Qué no dice | Si te gustará a ti | En qué clase falla | Si sirve para lo tuyo |
:::

## Conexiones

- En **estadística**, es el margen de error de las encuestas. La cuenta es la misma, y también la confusión.
- En **la enseñanza**, un examen mide lo que pregunta. Si se repite cada año, mide también quién tiene el del año pasado.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"r","ruta":"/capitulos/simulacion","texto":"Repetir mil veces un experimento para ver cuánto baila."},
{"libro":"julia","ruta":"/capitulos/datos-estadistica","texto":"Medias, márgenes y qué se puede afirmar con ellos."},
{"libro":"python","ruta":"/capitulos/probar-y-depurar","texto":"Escribir la prueba antes que el programa."}
]}
```

## La grieta

Ya sabes por qué contesta, qué recuerda, cuándo inventa y cómo se mide.

Y con el mismo modelo, dos personas sacan cosas muy distintas. Una pide y le sale a la primera. La otra lo deja por imposible.

¿Qué hace la primera?

## Ejercicios

1. **A cuál vas.** Un modelo acierta 9 de 10. Otro, 850 de 1.000. Con el margen del apartado 3, ¿entre qué valores está cada uno? ¿Puedes decir cuál es mejor?

2. **El titular.** «El modelo X supera al Y: 88 % frente a 86 %». El examen tiene 200 preguntas. ¿Qué dirías? ¿Cuántas harían falta para que dos puntos significasen algo?

3. **Detectar la trampa.** Di qué falla:
   - a) Comparan dos modelos y el nombre sale encima de cada respuesta.
   - b) Prueban con las preguntas de selectividad de 2019, que están en internet con las soluciones.
   - c) Hacen el examen cinco veces y publican la mejor.
   - d) Votan solo personas que trabajan en la empresa.

4. **Tu jurado.** En la arena, vota 15 veces fijándote solo en si suena a *Quijote*. Borra y vota otras 15 fijándote solo en si **se entiende**. ¿Sale el mismo orden?

5. **Tu examen.** Escribe cinco casos de verdad para el asistente que uses, y al lado, una condición que se pueda comprobar con sí o no.

6. **¿Verdadero o falso?**
   - a) Si A saca más que B en un examen, A es mejor.
   - b) Para partir el margen por la mitad hacen falta el doble de preguntas.
   - c) Un modelo puede sacar buena nota en un examen público porque ya lo había leído.
   - d) Una arena mide qué respuesta es verdad.

::::{div}
:class: afondo
7. **Puntos.** En la arena, A tiene 1.200 puntos y B 1.000. ¿Qué probabilidad tiene A de ganar? ¿Y si tuvieran 200 y 0?

8. **Las mismas preguntas.** Dos modelos hacen las mismas 100. En 85 coinciden: los dos bien o los dos mal. En las otras 15, A acierta 11 y B, 4. ¿Cuántos puntos le saca A? Si fueran iguales, cada una de esas 15 sería un cara o cruz. ¿Es raro que salgan 11 o más?
::::

## Solucionario

1. El primero, 90 % con ± 32: **entre 58 y 100**. El segundo, 85 % con ± 3: **entre 82 y 88**. No se puede decir. Del primero no se sabe casi nada.
2. Con 200 preguntas el margen es de ± 7. Dos puntos **no significan nada**. Para un margen de ± 1 hacen falta unas 10.000.
3. a) **No es a ciegas.** b) Puede estar **filtrado**. c) Se han quedado con **la suerte**. d) El jurado **no es cualquiera**.
4. Es abierta. Lo normal es que el de cinco letras cambie de sitio: suena bien a trozos y no se entiende nada.
5. Por ejemplo: «Resume este correo en tres líneas» y, al lado, «¿Está la fecha de la reunión?». Si la condición es «que esté bien», no se puede comprobar.
6. a) **Falso.** Depende de cuántas preguntas y de cuáles. b) **Falso.** **Cuatro veces** más. c) **Verdadero.** d) **Falso.** Mide cuál **gusta** más.

::::{div}
:class: afondo
7. La diferencia es 200 en los dos casos: 1/(1 + 10^(−0,5)) = **76 %**. Solo cuenta la distancia.
8. Le saca **7 puntos**. Que en 15 monedas salgan 11 caras o más pasa el **5,9 %** de las veces. Que se separen tanto hacia cualquiera de los dos lados, el 11,8 %. Raro, pero no tanto como para apostar mucho.
::::
