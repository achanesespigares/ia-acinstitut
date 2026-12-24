---
title: "Aprender a responder"
subtitle: ¿Por qué a ti sí te contesta?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Primer día en una ferretería. Hablar, sabes hablar. Llevas toda la vida.

Entra alguien y dice: «¿Tenéis pilas?». Y te quedas mirándolo, sin saber si te toca contestar, señalar o llamar al jefe.

Nadie te va a enseñar castellano. Te ponen una mañana **al lado de alguien que atiende**, y miras: preguntan esto, se contesta esto.

## La pregunta

En el capítulo anterior escribimos `¿Cómo te llamas?` y nuestro modelo siguió con su novela. Es lo único que sabe hacer: continuar.

Un asistente está hecho de lo mismo. ¿Qué le falta al nuestro para contestar?

## La idea

| La ferretería | El modelo |
|---|---|
| Saber hablar, de toda la vida | **Haber leído**: el entrenamiento del capítulo 10 |
| Una mañana viendo cómo se atiende | **Practicar** con preguntas ya contestadas |
| Saber cuándo te toca a ti | Las **marcas de turno** |
| Te corrigen a ti, no al cliente | Solo se le corrige **la respuesta** |

Lo primero es larguísimo y se hace una vez. Lo segundo es corto.

## Construcción

### 1 · Preguntar a quien solo continúa

:::{tip} Predice
Ponemos tu pregunta en boca de un personaje, con su raya de diálogo, y le dejamos la raya siguiente para que hable. ¿Contestará?
:::

```{anywidget} ../widgets/chat.mjs
{"modelos":[{"id":"quijote","nombre":"El modelo del capítulo 10","T":0.7,"tope":130}],"preguntas":["¿Cómo te llamas?","¿Con qué letra empieza «queso»?","¿Quién es Rocinante?"],
"titulo":"Hablar con una novela","etiqueta":"1 · Antes","idea":"Elige una pregunta o escribe la tuya. El modelo está trabajando en tu navegador.",
"nota":"Se le da esto: `—¿Cómo te llamas?`, un salto de párrafo y otra raya. A partir de ahí escribe él.",
"despues":"Habla alguien, sí. Pero **no te contesta a ti**: sigue la escena, como haría el libro."}
```

Suena a respuesta, porque en el *Quijote* a una raya le sigue otra. Pero no atiende a lo que le has dicho. Por preguntar, le has dado el principio de una escena.

### 2 · Un ejemplo, por dentro

Vamos a enseñarle con conversaciones. Son así:

```text
—¿Con qué letra empieza «queso»?
—Con la q.
—Me llamo Rodrigo.
—Mucho gusto, Rodrigo.
—¿Cómo me llamo?
—Te llamas Rodrigo.
```

Fíjate en las marcas. La **raya** dice que empieza a hablar alguien. El **cambio de párrafo**, que ha terminado. Sin ellas, el modelo no sabría cuándo le toca ni cuándo callarse.

Escribirlas a mano sería eterno, así que las fabrica un programa. Hay siete clases de pregunta: con qué letra empieza, con cuál acaba, cuántas letras tiene, el plural, la palabra al revés, quién es un personaje y cómo me llamo.

Se le enseña con lo del capítulo 10: apuesta por la letra siguiente, mide cuánto se ha equivocado y corrige un poco los números. Con **una diferencia**: en las preguntas no se le corrige. Solo en las respuestas.

Si no, aprendería también a hacer de cliente.

### 3 · Verlo aprender

Antes de empezar apartamos una de cada cinco palabras. Esas no salen nunca en las prácticas: son el examen.

:::{tip} Predice
De las siete clases, ¿cuál aprenderá antes? ¿Y cuál le costará más?
:::

```{anywidget} ../widgets/clases.mjs
{"titulo":"Siete clases de pregunta","etiqueta":"3 · Practicar","idea":"Cada barra es la parte de respuestas perfectas, letra por letra, con palabras que no ha practicado. Los personajes sí: un dato hay que haberlo visto.",
"nota":"Paso 0: todavía es el modelo del *Quijote*. No acierta ninguna.",
"dice":{"100": "Las barras apenas se mueven. Acierta la última letra una vez de cada tres, y poco más.", "300": "Ya sabe con qué letra empieza una palabra y quién es casi todo el mundo. Del revés, nada.", "600": "Los plurales, ocho de cada diez. **Con palabras que no había visto.** Y tu nombre, tres de cada cuatro veces.", "1000": "Se defiende en todo. La palabra al revés va la última.", "2000": "Casi perfecto. Aún falla algún plural y alguna palabra al revés.", "3000": "Las siete, por encima del 98 %. No ha memorizado: **estas palabras no salían en las prácticas**."}}
```

Primero aprende lo que se puede **copiar** de la pregunta: con qué letra empieza y con cuál acaba. Contar tarda más. Lo último es el revés: hay que recorrer la palabra entera hacia atrás, y basta fallar una letra para suspender.

Y el plural es lo más bonito. Nadie le ha escrito la regla de que *luz* da *luces*. La ha sacado de los ejemplos.

### 4 · ¿Y sin haber leído antes?

Hemos hecho la prueba: el mismo modelo, con sus números al azar, sin haber visto el *Quijote*. Y las mismas prácticas.

| | Había leído | Empieza de cero |
|---|---|---|
| **Tras 1.000 pasos** | | |
| Plurales | 90 % | 26 % |
| La palabra al revés | 74 % | 7 % |
| Cómo me llamo | 93 % | 32 % |
| **Tras 3.000 pasos** | | |
| Plurales | 99 % | 94 % |
| La palabra al revés | 99 % | 97 % |
| Cómo me llamo | 99 % | 94 % |

El que había leído aprende **mucho antes**. Con tiempo de sobra, el otro casi lo alcanza. Pero es que nuestras preguntas son de juguete: practicando mucho, se pueden aprender sin saber nada más.

Con las de verdad no se puede. Nadie va a escribir un ejemplo de cada cosa que le van a preguntar a un asistente. Lo que sabe del mundo le viene, sobre todo, de haber leído.

### 5 · Lo que ha olvidado

Al aprender una cosa nueva se han movido los mismos números que sabían la vieja. Le hemos vuelto a pasar el examen del capítulo 10: el final del *Quijote*.

| | Error con el final del *Quijote* |
|---|---|
| Antes de practicar | **1,20** |
| Tras 100 pasos | 1,92 |
| Tras 1.000 | 4,87 |
| Tras 3.000 | **5,62** |
| Alguien que reparte a partes iguales entre las 75 letras | 4,32 |

Ha acabado **peor que quien no sabe nada**. El que no sabe reparte y no se la juega. El nuestro apuesta muy fuerte, como si todo fuera una de sus preguntas, y falla.

Se llama **olvido catastrófico**, y no es una rareza del nuestro. Le pasa a cualquier red cuando practica solo lo nuevo. Los remedios son de sentido común: dar pasos pequeños, mezclar lo viejo con lo nuevo o mover solo unos pocos números y dejar quietos los demás.

### 6 · No ha cambiado de oficio

Ahora, los dos a la vez.

```{anywidget} ../widgets/chat.mjs
{"modelos":[{"id":"quijote","nombre":"Antes","pie":"solo ha leído","T":0.7,"tope":110},{"id":"responde","nombre":"Después","pie":"ha practicado"}],
"preguntas":["¿Cómo te llamas?","¿Eres una persona?","¿Quién es Rocinante?","¿Quién pintó Las Meninas?"],"plantillas":["¿Con qué letra empieza «»?","¿Cuál es el plural de «»?","¿Cuántas letras tiene «»?","¿Cómo se escribe «» al revés?"],"palabra":"ventana",
"titulo":"Antes y después","etiqueta":"6 · El mismo modelo","idea":"Las mismas piezas y la misma cantidad de números. Solo han cambiado sus valores.",
"nota":"Empieza por «¿Cómo te llamas?». Después, pregúntale por *Las Meninas*.",
"despues":"Los dos hacen lo mismo: **continuar**. El segundo ha aprendido que, detrás de una pregunta, lo que sigue es su respuesta.",
"dice":{"¿Cómo te llamas?":"«Soy un modelo» no lo ha pensado: **se lo hemos enseñado**, con esas palabras, en las prácticas.","¿Eres una persona?":"También está en las prácticas, palabra por palabra.","¿Quién pintó Las Meninas?":"Esto no estaba en las prácticas. Y ha contestado igual, con la forma de lo que sí estaba. **Guárdate este caso** para el capítulo 15."}}
```

Un asistente recibe eso mismo: un texto largo con turnos marcados, tuyos y suyos. Y hace lo que haría nuestro modelo: seguir escribiendo donde le toca.

Por eso tampoco te fíes demasiado de lo que un modelo cuenta **sobre sí mismo**. Cómo se llama, qué es y qué puede hacer lo dice, en buena parte, porque así venía en sus ejemplos.

### 7 · Con los grandes

La receta es la de este capítulo, con otras cantidades. En 2022, OpenAI contó cómo había hecho **InstructGPT**, el antecesor de ChatGPT:

- Partió de GPT-3, un modelo que ya había leído muchísimo y solo sabía continuar.
- Un equipo de unas 40 personas escribió respuestas y comparó otras. De ahí salieron unos **13.000** ejemplos para esta fase.
- Después vino otra fase, la del capítulo siguiente.

El resultado: la gente prefería las respuestas del modelo pequeño ya enseñado, de 1.300 millones de números, a las del GPT-3 sin enseñar, de 175.000 millones. **Más de cien veces mayor.**

No sabía más. Atendía mejor. Está en el [artículo original](https://arxiv.org/abs/2203.02155).

### 8 · Hazlo tú

El programa está en el repositorio. Con 600 pasos ya se nota:

```text
pip install torch
python3 modelo/responde.py 600
python3 modelo/exporta.py responde
```

En nuestra máquina, con dos procesadores y sin tarjeta gráfica, son unos tres minutos. Las clases de pregunta están al principio, en `PREG`. Añade la tuya: con una plantilla y una función que dé la respuesta basta.

::::{div}
:class: afondo
### 9 · Corregir solo la respuesta

En el capítulo 10, el error era la media de $-\ln p$ en todas las letras, con $p$ lo que apostó por la que tocaba. Aquí se pone un interruptor $m_i$: vale 1 si la letra $i$ es de la respuesta y 0 si es de la pregunta.

```{math}
E = -\frac{\sum_i m_i \,\ln p_i}{\sum_i m_i}
```

La pregunta no se corrige, pero **sí se lee**: las cabezas la miran para apostar. Por eso funciona.

En PyTorch se hace con un truco: donde va la respuesta correcta se pone −100, un número que la función del error se salta. Está en `lote()`, en [modelo/responde.py](https://github.com/achanesespigares/ia-acinstitut/blob/main/modelo/responde.py).

¿Y cuánto se han movido los números? Pon los 1.857.867 en fila y míralos como una flecha. La de después ha quedado a una distancia de la de antes que es el **41 %** de su longitud. No son retoques. Por eso olvida tanto.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | La ferretería | Nuestro modelo | Un asistente |
|---|---|---|---|
| Lo largo | Aprender a hablar | Leer el *Quijote* | Leer una parte enorme de internet y de libros |
| Lo corto | Una mañana mirando | 48.000 conversaciones hechas por un programa | Miles de ejemplos, hechos y revisados por personas |
| Qué aprende en lo corto | Cuándo y cómo se atiende | A contestar siete clases de pregunta | A contestar, seguir instrucciones y tener un tono |
:::

## Conexiones

- En **la enseñanza**, es el ejemplo resuelto. No explica por qué: enseña qué forma tiene una buena respuesta.
- En **el teatro**, un papel dice quién habla y dónde acaba cada frase. Las marcas de turno son eso.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/cadenas-y-formato","texto":"Rellenar una plantilla: así se fabrican los ejemplos."},
{"libro":"sql","ruta":"/capitulos/limpiar","texto":"Antes de aprender de unos datos, hay que limpiarlos."},
{"libro":"r","ruta":"/capitulos/proyecto-aula","texto":"Comparar un grupo antes y después, y no engañarse."}
]}
```

## La grieta

Para «¿Cuál es el plural de *luz*?» hay **una** respuesta correcta, y la escribimos nosotros.

Pero pregunta «¿Cómo le digo a un amigo que no voy a ir a su boda?». Hay cien respuestas válidas. Unas mejores que otras.

¿Quién decide cuáles? ¿Y cómo se le enseña eso a una máquina que solo entiende de números?

## Ejercicios

1. **¿De quién es el turno?** El modelo recibe cada uno de estos textos y sigue escribiendo. ¿Qué dirá, más o menos? (`¶` es el cambio de párrafo.)
   - a) `—¿Con qué letra empieza «mula»?¶—`
   - b) `—¿Con qué letra empieza «mula»?¶`
   - c) `—¿Con qué letra empieza «mu`

2. **Qué se corrige.** En `—¿Con qué letra empieza «mula»?¶—Con la m.¶`, ¿cuántas letras se le corrigen? Cuenta espacios, signos y el cambio de párrafo.

3. **El examen.** Apartamos una de cada cinco palabras. ¿Qué habría pasado con las barras del apartado 3 si hubiéramos examinado con las mismas palabras de las prácticas? ¿Habríamos podido saber si ha aprendido a hacer plurales?

4. **Fuera de lo practicado.** En las prácticas solo hay palabras de 3 a 10 letras. En el visualizador del apartado 6, pregunta cuántas letras tiene `caballerizas`, que tiene 12. ¿Qué contesta? ¿Podría haber contestado «Doce»?

5. **Tu clase de pregunta.** Inventa una octava clase que un programa pueda contestar solo. Escribe la plantilla y tres ejemplos con su respuesta. Después, una que un programa **no** pueda contestar.

6. **¿Verdadero o falso?**
   - a) Después de practicar, el modelo tiene más números que antes.
   - b) Un asistente contesta porque ha dejado de continuar texto.
   - c) Si un modelo dice «soy una persona», es que lo es, porque nadie lo sabe mejor que él.
   - d) Aprender una cosa nueva puede hacerle olvidar otra.

::::{div}
:class: afondo
7. **El interruptor.** En una respuesta de tres letras, el modelo apuesta por la correcta con 0,5, 0,8 y 1. En la pregunta, por cada una de sus diez letras, con 0,1. Calcula el error corrigiendo solo la respuesta y corrigiéndolo todo. ¿Qué empujaría a aprender el segundo?

8. **Mezclar para no olvidar.** Quieres que siga sabiendo escribir como el *Quijote*. Propones que uno de cada cuatro lotes sea un trozo del libro. ¿Qué ganas y qué pagas?
::::

## Solucionario

1. a) `Con la m.` Le toca hablar a él. b) Le falta la raya, y se nota: el nuestro dice lo mismo, pero ya solo le daba un 18 % de probabilidad. c) La pregunta está a medias, y él solo ha practicado respuestas. El nuestro suelta `eva.` y se calla.
2. **Diez.** `Con la m.` son nueve, con los dos espacios y el punto. Y el cambio de párrafo, que también se aprende: es saber callarse.
3. Habrían salido más altas, y sin poder fiarnos. Podría haberse aprendido de memoria «luz, luces». Es el [capítulo 5](05-memorizar.md): para saber si ha entendido, hay que preguntar lo que no ha visto.
4. «Diez», y con mucha seguridad. En las prácticas ninguna respuesta pasaba de ahí, así que «Doce» no es una respuesta que haya aprendido a dar.
5. Por ejemplo, «¿Cuántas vocales tiene «»?»: *mula*, dos; *venta*, dos; *caballero*, cuatro. Y una que un programa no puede: «¿Es bonita la palabra «»?».
6. a) **Falso.** Los mismos, con otros valores. b) **Falso.** Sigue continuando; ha aprendido qué va detrás de una pregunta. c) **Falso.** Dice lo que venía en sus ejemplos. d) **Verdadero.** Es lo del apartado 5.

::::{div}
:class: afondo
7. Solo la respuesta: (0,693 + 0,223 + 0) / 3 = **0,31**. Todo: (0,916 + 10 × 2,303) / 13 = **1,84**. Casi todo el error viene de la pregunta, así que se dedicaría a aprender a **preguntar**, que no nos sirve.
8. Ganas que siga recordando el libro. Pagas en tiempo: con los mismos pasos, practica una cuarta parte menos las respuestas. Es lo que se suele hacer, con proporciones elegidas probando.
::::
