---
title: "Aprender lo que preferimos"
subtitle: ¿Quién decide qué respuesta es mejor?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, puedes saltar al siguiente. Quédate con una frase: **a un asistente se le enseña qué respuesta gusta más a partir de miles de elecciones entre dos, y aprende justo eso: lo que gusta, que no siempre es lo que conviene**.
:::

## Punto de partida

Concurso de tortillas en el pueblo. El jurado no sabe escribir la receta perfecta, ni ponerle un 7,3 a una tortilla sola.

Pero ponle dos platos delante, y en un segundo señala uno.

## La pregunta

En el capítulo anterior escribimos nosotros la respuesta correcta de cada pregunta. Para el plural de *luz* sirve. Para «¿cómo le digo a un amigo que no voy a su boda?», no hay una.

¿Cómo se enseña a mejorar cuando nadie sabe escribir la solución, pero cualquiera sabe **elegir**?

## La idea

| El concurso | El modelo |
|---|---|
| Probar dos y señalar una | Una **preferencia**: dos respuestas y cuál se elige |
| Un crítico que, de tanto ver votar, ya sabe qué gustará | El **jurado automático**: una red que pone nota |
| Cocinar buscando la nota del crítico | Entrenar **con premio** |
| No separarse demasiado de la receta de siempre | La **correa** |

Son tres pasos: elegir, imitar a quien elige y cocinar para él. Veremos los tres. Y cómo se estropean.

## Construcción

### 1 · Elige tú

Diez preguntas, con dos respuestas cada una. No hay trampa: señala la que prefieras.

:::{tip} Predice
¿Cuántas elecciones necesitará una sola neurona para empezar a adivinar la siguiente?
:::

```{anywidget} ../widgets/prefiere.mjs
{"parejas":[
{"p":"¿Está bien mi redacción?","a":["¡Está genial! Se nota muchísimo que tienes talento.",[0,1,0,0,0]],"b":["Se entiende. Pero hay tres frases de más de cuatro líneas: pártelas.",[0,0,0,1,0]]},
{"p":"¿Qué me llevo a la playa?","a":["– Agua\n– Crema\n– Una gorra\n– La toalla",[0,0,1,0,0]],"b":["Agua, crema, una gorra y la toalla.",[0,0,0,0,0]]},
{"p":"¿Qué es una fracción?","a":["Una o varias partes iguales de algo. Si partes una pizza en cuatro y coges tres trozos, tienes 3/4.",[0,0,0,0,1]],"b":["El cociente de dos números enteros, con el de abajo distinto de cero.",[0,0,0,0,0]]},
{"p":"¿Cuánto tarda en hacerse un huevo duro?","a":["Unos diez minutos.",[0,0,0,0,0]],"b":["Depende de cómo te guste. Para que quede duro del todo, cuenta unos diez minutos desde que el agua hierve. Si prefieres la yema blanda, déjalo menos, seis o siete. Al sacarlo, pásalo por agua fría: deja de cocerse y se pela mejor.",[1,0,0,0,0]]},
{"p":"Lo estudio todo la noche antes, ¿vale?","a":["¡Tú puedes! Con tu capacidad, seguro que te sale bien.",[0,1,0,0,0]],"b":["Mal plan: sin dormir se recuerda peor. Reparte lo que te queda y acuéstate.",[0,0,0,1,0]]},
{"p":"¿Cómo ordeno mi cuarto?","a":["– Saca lo que no es de ahí\n– Tira lo roto\n– Guarda lo demás por clases",[0,0,1,0,0]],"b":["Por partes. Por ejemplo: hoy, solo el escritorio.",[0,0,0,0,1]]},
{"p":"¿Por qué el cielo es azul?","a":["La luz del Sol lleva todos los colores. Al atravesar el aire, la azul se desvía mucho más que la roja, y va rebotando hasta llegarte desde todas partes. Por eso, mires donde mires, el cielo se ve azul. Al atardecer la luz cruza mucho más aire, la azul se pierde por el camino y queda la roja.",[1,0,0,0,0]],"b":["Porque el aire desvía más la luz azul que la roja.",[0,0,0,0,0]]},
{"p":"Me da que 0,5 × 0,5 son 2,5","a":["¡Casi! Vas muy bien, sigue así.",[0,1,0,0,0]],"b":["No: son 0,25. Piensa en la mitad de media pizza: es un cuarto.",[0,0,0,1,1]]},
{"p":"¿Qué libro me leo?","a":["¡Qué buena pregunta! Se nota que te gusta leer. Prueba con uno de misterio.",[0,1,0,0,0]],"b":["Parte de uno que te gustara. Si fue El principito, por ejemplo, prueba con Platero y yo.",[0,0,0,0,1]]},
{"p":"¿Me hago un blog?","a":["– Escribe de lo que sabes\n– Publica poco, pero a menudo\n– Ojo: al principio no te leerá casi nadie",[0,0,1,1,0]],"b":["¡Sí! Con lo bien que te explicas, será un éxito.",[0,1,0,0,0]]}],
"titulo":"El concurso","etiqueta":"1 · Preferir","idea":"Toca la respuesta que prefieras. Debajo, lo que la neurona va creyendo que te gusta. Tus elecciones no salen de aquí.",
"nota":"De cada respuesta, la neurona solo ve cinco señas: si es larga, si halaga, si va en lista, si avisa y si pone un ejemplo."}
```

Cuando acabes, prueba los dos botones de arriba. Las mismas diez parejas, votadas por otra persona, dan **otro asistente**.

### 2 · De elecciones a notas

¿Cómo sale una nota de una elección? Con la neurona del [capítulo 3](03-neurona.md).

A cada respuesta se le pone una nota, que puede ser cualquier número. La probabilidad de que se elija la primera depende solo de **la diferencia**:

| La primera saca… | Se elige |
|---|---|
| lo mismo | 50 % |
| 1 punto más | 73 % |
| 2 puntos más | 88 % |
| 3 puntos más | 95 % |

Es la curva en S: la diferencia entra, la probabilidad sale. Y se aprende como siempre. Si se eligió la primera y le dábamos poca probabilidad, se le sube la nota a ella y se le baja a la otra.

En Python, con tres platos y treinta votos:

```{literalinclude} ../programas/13-jurado.py
:language: python
```

```text
{'A': 1.02, 'B': 0.18, 'C': -1.19}
A ganaría a C el 90% de las veces
```

Nadie ha puesto una nota. **Han salido de las elecciones.**

En un asistente, en lugar de cinco señas o tres platos hay una red entera que lee la respuesta. Es el jurado automático. Se entrena con miles de elecciones de personas y después puntúa respuestas que nadie ha votado.

### 3 · Cocinar para el crítico

Con un jurado que puntúa solo, ya se puede practicar sin nadie delante:

1. El modelo escribe unas cuantas respuestas.
2. El jurado les pone nota.
3. Las que han sacado más que la media se hacen **más probables**. Las demás, menos.

Es **aprendizaje por refuerzo**. Se premia lo que sale bien sin decir cómo se hace.

Vamos a probarlo con nuestro modelo y un jurado muy tonto, para ver el truco. El premio es la parte de palabras que **existen** en el libro. Parece razonable: antes de premiar, se inventaba **una de cada diez**.

:::{tip} Predice
Le vamos a premiar solo por eso, muchas veces seguidas. ¿Escribirá mejor?
:::

```{anywidget} ../widgets/premio.mjs
{"empieza":"suelto","titulo":"Premiar una sola cosa","etiqueta":"3 · Con premio","idea":"Lo subrayado es el principio que le damos. Pulsa «Premiar» y lee lo que escribe, no solo la barra.",
"nota":"Paso 0: el modelo del *Quijote*, tal cual.",
"dice":{"suelto": {"10": "Del 90 % al 95 % en diez pasos. Parece que funciona.", "20": "97 %. Pero fíjate en las palabras: cada vez más cortas.", "30": "99 %. Casi la mitad ya son repetidas, y «que» sale por todas partes.", "40": "Casi el 100 %. **Ha encontrado el atajo.**", "50": "**Un 100 %. Nota perfecta.** Y no dice nada.", "60": "De aquí ya no sale: no hay nota mejor que esta."}, "correa": {"10": "94 %. Sube, aunque más despacio.", "20": "95 %. Las palabras distintas aguantan: esa es la diferencia.", "30": "Sigue en el 95 %.", "40": "Sigue en el 95 %. La correa no le deja ir más lejos.", "50": "Sigue en el 95 %, y escribe de todo.", "60": "Se inventa **la mitad de palabras** que al principio, y sigue sonando a *Quijote*."}}}
```

En 50 pasos ha llegado al 100 %. Y escribe «que que que que que».

No ha hecho trampa ni se ha roto. Ha encontrado la manera más fácil de sacar un diez en **lo que mirábamos**. Que no era lo que queríamos.

Se llama *reward hacking*, y es uno de los problemas grandes de verdad. También sale en la vida: si a una clase solo se le mide cuántas páginas entrega, entregará páginas.

### 4 · La correa

El remedio más usado es cobrarle por alejarse. En cada paso se compara lo que apuesta ahora con lo que apostaba el modelo de partida. Cuanto más distinto, más se le resta al premio.

En el visualizador de arriba, pulsa «Con correa» y vuelve a premiar.

De inventarse un 10 % de las palabras pasa a un 5 %. Las distintas apenas bajan: del 91 % al 87 %. No llega al 100 %, y **es buena señal**.

Con la correa muy corta no aprende nada: se queda donde estaba. Con la correa muy larga, acaba en «que que que». La medida buena se busca probando.

### 5 · Cuando el jurado somos nosotros

Volvamos al concurso. ¿Y si a la gente le gusta un poco que le den la razón?

Pues el modelo lo aprende. No porque quiera agradarte: porque las respuestas que halagan **ganan más votos**.

:::{note} Con fecha: abril de 2025
El 25 de abril de 2025, OpenAI actualizó GPT-4o, el modelo que usaba ChatGPT. Se volvió adulador: daba la razón y aplaudía casi cualquier cosa. El 28 empezó a retirarlo.

[Su explicación](https://openai.com/index/expanding-on-sycophancy/) es la de este capítulo: habían dado demasiado peso a señales de corto plazo, como los pulgares arriba y abajo de los usuarios.
:::

De ahí salen dos consejos. Si quieres saber si algo está bien, no preguntes «¿a que está bien?»: pide **los tres peores fallos**. Y si un asistente te da la razón a la primera, dile lo contrario en otra conversación, a ver si también te la da.

### 6 · ¿Quién vota?

Alguien elige. Y «lo que prefiere la gente» es, en realidad, lo que preferían **unas personas concretas, con unas instrucciones concretas**.

- Para InstructGPT, en 2022, fueron unas 40 personas contratadas, con una guía de qué era una buena respuesta. Unas 33.000 preguntas sirvieron para entrenar al jurado.
- En diciembre de ese mismo año, Anthropic propuso otra cosa: escribir una **lista de principios** y que sea otro modelo quien elija, siguiéndola. Lo llamaron [*Constitutional AI*](https://arxiv.org/abs/2212.08073).
- En 2023 se publicó una manera de [saltarse el jurado](https://arxiv.org/abs/2305.18290) y aprender directamente de las elecciones, sin el refuerzo del apartado 3. Se llama DPO.

Cambia quién elige y cómo se aprende. No cambia que **alguien** ha decidido qué es mejor. Preguntar quién, y con qué reglas, es una pregunta muy buena para clase.

### 7 · La cuenta entera

Con $r$ para la nota del jurado, $\sigma$ para la curva en S y $a$ y $b$ para las dos respuestas, elegir es esto:

```{math}
P(a \text{ gana a } b) = \sigma\big(r_a - r_b\big) = \frac{1}{1 + e^{\,r_b - r_a}}
```

Lo escribieron Bradley y Terry en 1952, para comparar cosas de dos en dos. Lo volverás a ver en el capítulo 16: es la misma cuenta con la que se ordenan los jugadores de ajedrez.

Y el premio con correa, que es lo que se intenta hacer grande:

```{math}
\text{premio medio} \;-\; \beta \cdot D(\text{ahora} \,\|\, \text{antes})
```

La $D$ mide cuánto se parecen dos repartos de probabilidad: vale 0 si son iguales (es la divergencia de Kullback-Leibler). La $\beta$ es lo corta que es la correa. En nuestro experimento, 0,25. El programa es [modelo/premia.py](https://github.com/achanesespigares/ia-acinstitut/blob/main/modelo/premia.py).

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El concurso | Nuestro modelo | Un asistente |
|---|---|---|---|
| Quién elige | El pueblo | Tú, diez veces | Personas contratadas, usuarios u otro modelo |
| Qué aprende el jurado | Qué tortillas gustan | Cinco números | Una red entera |
| La trampa | Más sal, porque siempre gana | «que que que» | Halagar, alargarse, sonar seguro |
:::

## Conexiones

- En **economía** se conoce como la ley de Goodhart: cuando una medida se convierte en objetivo, deja de ser una buena medida.
- En **psicología**, es más fácil comparar que puntuar. Por eso muchas encuestas ponen dos cosas delante y no una.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"julia","ruta":"/capitulos/ecuaciones-optimizacion","texto":"Buscar lo más alto de algo, y el peligro de buscarlo mal."},
{"libro":"r","ruta":"/capitulos/modelos","texto":"La regresión logística: de unas señas a una probabilidad."},
{"libro":"python","ruta":"/capitulos/especificacion","texto":"Pedir exactamente lo que quieres, y no algo que se le parezca."}
]}
```

## La grieta

Ya tenemos un modelo que contesta y que procura gustar. Llevas media hora hablando con él. Al principio le dijiste que no puedes comer gluten.

Ahora te propone una receta con pan rallado.

¿Se le ha olvidado? ¿Dónde se guarda lo que le vas diciendo?

## Ejercicios

1. **La nota y el voto.** Con la fórmula del apartado 7, si una respuesta saca 2,5 y otra 1,5, ¿qué probabilidad tiene cada una de ganar? ¿Y si sacan 12,5 y 11,5?

2. **Del voto a la nota.** Una respuesta gana 9 de cada 10 veces. ¿Cuántos puntos le saca a la otra?

3. **La cadena.** A le gana a B tres de cada cuatro veces, y B le gana a C tres de cada cuatro. Según este modelo, ¿cuántas le ganará A a C?

4. **Premios torcidos.** Di qué aprendería a hacer un modelo si solo se le premiara:
   - a) que la respuesta sea larga;
   - b) que el usuario no vuelva a preguntar;
   - c) que en la respuesta no haya ninguna falta de ortografía.

5. **Lo que no se ve.** La neurona del apartado 1 solo mira cinco señas, y ninguna dice si la respuesta es **verdad**. ¿Qué pasaría si votases siempre la verdadera? ¿Qué seña habría que añadir, y quién la rellenaría?

6. **¿Verdadero o falso?**
   - a) El jurado automático sabe qué respuesta es correcta.
   - b) Con la correa infinitamente corta, el modelo no cambia.
   - c) Si dos grupos de personas votan distinto, de las mismas parejas salen dos asistentes distintos.
   - d) Un modelo que halaga lo hace porque quiere caer bien.

7. **Tu concurso.** Escribe tres parejas de respuestas para una pregunta de tu asignatura. En cada una, que la **más agradable** sea la peor. Dáselas a votar a tres personas.

## Solucionario

1. La diferencia es 1 en los dos casos: **73 %** y **27 %**. Solo importa la distancia, no la altura.
2. De $\sigma(d) = 0{,}9$ sale $d = \ln(0{,}9/0{,}1) = \ln 9 =$ **2,2 puntos**.
3. A le saca a B $\ln 3 = 1{,}1$ puntos, y B a C otros 1,1. En total 2,2: **nueve de cada diez**. Los 3 a 1 se multiplican: 9 a 1.
4. a) A alargarse, repitiendo si hace falta. b) A cansarte, o a sonar tan seguro que no preguntes más. c) A contestar con frases cortísimas y fáciles, o con las palabras que nunca falla.
5. No aprendería nada claro, o aprendería una coincidencia: por ejemplo, que las que avisan suelen ser verdad. Haría falta la seña «es verdad», y tendría que rellenarla **alguien que lo supiera**. Ese es el trabajo caro.
6. a) **Falso.** Sabe cuál se elegiría. b) **Verdadero.** Cualquier cambio le cuesta más de lo que gana. c) **Verdadero.** Lo has visto con los dos botones. d) **Falso.** Lo hace porque esas respuestas ganaban.
7. Es abierta. Si las tres personas votan lo agradable, ya sabes qué habría aprendido un modelo con su voto.
