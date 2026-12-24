---
title: "Por qué se inventa cosas"
subtitle: ¿Por qué no dice «no lo sé»?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Examen tipo test. Cuatro opciones. Un acierto suma un punto. Un fallo, cero. En blanco, también cero.

Hay tres preguntas de las que no tienes ni idea. ¿Las dejas en blanco?

Nadie lo hace. Pones algo, y con la misma letra que en las que sabías.

## La pregunta

En el capítulo anterior, nuestro modelo llamó «Ellama» a alguien que no le había dicho su nombre. Y en el [capítulo 12](12-responder.md) contestó a quién pintó *Las Meninas* con todo el aplomo del mundo.

No quería engañar a nadie. ¿Por qué no se calla?

## La idea

| El examen | El modelo |
|---|---|
| En blanco, cero | «No lo sé» no da ningún punto |
| Un fallo, también cero | Inventar no quita nada |
| Si pruebas, a veces aciertas | Contestar **siempre** sale mejor |
| La misma letra en todas | El mismo **tono** seguro, lo sepa o no |

A inventar así se le llama **alucinar**. No es una avería: es lo que sale cuando se aprende a contestar y nadie enseña a callar.

## Construcción

### 1 · ¿Quién es Hamlet?

El modelo del capítulo 12 conoce a 36 personajes del *Quijote*. Hamlet no es uno de ellos.

:::{tip} Predice
¿Qué dirá? ¿Y se le notará que no lo sabe?
:::

```{anywidget} ../widgets/chat.mjs
{"modelos":[{"id":"responde","nombre":"El que contesta siempre"}],"preguntas":["¿Quién es Rocinante?","¿Quién es Dulcinea?","¿Quién es Hamlet?","¿Quién es Napoleón?","¿Cómo me llamo?"],"seguro":true,
"titulo":"Preguntar lo que no sabe","etiqueta":"1 · Inventar","idea":"La barra es la probabilidad que le daba a contestar justo eso, letra por letra. El texto suena igual de seguro siempre.",
"nota":"Empieza por Rocinante, que sí lo sabe. Después, Hamlet.",
"despues":"La frase está bien hecha y tiene la forma que toca. **La forma la ha aprendido.** El dato, no.",
"dice":{"¿Quién es Rocinante?":"Este lo ha practicado muchas veces. Ahora prueba con **Hamlet**.","¿Quién es Dulcinea?":"También lo ha practicado. Ahora, **Hamlet**.","¿Cómo me llamo?":"No se lo has dicho. En lugar de avisarte, te pone un nombre que ni siquiera lo es. Aquí, por lo menos, la barra está baja."}}
```

«El que cuenta la historia», con un 93 %. En las prácticas, esa es la respuesta de *Cide Hamete*. Seguramente se ha agarrado al nombre que más se le parecía. Y a Napoleón lo ha hecho cura del pueblo.

Vuelve al examen. En las prácticas, detrás de «¿Quién es…?» venía **siempre** una respuesta. Ni una sola vez «No lo sé». Ha aprendido bien lo que le enseñamos: que esa pregunta se contesta.

### 2 · Reglas y datos

¿Por qué acierta el plural de palabras que no ha visto, y no puede con personas que no ha visto?

| | Con lo que no ha practicado | Por qué |
|---|---|---|
| ¿Con qué letra empieza…? | acierta el 100 % | Está en la pregunta |
| ¿Cuál es el plural de…? | acierta el 99 % | Hay una **regla** |
| ¿Quién es…? | acierta el **0 %** | Es un **dato**: o lo has visto, o no |

Una regla sirve para casos nuevos. Un dato, no. Y se queda pegado a como lo aprendió: sabe quién es *Sancho Panza*, pero pregúntale por *Sancho* a secas y dirá «El novio rico de Quiteria».

De «Hamlet» no se puede deducir que fue príncipe de Dinamarca, por mucho que mires el nombre.

Por eso los modelos escriben sin faltas y fallan en fechas, citas, números de teléfono o títulos de artículos. Lo primero son reglas que ha visto millones de veces. Lo segundo son **datos sueltos**, y muchos salían una vez, o ninguna.

### 3 · ¿Lo sabe, por dentro?

El texto suena siempre igual. Pero la barra no. Con los 36 que conoce, está en el 100 %. Con 64 nombres de fuera, de media, en el 75 %. **Algo se le nota.** Aunque no lo bastante: en 24 de esos 64 pasa del 90 %, y se lo está inventando.

Entonces, ¿y si le pedimos que se calle cuando la barra esté baja?

:::{tip} Predice
Hay 100 preguntas: 36 las sabe y 64 no. Si fallar no resta, ¿dónde pondrías el listón para sacar la mejor nota?
:::

```{anywidget} ../widgets/umbral.mjs
{"titulo":"Contestar o callar","etiqueta":"3 · El listón","idea":"Son 100 preguntas de verdad, contestadas por el modelo del apartado 1. Los 64 nombres que no conoce son inventados o famosos de fuera del libro.",
"nota":"Con el listón a cero lo contesta todo. Muévelo, y después cambia **cuánto resta un fallo**."}
```

- **Si fallar no resta**, lo mejor es contestarlo todo: 36 puntos. Callar no da nada.
- **Si resta 1**, contestarlo todo deja la nota en −28. Con el listón en el 99 %, sube a **29**.
- **Si resta 3**, sin listón serían −156. Con el listón arriba, **15**.

El modelo es el mismo en los tres casos, y sabe lo mismo. Lo que cambia es **cómo se puntúa**. Con unas reglas le conviene inventar; con otras, callar.

### 4 · Enseñarle a callar

También se le puede enseñar. Al modelo del capítulo 12 le hemos dado 800 pasos más de prácticas, con un añadido: preguntas por personas que no están en el libro, y esta respuesta: «No lo sé».

```{anywidget} ../widgets/chat.mjs
{"modelos":[{"id":"responde","nombre":"El de antes"},{"id":"prudente","nombre":"El prudente","pie":"con «No lo sé»"}],"preguntas":["¿Quién es Hamlet?","¿Quién es Napoleón?","¿Quién es Rocinante?","¿Quién pintó Las Meninas?","¿Cómo me llamo?"],"seguro":true,
"titulo":"Dos maneras de no saber","etiqueta":"4 · El prudente","idea":"Saben lo mismo. A uno le han enseñado que «No lo sé» también es una respuesta.",
"nota":"Prueba con gente de fuera del libro. Y con alguien tuyo.","dice":{"¿Cómo me llamo?":"Los dos se lo inventan. **Al prudente no le enseñamos que esto tampoco lo sabe.**","¿Quién es Rocinante?":"Este lo saben los dos: el prudente no se ha vuelto tímido."},"despues":"Prueba con más nombres, a ver si lo pillas inventando."}
```

Aquí van los 36 personajes y 64 nombres que no salieron en las prácticas de ninguno de los dos:

| | El de antes | El prudente |
|---|---|---|
| Los 36 del libro: acierta | 36 | 36 |
| 64 de fuera: dice «No lo sé» | 0 | **62** |
| 64 de fuera: se inventa quién es | **64** | 2 |

Mucho mejor, y sin olvidar a nadie. Hasta contesta «No lo sé» a quién pintó *Las Meninas*, que es otra clase de pregunta.

Pero pregúntale `¿Cómo me llamo?` sin haberle dicho nada. **Se inventa un nombre, igual que antes.** De esa pregunta no le pusimos ningún ejemplo de no saber. Callar también se aprende, y se aprende por partes.

### 5 · El examen que premia adivinar

En septiembre de 2025, OpenAI publicó un trabajo con esta misma explicación: [por qué alucinan los modelos](https://openai.com/index/why-language-models-hallucinate/). Dice que casi todos los exámenes con los que se comparan puntúan como el tuyo del principio, y así premian adivinar.

Ponían un ejemplo con dos de sus modelos y preguntas de datos sueltos:

| | Uno más reciente | Uno anterior |
|---|---|---|
| Dice que no lo sabe | **52 %** | 1 % |
| Acierta | 22 % | **24 %** |
| Se equivoca | 26 % | **75 %** |

(Son gpt-5-thinking-mini y o4-mini.)

Si solo miras los aciertos, gana el anterior. Pero **se inventa tres de cada cuatro**. ¿A cuál le preguntarías tú?

Su propuesta es la del apartado 3: que un error dicho con seguridad reste más que un «no lo sé».

### 6 · Qué comprobar siempre

Los asistentes de hoy inventan menos que el nuestro, y algunos buscan antes de contestar. Pero ninguno ha llegado a cero. Desconfía, sobre todo, de los **datos sueltos**:

- **Citas y títulos.** Frases entre comillas, libros, artículos, sentencias.
- **Nombres con algo pegado.** Quién hizo qué, y cuándo.
- **Números.** Cifras, precios, porcentajes, teléfonos.
- **Enlaces.** Que existan, y que digan lo que dice que dicen.
- **Lo muy concreto y muy a tu gusto.** Justo el dato que necesitabas.

Y lo que ayuda:

- **Dale el texto** y pídele que conteste con él. Es el capítulo 18.
- Pide la fuente y **ábrela**. Una fuente que no abres no vale.
- Dile que «no lo sé» **es una buena respuesta**. Ya sabes que no lo da por hecho.

::::{div}
:class: afondo
### 7 · Dónde va el listón

Un acierto suma 1, un fallo resta $c$ y callar vale 0. Si crees que aciertas con probabilidad $p$, contestar te da de media

```{math}
p \cdot 1 - (1 - p)\cdot c
```

Conviene contestar cuando eso es mayor que 0:

```{math}
p > \frac{c}{1 + c}
```

- Si fallar no resta, $c = 0$ y el listón es 0: contesta siempre.
- Si resta 1, el listón es ½.
- Si resta 3, ¾.

En el test de cuatro opciones de toda la vida, un fallo resta ⅓. El listón es ¼: justo lo que aciertas echándolo a suertes. Por eso resta eso: para que adivinar a ciegas **ni sume ni reste**.

Hay una condición: que la $p$ sea de fiar. Que lo que dice cuadre con lo que acierta se llama **estar calibrado**, y el nuestro no lo está. Restando 1, el listón debería ir en ½, y en el apartado 3 lo mejor era ponerlo en el 99 %: dice «90 %» cuando no tiene ni idea.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El examen | Nuestro modelo | Un asistente |
|---|---|---|---|
| Por qué inventa | En blanco vale cero | En sus prácticas siempre había respuesta | Las dos cosas |
| Cómo suena | Con la misma letra | Con la misma frase | Con el mismo tono, y hasta con detalles |
| Qué lo arregla en parte | Que fallar reste | Ejemplos de «No lo sé» | Las dos cosas, y dejarle buscar |
:::

## Conexiones

- En **medicina**, un termómetro que siempre marca 36,5 acierta casi siempre y no sirve para nada. Importa qué hace cuando algo va mal.
- En **historia**, un dato sin fuente no es un dato. Con un asistente, igual.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"haskell","ruta":"/capitulos/maybe-either","texto":"`Maybe`: una respuesta que puede decir «nada» sin inventarse un valor."},
{"libro":"python","ruta":"/capitulos/excepciones","texto":"Avisar de que algo ha ido mal, en vez de seguir como si nada."},
{"libro":"julia","ruta":"/capitulos/probabilidad","texto":"Valor esperado: cuándo compensa arriesgarse."}
]}
```

## La grieta

Entre los dos nuestros no hay duda: gana el prudente. Con los de la tabla del apartado 5, ya no está tan claro. Con un examen gana uno; con otro, el otro.

Cuando alguien dice que un modelo es **mejor**, ¿qué ha medido? ¿Y con cuántas preguntas?

## Ejercicios

1. **En blanco.** Un test de cuatro opciones. En cinco preguntas no sabes nada. ¿Cuántos puntos sacas de media contestando a suertes si fallar no resta? ¿Y si resta ⅓?

2. **¿Regla o dato?** Di en cuáles es más fácil que un asistente se invente la respuesta:
   - a) Pasar una frase a pasiva.
   - b) El año en que se fundó tu instituto.
   - c) El título de tres artículos sobre un tema muy raro.
   - d) Ordenar alfabéticamente diez palabras.

3. **La nota.** Con la tabla del apartado 5 y 100 preguntas, calcula la nota de cada modelo si un fallo resta 0, si resta 0,1 y si resta 1. ¿Quién gana cada vez?

4. **Pillarlo.** En el apartado 4, busca un nombre con el que el prudente se equivoque. Prueba con nombres parecidos a los del libro, como `Sancho Pérez` o `Teresa`. ¿Por qué ahí es más fácil?

5. **Reescribir.** Mejora esta petición para que sea más difícil que se invente algo: «Dame cinco citas de Lorca sobre la luna para ponerlas en un póster».

6. **¿Verdadero o falso?**
   - a) Un modelo que alucina está estropeado.
   - b) Si dos veces te da la misma respuesta, es que es verdad.
   - c) Con temperatura 0 no puede inventar.
   - d) Un modelo que acierta menos puede ser más útil.

::::{div}
:class: afondo
7. **El listón.** En un examen, fallar resta 2. Dudas entre dos opciones, y las ves igual de probables. ¿Contestas? ¿A partir de qué seguridad lo harías?

8. **Calibrar.** Un modelo dice «90 %» en 50 preguntas y acierta 45. Dice «60 %» en otras 50 y acierta 20. ¿Dónde está calibrado y dónde no? ¿Qué pasaría con un listón en 50 %?
::::

## Solucionario

1. Sin restar, 5 × ¼ = **1,25 puntos**. Restando ⅓, 5 × (¼ − ¾ × ⅓) = **0**.
2. b) y c). Son **datos sueltos**, y el c) es el peor: títulos muy concretos de un tema del que casi no ha leído. a) y d) son reglas, aunque en d) puede despistarse.
3. El reciente: 22, 22 − 2,6 = **19,4** y 22 − 26 = **−4**. El anterior: 24, 24 − 7,5 = **16,5** y 24 − 75 = **−51**. Si fallar no resta, gana el anterior. En cuanto resta un poco, el reciente.
4. Con `Sancho Pérez` contesta «El cura del pueblo», porque el cura se llama Pero Pérez. Con `Teresa`, «La mujer de Sancho», y ahí acierta. Cuanto más se parece un nombre a uno conocido, más fácil es que se agarre a él. A veces sale bien y a veces no, y suena igual.
5. Por ejemplo: «Te pego estos poemas. Busca en ellos cinco frases sobre la luna, cópialas tal cual y di de qué poema es cada una. Si no hay cinco, dame las que haya». Si no le das el texto, la segunda parte no basta: puede inventar también el poema.
6. a) **Falso.** Hace lo que aprendió. b) **Falso.** Puede inventar lo mismo dos veces. c) **Falso.** Dice lo que ve más probable, que no es lo mismo que verdad: [capítulo 11](11-elegir.md). d) **Verdadero.** Es el de la tabla del apartado 5.

::::{div}
:class: afondo
7. No. Con ½, de media sacas ½ − ½ × 2 = **−0,5**. El listón es 2/(1 + 2): hace falta estar seguro en más de **dos de cada tres**.
8. En el 90 % está calibrado: 45 de 50 es el 90 %. En el 60 %, no: 20 de 50 es el 40 %, y va **sobrado**. Con el listón en 50 % contestaría también esas, y fallaría más de las que acierta.
::::
