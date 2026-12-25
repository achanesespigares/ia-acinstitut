---
title: "Responder con tus documentos"
subtitle: ¿Y si le doy yo el texto?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Hay dos clases de examen. En uno te lo sabes o no te lo sabes, y si no, algo pones. En el otro puedes llevar los apuntes.

En el segundo ya no cuenta la memoria. Cuenta **encontrar la página** y **leerla bien**.

Y hay una ventaja más: puedes señalar el renglón de donde lo has sacado.

## La pregunta

En el [capítulo 15](15-inventar.md) vimos que, preguntando de memoria, hay cosas que un modelo no puede saber y aun así contesta. ¿Se arregla dándole el papel? ¿Y si los papeles son diez mil y en la ventana no caben?

## La idea

| El examen con apuntes | El asistente con documentos |
|---|---|
| Los apuntes, en la mesa | El texto, **en la ventana** |
| Buscar la página | **Buscar**: lo hace otro programa, antes |
| No te cabe la carpeta entera en la mesa | Solo se pegan **los trozos que más se parecen** |
| Leer y contestar | El modelo **copia** de lo que tiene delante |
| «Lo pone aquí» | La **cita**, que se puede comprobar |

No aprende nada. Sus números no cambian. Lo lee, contesta y, cuando cierras, se le olvida.

## Construcción

### 1 · Aprender a leer

Al modelo del capítulo 12 le preguntas quién es Hamlet y te contesta que «el que cuenta la historia». Le das un papel que lo pone, y contesta lo mismo: nunca ha practicado con papeles.

Así que hemos vuelto a la ferretería. 4.000 pasos más de práctica, con conversaciones como esta:

```text
Nota: El espejo de la volvieron está en mi traidora doncella.
Nota: La pueda es Padamico.
Nota: La destas de Teder está en el hombre querría.
—¿Dónde está la destas de Teder?
—En el hombre querría.
```

¿Que no tiene sentido? **Está hecho a propósito.** Los nombres son inventados y las frases son trozos del *Quijote* juntados al azar. No hay nada que aprenderse. La única manera de acertar es **ir a la nota y copiar**.

Después le hemos dado notas que no había visto nunca, con nombres que no estaban en las prácticas:

| Pregunta | Con una nota | Con tres |
|---|---|---|
| ¿Quién es…? | 100 % | 92 % |
| ¿Cuál es…? | 99 % | 91 % |
| ¿Dónde está…? | 99 % | 91 % |
| ¿Cuándo es…? | 100 % | 92 % |

Media hora de práctica, y ya **lee cosas que nadie le ha enseñado**. Fíjate también en la segunda columna: con más notas delante, falla más.

El tamaño es el de siempre: 1.857.867 números y una ventana de 256 letras.

### 2 · Buscar, pegar, contestar

Aquí hay cuarenta notas. Veinte son de un instituto que nos hemos inventado; las demás son verdad. Todas juntas no caben en la ventana ni de lejos.

:::{tip} Predice
Le vas a preguntar por el examen de física. Hay dos notas de exámenes y una de la profesora de física. ¿Encontrará la buena?
:::

```{anywidget} ../widgets/documentos.mjs
{"titulo":"Con los apuntes delante","etiqueta":"2 · De verdad","idea":"Primero se busca. Después se pega lo encontrado y se contesta. Todo pasa en tu navegador.",
"nota":"Elige una pregunta. Después, mueve el mando a cero y repítela.",
"preguntas":["¿Cuándo es el examen de física?","¿Quién es Hamlet?","¿Dónde está el comedor?","¿Cuál es la capital de Noruega?","¿Quién es la jefa de estudios?","¿Dónde está el gimnasio?"],
"dice":{"¿Cuál es la capital de Noruega?|2":"**París.** Tenía delante la nota buena y ha copiado la de al lado. Por eso hay que mirar de dónde lo saca. Pon el mando en uno.","¿Cuál es la capital de Noruega?|3":"**París.** Tenía delante la nota buena y ha copiado la de al lado. Pon el mando en uno.","¿Quién es la jefa de estudios?":"No está en ninguna nota, y no se la inventa: **pide que se la busquen**.","¿Dónde está el gimnasio?":"Sí que está en las notas, pero allí se llama **polideportivo**. Buscando por palabras no se encuentran."}}
```

Son tres pasos, y el modelo solo hace el último:

1. **Buscar.** Un programa compara tu pregunta con todas las notas y las ordena. No es el modelo.
2. **Pegar.** Las primeras se escriben en la ventana, delante de tu pregunta.
3. **Contestar.** El modelo lee la ventana y copia.

A esto se le llama **RAG**, por *retrieval-augmented generation*: escribir ayudándose de una búsqueda. El nombre es de [un artículo de 2020](https://arxiv.org/abs/2005.11401). Cuando subes un PDF y preguntas, o cuando un asistente «consulta» los papeles de tu empresa, lo normal es que por debajo haya algo así. Si el documento es corto, ni siquiera hace falta buscar: se pega entero.

### 3 · Falla la búsqueda

Prueba con el gimnasio. El instituto tiene uno, y está en las notas. Pero allí pone «polideportivo».

No encuentra nada: entre «gimnasio» y «polideportivo» no hay ni una palabra en común. Al modelo no le llega la nota, así que no puede contestar.

Quien busca por palabras **no sabe que dos palabras quieren decir lo mismo**. Para eso sirven las flechas del [capítulo 7](07-vectores.md): se convierte cada nota en una lista de números y se buscan las que apuntan hacia el mismo sitio, aunque no compartan ni una letra. Los sistemas serios hacen las dos búsquedas y juntan lo que sale.

Cuando un asistente con documentos contesta mal, lo primero que hay que mirar no es el modelo. Es **qué trozos le han llegado**.

### 4 · Falla la lectura

Pregunta por la capital de Noruega, con el mando en **dos**. La nota buena está ahí, delante de sus narices. Y contesta otra cosa.

Pon el mando en **uno**, y acierta.

Con las cuarenta notas hemos hecho la prueba entera:

| Notas que le damos | Preguntas que contesta bien |
|---|---|
| Solo la mejor | **40** de 40 |
| Las dos mejores | 37 |
| Las tres mejores | 35 |

Los fallos son todos del mismo tipo: **coge el dato de la nota de al lado**. A «¿Quién es la profesora de física?» contesta «El jueves a las diez», porque también tenía delante el examen de física.

Y hay otro caso. Si la nota que hace falta no está, pero hay una **parecida**, solo dice «No lo sé» dos de cada tres veces. Las demás, contesta con la parecida.

Los modelos grandes leen muchísimo mejor. Pero les pasa lo mismo a otra escala: cuanto más papel parecido les das, más fácil es que mezclen dos renglones. **Más no es mejor.**

### 5 · Falla el papel

:::{tip} Predice
Añade una nota que diga «El examen de física es el lunes a las doce.» y vuelve a preguntar. Ahora hay dos que no están de acuerdo. ¿Qué hará?
:::

Contesta «El lunes a las doce». Si las pones al revés, también, así que no es que se quede con la última. Por dentro está casi a cara o cruz: una vez con un 63 % de seguridad y la otra con un 55 %. **Pero a ti no te lo dice.**

Un modelo con documentos no sabe **cuál es el bueno**. Si en la carpeta están el horario de este curso y el del pasado, contestará con uno de los dos, tan seguro.

Con el papel delante se inventa mucho menos. No deja de equivocarse: **se equivoca con tus papeles**.

### 6 · Hacerlo con un asistente de verdad

- **Dale el texto y pídele que conteste con él.** «Usa solo este texto. Si no está, di que no está».
- **Pide la frase.** «Copia al lado la frase de donde lo sacas». Se comprueba en diez segundos buscándola en el original. Si no aparece, se la ha inventado.
- **Limpia la carpeta.** Quita las versiones viejas antes, no después.
- **Trocea con sentido.** Un trozo que dice «el plazo es de diez días» no sirve si no dice **de qué**. Un título en cada apartado ayuda a quien busca, sea persona o programa.
- **No lo pegues todo por si acaso.** Se mezclan los renglones, lo del medio se lee peor y cada letra se paga ([capítulo 14](14-contexto.md)).
- **Mira qué estás pegando.** Si hay datos de personas, primero el [capítulo 20](20-ley.md).

::::{div}
:class: afondo
### 7 · Cómo se ordenan las notas

Que coincida «el» no quiere decir nada. Que coincida «física», sí. Una palabra vale más cuanto **menos notas** la tienen.

Si hay $N$ notas y la palabra $w$ sale en $n_w$, aquí cada coincidencia suma

```{math}
\log\left(1 + \frac{N}{n_w}\right)
```

Con cuarenta notas, «examen», que está en dos, suma $\log 21 = 3{,}04$. «Capital», que está en cinco, $\log 9 = 2{,}20$. Las palabras como «el», «de» o «cuándo» se quitan antes.

La idea es de Karen Spärck Jones, en 1972, y los buscadores todavía la usan. La fórmula de siempre, BM25, le añade dos cosas: que repetir una palabra cuenta cada vez menos, y que en un texto largo es más fácil coincidir por casualidad.

### 8 · Lo que se aprende es a copiar

¿Dónde está, por dentro, «ir a la nota y copiar»? En las cabezas del [capítulo 8](08-atencion.md). Para escribir la letra siguiente de «Dinamarca», una cabeza busca **dónde ha salido antes** lo que acaba de escribir y mira qué venía después.

Se llaman **cabezas de inducción**. Se han visto [con claridad en modelos pequeños](https://arxiv.org/abs/2209.11895), y en los grandes hay indicios fuertes. Son lo que permite que un modelo use una palabra que no ha visto nunca, solo porque la tiene delante.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El examen con apuntes | Nuestro modelo | Un asistente con tus PDF |
|---|---|---|---|
| Qué se busca | La página | Las notas que comparten palabras | Los trozos más parecidos |
| Dónde se pone | En la mesa | En 256 letras | En la ventana |
| Cómo se comprueba | «Lo pone aquí» | La nota en verde | La cita, si la pides |
:::

## Conexiones

- En **bibliotecas**, esto se llama documentación, y es un oficio. Un buen índice vale más que un buen lector.
- En **clase**, es la diferencia entre «¿qué sabes?» y «¿sabes buscarlo y entenderlo?». Son dos exámenes distintos.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"sql","ruta":"/capitulos/indices","texto":"Encontrar una fila entre millones sin leerlas todas."},
{"libro":"python","ruta":"/capitulos/ficheros","texto":"Abrir un documento y trabajar con lo que pone."},
{"libro":"julia","ruta":"/capitulos/vectores","texto":"Parecido como ángulo entre dos flechas."}
]}
```

## La grieta

Hay algo raro en lo que has visto. Con el mando a cero, sin ninguna nota, el modelo no se inventa nada. Escribe **«Busco «Hamlet».»**

¿A quién se lo dice? No hay nadie.

¿Y si hubiera alguien?

## Ejercicios

1. **Quién hace qué.** De los tres pasos —buscar, pegar y contestar—, ¿cuáles hace el modelo?

2. **Dónde está el fallo.** En cada caso di si ha fallado la búsqueda, el papel o la lectura:
   - a) Pregunta por las vacaciones y le llega el trozo de las bajas médicas.
   - b) Le llega el trozo correcto, que dice «30 días», y contesta «20 días».
   - c) Le llega «30 días», contesta «30 días», y desde enero son 32.

3. **Arregla la nota.** ¿Por qué estos trozos sirven de poco? Reescríbelos.
   - a) «El plazo es de diez días.»
   - b) «Ver el apartado anterior.»
   - c) «Lo lleva ella.»

4. **Tus notas.** Añade tres notas tuyas en el visualizador y pregunta por ellas. ¿Qué forma tienen que tener para que las encuentre? ¿Y para que las lea bien?

5. **La cita.** Le pides a un asistente que conteste con un PDF y copie la frase. Buscas la frase en el PDF y no está. ¿Qué haces?

6. **¿Verdadero o falso?**
   - a) Al darle un documento, el modelo aprende.
   - b) Con documentos ya no se equivoca.
   - c) Si contesta mal, el primer sospechoso es lo que le ha llegado a la ventana.
   - d) Conviene pegarle siempre todo lo que tengas.

::::{div}
:class: afondo
7. **Pesar palabras.** En las cuarenta notas, «instituto» sale en una. ¿Cuánto suma si coincide? ¿Y una palabra que saliera en las cuarenta?

8. **Trocear.** Un documento tiene 3.000 letras y en la ventana caben tres trozos de 200. ¿Qué parte del documento lee el modelo? ¿Qué se pierde si la respuesta está repartida en cinco párrafos?
::::

## Solucionario

1. **Solo contestar.** Buscar y pegar los hace un programa.
2. a) **La búsqueda.** b) **La lectura.** c) **El papel.**
3. a) No dice de qué: «El plazo **para reclamar la nota** es de diez días». b) No dice nada por sí solo: hay que copiar lo que hace falta. c) No se sabe qué ni quién: «El **transporte** lo lleva **Elvira Ramos**».
4. Es abierta. Para encontrarla, tiene que compartir palabras con la pregunta. Para leerla bien, le va mejor una frase como las que practicó: «… es …» o «… está en …».
5. No usar la respuesta. Si la cita es inventada, lo demás **puede serlo también**. Se busca a mano, o se le pide otra vez dándole solo esa página.
6. a) **Falso.** Lo lee, y sus números no cambian. b) **Falso.** Falla la búsqueda, falla el papel o falla la lectura. c) **Verdadero.** d) **Falso.** Se paga todo y lo del medio se lee peor.

::::{div}
:class: afondo
7. $\log 41 = $ **3,71**. La que sale en todas, $\log 2 = $ **0,69**: poco, porque no distingue.
8. 600 de 3.000: **la quinta parte**. Si la respuesta está en cinco sitios, le llegan tres como mucho. Para «resume todo» o «cuántas veces sale», buscar trozos **no sirve**: hay que leerlo entero, por partes.
::::
