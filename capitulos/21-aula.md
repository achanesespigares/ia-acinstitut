---
title: "IA en el aula"
subtitle: ¿Ayuda a aprender, o a no aprender?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En el gimnasio hay dos maneras de usar a un entrenador.

En una, te mira, te corrige la postura y te pone cinco kilos más de los que tú te habrías puesto. En la otra, **levanta él las pesas**.

En las dos la barra sube. Y en las dos sales contento.

## La pregunta

Un alumno hace los ejercicios con un asistente y le salen todos. ¿Ha aprendido? ¿Lo sabrá en el examen? ¿Y cómo se sabe si lo ha hecho él?

## La idea

| El gimnasio | El aula |
|---|---|
| Sube la barra | Sale **el ejercicio** |
| Se hace el músculo | Se queda **en la cabeza** |
| El que levanta por ti | Pedir **la respuesta** |
| El que te corrige | Pedir **una pista, una pregunta, un repaso** |
| ¿Quién ha hecho la fuerza? | ¿Quién ha hecho **el esfuerzo**? |

Todo el capítulo es la última línea.

## Construcción

### 1 · Practicar con ayuda

Otoño de 2023. Un instituto de Turquía, casi mil alumnos y las clases de Matemáticas de siempre. Se reparten al azar en tres grupos para las sesiones de práctica:

- **Sin ayuda**: con el libro y los apuntes.
- **Con el asistente**, tal cual: el GPT-4 de entonces, para preguntarle lo que quieran.
- **Con el tutor**: el mismo GPT-4, con otro encargo. Da pistas y no la solución, y sabe en qué suele fallar la gente en cada ejercicio.

Después viene un examen, **sin nada**.

:::{tip} Predice
¿Quién lo hace mejor en el examen? Apuesta antes de mirar.
:::

```{anywidget} ../widgets/practica.mjs
{"titulo":"Mil alumnos y tres maneras de practicar","etiqueta":"1 · Un experimento","idea":"Elige el grupo que crees que sacará mejor nota en el examen. Después mira las dos pantallas.",
"nota":"Son datos de un estudio de verdad. La raya marca lo que hicieron los de «Sin ayuda».",
"notaPractica":"Mientras practican, no hay color. Los del asistente lo hacen casi la mitad mejor que los que no tienen ayuda. Los del tutor, **más del doble**. Ahora mira el examen.",
"notaExamen":"Los que habían practicado con el asistente sacan **un 17 % menos que los que no tuvieron nada**. Los del tutor se quedan más o menos igual que ellos: no pierden, y tampoco ganan.",
"grupos":[
{"n":"Sin ayuda","pie":"El libro y los apuntes","practica":100,"examen":100},
{"n":"Con el asistente","pie":"GPT-4, tal cual","practica":148,"examen":83,"dice":{"practica":"148","examen":"83"}},
{"n":"Con el tutor","pie":"GPT-4, con pistas y sin soluciones","practica":227,"examen":100,"dice":{"practica":"227","examen":"≈ 100"}}]}
```

El estudio es de Bastani y otros, y salió en [PNAS en 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/).

Miraron también qué le escribían al asistente. El mensaje más repetido era **«¿Cuál es la respuesta?»**.

Y les preguntaron qué tal. Los del asistente **no habían notado nada**: no creían haber aprendido menos. Los del tutor creían que el examen les había salido bastante mejor, y tampoco.

Esa es la trampa: **la práctica engaña a todo el mundo**. Al alumno, que ve que le sale. A los padres, que ven los deberes hechos. Y al profesor, que los ve bien.

### 2 · Lo que cuesta es lo que queda

¿Por qué? No hace falta la IA para explicarlo. En 2006, [dos psicólogos](https://pubmed.ncbi.nlm.nih.gov/16507066/) pidieron a unos estudiantes que se aprendieran un texto. Unos lo leían cuatro veces. Otros lo leían una y tres veces **intentaban recordarlo** en una hoja en blanco, sin mirar.

| Recuerdan… | A los cinco minutos | A la semana |
|---|---|---|
| Leer, leer, leer, leer | **81 %** | 40 % |
| Leer, recordar, recordar, recordar | 75 % | **61 %** |

A los cinco minutos gana releer. A la semana, pierde de largo. Y los que releían estaban **más seguros** de que se lo sabían.

Sacar algo de la cabeza es lo que lo fija. Un asistente que te da la respuesta te quita justo ese rato, que es el incómodo y el que sirve.

### 3 · El mismo modelo, otro encargo

El asistente y el tutor del experimento eran **el mismo modelo**. Cambiaba lo que se le había pedido. Es el [capítulo 17](17-pedir.md).

Bien encargado, puede hacer más que no estorbar. En Harvard hicieron [otro experimento](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/), con 194 estudiantes de Física: una clase participativa con buenos profesores, contra un tutor de IA en casa. Los del tutor **aprendieron más, y en menos tiempo**.

Pero no era un chat abierto. Lo habían preparado los profesores: con las soluciones dentro, para que no se las inventara; de paso en paso; y con la orden de hacer que el alumno lo intentara primero.

Aquí tienes cuatro encargos de ese estilo:

```{anywidget} ../widgets/pedido.mjs
{"titulo":"Que haga de entrenador","etiqueta":"3 · Encargos para estudiar","idea":"Elige uno, cambia lo que esté entre corchetes y cópialo. Sirven con cualquier asistente.",
"nota":"Fíjate en la última casilla: es la que evita que levante él las pesas.",
"campos":[
{"id":"quien","n":"Quién soy y qué estudio","sino":"no sabrá desde dónde empezar."},
{"id":"que","n":"Qué quiero que hagas","sino":"te lo explicará todo él."},
{"id":"con","n":"Con qué","sino":"usará lo que recuerde, que puede no ser lo de tu clase."},
{"id":"no","n":"Lo que no quiero que hagas","sino":"te dará la solución a la primera."}],
"casos":[
{"n":"Pregúntame","dice":"Es la fila de abajo de la tabla: **recordar** en lugar de releer.","v":{"quien":"Estudio 2.º de Bachillerato y tengo examen de [integrales] el [jueves].","que":"Hazme preguntas de una en una, de fácil a difícil. Espera mi respuesta antes de seguir. Si fallo, dame una pista y déjame volver a intentarlo.","con":"Usa solo estos apuntes, que son los de clase: [pega tus apuntes]","no":"No me des la respuesta hasta que lo haya intentado dos veces. Al final, dime las tres cosas que tengo que repasar."}},
{"n":"¿Dónde me he equivocado?","dice":"Te señala el sitio. **Arreglarlo es cosa tuya.**","v":{"quien":"Estoy en 1.º de Bachillerato, con [trigonometría].","que":"Este es mi ejercicio, hecho por mí. Dime en qué línea está el primer error y qué tipo de error es.","con":"Enunciado: [pega el enunciado]. Mi resolución: [pega lo que has hecho]","no":"No lo corrijas ni me enseñes la solución buena. Quiero encontrarla yo."}},
{"n":"Te lo explico yo","dice":"Explicarlo es la manera más rápida de descubrir **qué no sabes**.","v":{"quien":"Tengo que explicar [qué es una derivada] y quiero saber si lo entiendo de verdad.","que":"Haz de alguien de 14 años que no sabe nada del tema. Te lo voy a explicar yo. Interrúmpeme cuando algo no se entienda o me salte un paso.","con":"","no":"No me ayudes con la explicación. Solo pregunta. Al acabar, dime qué parte no ha quedado clara."}},
{"n":"Uno parecido","dice":"Sabes resolverlo cuando sabes resolver **el siguiente**.","v":{"quien":"Estudio [Física de 2.º de Bachillerato].","que":"Te paso un problema que ya sé hacer. Escribe tres parecidos: uno cambiando solo los números, otro cambiando lo que se pregunta y otro con la misma idea en una situación distinta.","con":"[pega el problema]","no":"Pon solo los enunciados. Las soluciones te las pediré después de hacerlos."}}]}
```

### 4 · ¿Lo ha hecho él?

Hay programas que dicen detectar si un texto es de una IA. Van con un porcentaje, y parecen serios.

:::{tip} Predice
Un detector pilla a 26 de cada 100 que usaron IA, y acusa sin motivo a 9 de cada 100 que no. En un curso, uno de cada diez trabajos es de una IA. Si acusa a alguien, ¿es más fácil que sea culpable o inocente?
:::

```{anywidget} ../widgets/detector.mjs
{"titulo":"A quién acusa","etiqueta":"4 · Los detectores","idea":"Doscientos trabajos. Cada círculo es uno. En negro, los honestos a los que acusa.",
"casos":[
{"n":"El de OpenAI, 2023","usan":10,"pilla":26,"falsa":9,"dice":"Son los datos que dio la propia empresa."},
{"n":"Con quien no es nativo","usan":10,"pilla":100,"falsa":61,"dice":"La media de siete detectores con redacciones en inglés de personas que lo estudian. Le hemos regalado que pille **a todos** los que usan IA."},
{"n":"Uno muy bueno","usan":10,"pilla":90,"falsa":2,"dice":"No conocemos ninguno así. Aunque lo hubiera:"}]}
```

- El primero lo hizo **OpenAI**, la empresa de ChatGPT. [Lo retiró a los seis meses](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/) por acertar poco.
- El segundo sale de [un estudio de 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10382961/). Los detectores acusaban de media al **61 %** de las redacciones escritas por personas que tenían el inglés como lengua extranjera. Con las de alumnos estadounidenses casi no fallaban. Ya sabes por qué: buscan texto **previsible**, y quien escribe con pocas palabras es previsible.

Ni siquiera el bueno del tercer caso sirve para acusar a nadie. De cada once acusados, dos son inocentes.

**Preguntárselo al asistente tampoco vale.** «¿Esto lo has escrito tú?» es una pregunta de las del [capítulo 15](15-inventar.md): no lo recuerda, y contesta algo que suena bien.

Lo que sí funciona es más viejo que la IA: **que lo explique**. Dos minutos. «¿Por qué has hecho este cambio de variable? ¿Y si aquí pusiera un menos?».

### 5 · Cambiar la tarea

Si una tarea la hace una IA en diez segundos, la pregunta no es cómo pillarlo. Es **qué queríamos que pasara en la cabeza** mientras la hacía.

| La tarea | Qué queríamos | Cómo se salva |
|---|---|---|
| Un resumen de un capítulo | Que lo lea y decida qué importa | En clase, a mano, sin el libro delante |
| Una colección de derivadas | Que le salgan solas | Menos y en clase; en casa, corregir una con errores |
| Un trabajo sobre un tema | Que busque, compare y ordene | Que entregue **el camino**: fuentes, versiones, qué descartó |
| Una redacción | Que encuentre qué quiere decir | Sobre algo que solo sabe él, y que la lea en voz alta |
| Un programa | Que piense en pasos | Que explique una línea y la cambie delante de ti |

Y decirlo **antes**, en el enunciado. Basta con tres etiquetas:

- **Sin IA.** Porque el esfuerzo es la tarea. Se hace en clase.
- **IA para preparar.** Para tener ideas, preguntar dudas y pedir críticas. Lo entregado lo escribe él.
- **IA para hacer, y lo cuentas.** Se valora qué ha pedido, qué ha cambiado y qué ha comprobado.

Hay [una escala parecida, de cinco niveles](https://arxiv.org/abs/2312.07086), que ya usan centros de varios países.

:::{note} Con fecha: 25 de diciembre de 2026
En España, el INTEF ha publicado en septiembre de 2026 [la segunda versión de su guía](https://intef.es/publicaciones_intef/guia-sobre-el-uso-de-la-inteligencia-artificial-en-el-ambito-educativo-version-2-0/) para centros. En Cataluña, el Departament d'Educació tiene [unas orientaciones](https://repositori.educacio.gencat.cat/handle/20.500.12694/5718) desde 2024. Lo que manda en tu aula es **el protocolo de tu centro**: pregunta qué herramientas están autorizadas y a partir de qué edad.
:::

### 6 · Para quien enseña

La misma pregunta sirve para el profesor: ¿qué esfuerzo es el tuyo, y cuál es solo trabajo?

**Le sale bien**, y se comprueba rápido: diez versiones de un ejercicio, un enunciado en catalán y en castellano, un texto a tres niveles de lectura, las cinco confusiones más corrientes de un tema.

**Con cuidado**: las soluciones. Hazlas tú, o compruébalas todas. Un error en un solucionario se multiplica por treinta.

**No**: poner la nota, y pegar trabajos con nombre. Lo primero está en la lista de alto riesgo y lo segundo son datos de otra persona ([capítulo 20](20-ley.md)).

::::{div}
:class: afondo
### 7 · La cuenta del detector

Es la probabilidad condicionada de 1.º de Bachillerato. Llama $u$ a los que usan IA, $p$ a los que pilla y $f$ a los honestos que acusa:

```{math}
P(\text{inocente} \mid \text{acusado}) = \frac{(1-u)\,f}{(1-u)\,f + u\,p}
```

Con $u = 0{,}1$, $p = 0{,}26$ y $f = 0{,}09$ sale $0{,}081 / 0{,}107 = 76\,\%$. **Tres de cada cuatro acusados son inocentes**, con un detector que «solo falla el 9 %».

La confusión es la misma del taller del capítulo 17: $P(\text{acusado} \mid \text{inocente})$ es el 9 %. $P(\text{inocente} \mid \text{acusado})$ es el 76 %. Es el mejor problema que hay para explicar por qué no son lo mismo.

### 8 · Qué demuestra un experimento

¿Por qué creerse a Bastani y no a «mis alumnos con IA sacan peores notas»? Porque **se repartió al azar**. Si los que usan IA son los que ya iban peor, la nota no dice nada sobre la IA.

Y lo que no demuestra: que pase igual en primaria, en Historia, con los modelos de hoy o a lo largo de un curso entero. Es un instituto, cuatro sesiones de hora y media y el GPT-4 de 2023. Es de lo mejor que hay, y es poco.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El gimnasio | Un alumno | Un profesor |
|---|---|---|---|
| El esfuerzo que cuenta | Levantar | Recordar, equivocarse, corregir | Decidir qué se aprende y mirar si ha pasado |
| Lo que se puede delegar | Llevar la cuenta | Las preguntas, las pistas | Las versiones, los formatos |
| La señal de alarma | No cansarse | Que salga todo a la primera | Que todos entreguen perfecto |
:::

## Conexiones

- En **medicina**, el problema del detector se llama falso positivo. Por eso no se hacen pruebas a todo el mundo de enfermedades raras.
- En **psicología**, lo de recordar en lugar de releer se llama efecto del examen. No tiene nada que ver con las notas.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"r","ruta":"/capitulos/distribuciones","texto":"Qué es casualidad y qué no, al comparar grupos."},
{"libro":"julia","ruta":"/capitulos/probabilidad","texto":"La probabilidad condicionada, simulada mil veces."},
{"libro":"git","ruta":"/capitulos/commit","texto":"Entregar el camino: cada versión, con su fecha y su porqué."}
]}
```

## La grieta

Aquí acaba lo que no caduca: una recta, una red, un transformer, y qué hacer con él.

Lo demás se mueve cada mes. Cuál es el mejor modelo, qué herramienta usar, qué ley ha entrado en vigor.

Eso no puede ser un capítulo. Tiene que ser un **cuaderno vivo**.

## Ejercicios

1. **Quién levanta.** En cada caso, ¿quién hace el esfuerzo?
   - a) Pedir que te resuma el tema.
   - b) Resumirlo tú y pedir que te diga qué falta.
   - c) Pedir un esquema para empezar un trabajo.
   - d) Pedir diez preguntas y contestarlas sin mirar.

2. **La trampa de la práctica.** Un alumno trae los deberes perfectos y suspende. Sin acusarle de nada, ¿qué dos preguntas le harías?

3. **El detector, en un curso honesto.** En el visualizador, pon a cero los trabajos hechos con IA y deja las falsas alarmas en 9. ¿A cuántos acusa? ¿Cuántos son culpables?

4. **Cambia una tarea.** Coge una que mandes, o que te hayan mandado. ¿Qué tenía que pasar en la cabeza? Reescríbela para que pase.

5. **Tu encargo.** Prueba «Pregúntame» con un tema que creas saberte. ¿En qué pregunta te has parado?

6. **¿Verdadero o falso?**
   - a) Si los ejercicios salen, se está aprendiendo.
   - b) En el experimento, el tutor hizo que sacaran mucha mejor nota en el examen.
   - c) Un detector que falla poco puede acusar sobre todo a inocentes.
   - d) Releer da más seguridad que intentar recordar.

::::{div}
:class: afondo
7. **Si copian muchos.** Con el mismo detector (26 % y 9 %), ¿qué parte de los acusados es inocente si el 60 % ha usado IA?

8. **Un detector útil.** Uno de cada diez usa IA y el detector pilla a todos. ¿A cuántos honestos puede acusar, como mucho, para que solo uno de cada cien acusados sea inocente?
::::

## Solucionario

1. a) **La IA.** b) **Tú.** c) **A medias**: ordenar es parte del trabajo. d) **Tú.**
2. Por ejemplo: «Explícame este paso» y «¿Cómo los hiciste?». Si los hizo con ayuda, lo útil es saber **con cuál**.
3. Acusa a **18**, y **ninguno** es culpable.
4. Es abierta. Si no sabes decir qué tenía que pasar en la cabeza, quizá la tarea **sobra**.
5. Es abierta. Donde te has parado es **lo que hay que estudiar**.
6. a) **Falso.** b) **Falso.** Se quedaron más o menos como los que no tuvieron nada. c) **Verdadero**, si hay pocos culpables. d) **Verdadero.** Y esa es la trampa.

::::{div}
:class: afondo
7. 0,4 · 0,09 / (0,4 · 0,09 + 0,6 · 0,26) = 0,036 / 0,192 = **19 %**. El mismo detector, y otra respuesta: depende de cuántos lo usen.
8. Hace falta 0,9 f / (0,9 f + 0,1) = 0,01, es decir, f = 0,00112: **uno de cada 900**, más o menos.
::::
