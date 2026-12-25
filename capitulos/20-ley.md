---
title: "Privacidad, coste y ley"
subtitle: ¿Qué puedo pegar, cuánto cuesta y qué está permitido?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Te contratan en una gestoría. El primer día te explican tres cosas, y ninguna es de números.

Qué papeles **no pueden salir** de la oficina. Cuánto **cuesta** cada llamada. Y qué cosas, aunque sepas hacerlas, **no las puedes hacer**.

## La pregunta

Un asistente tiene detrás una empresa, una factura y unas leyes. ¿Adónde va lo que escribes? ¿Quién lo paga? ¿Y qué no se puede hacer con una IA, aunque funcione?

## La idea

| La gestoría | El asistente |
|---|---|
| Qué sale de la oficina | **Todo lo que pegas** sale de tu ordenador |
| Aunque tapes el nombre, se sabe de quién es | **Los detalles juntos** señalan a una persona |
| La llamada larga cuesta más | Se paga **por fichas**, y en cada turno se relee todo |
| Lo que no se puede hacer | La ley mira **para qué se usa**, no qué modelo es |

## Construcción

### 1 · Adónde va

El modelo de este libro funciona en tu navegador. Lo que le escribes no va a ningún sitio.

Con un asistente grande, no es así. Tu texto viaja a los ordenadores de una empresa, allí se lee y se guarda. **Cuánto tiempo y para qué** depende de tres cosas: la empresa, el tipo de cuenta y un interruptor que casi nadie ha mirado.

:::{note} Con fecha: 25 de diciembre de 2026
| Cuenta personal de… | ¿Se usa para entrenar? | Dónde se cambia |
|---|---|---|
| **ChatGPT** | Sí, si no lo apagas | [Ajustes → Controles de datos (*Improve the model for everyone*)](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| **Claude** | Solo si el interruptor está encendido. Entonces puede guardarse hasta cinco años; si está apagado, treinta días | [Ajustes → Privacidad](https://privacy.claude.com/es/articles/10023548-cuanto-tiempo-almacenas-mis-datos) |
| **Gemini** | Sí, si tienes 18 años o más y no lo apagas. Algunas conversaciones las leen personas, y esas copias duran hasta tres años aunque borres la conversación | [Actividad de Gemini](https://support.google.com/gemini/answer/13594961) |

Las cuentas de empresa y de centro educativo suelen tener otras condiciones, y por defecto no se usan para entrenar. Míralo en la tuya: esto **cambia varias veces al año**.
:::

Tarda un minuto. Hazlo ahora.

Aunque esté apagado, sigue saliendo de tu ordenador. El interruptor decide qué se hace después.

### 2 · Tapar el nombre no basta

:::{tip} Predice
Es un instituto inventado, con mil alumnos. No dices ningún nombre. Solo el curso, dónde vive, el mes en que cumple años, lo que hace por la tarde y con quién vive. ¿Cuántos quedarán?
:::

```{anywidget} ../widgets/descarta.mjs
{"modo":"gente","empieza":[],"titulo":"Tengo un caso en clase","etiqueta":"2 · Señalar sin nombrar","idea":"Vas a contarle a un asistente un caso, sin decir quién es. Pulsa lo que vas contando y mira cuántos quedan.",
"nota":"Todavía no has contado nada. Podría ser cualquiera de los mil."}
```

Es **la misma cuenta** del [capítulo 17](17-pedir.md). Allí cada detalle descartaba respuestas y te acercaba a lo que querías. Aquí descarta personas y te acerca a una.

No hace falta que sea un pueblo. En Estados Unidos, con el código postal, el sexo y la fecha de nacimiento se señala a una sola persona en [el 63 % de los casos](https://crypto.stanford.edu/~pgolle/papers/census.pdf).

### 3 · Qué quitar y qué dejar

Quitarlo todo tampoco sirve: si no cuentas nada, no te puede ayudar. Hay que separar **quién es** de **qué le pasa**.

```{anywidget} ../widgets/borra.mjs
{"titulo":"Antes de pegar","etiqueta":"3 · Quitar lo que sobra","idea":"Es un mensaje inventado. Toca cada trozo subrayado que no debería salir de ahí. Deja los que hacen falta para que te ayude.",
"nota":"Toca un trozo para cambiarlo. Tócalo otra vez para volver a ponerlo. Cuando acabes, comprueba.",
"fin":"**Listo.** No señala a nadie y sigue diciendo todo lo que hace falta para ayudarte.",
"trozos":["Soy tutora en ",{"t":"el instituto Miramar, de Vilanova","pon":"un instituto","dato":true,"dice":"El centro y el pueblo descartan a casi todo el mundo. Y para hacer un plan de repaso no hacen falta."},". Tengo a ",{"t":"Lucía Martín Soler","pon":"una alumna","dato":true,"dice":"El nombre no le sirve de nada para ayudarte."}," en ",{"t":"2.º de Bachillerato","pon":"un curso","dice":"El curso sí hace falta: dice qué tiene que saber."},". ",{"t":"Nació el 14 de marzo de 2009","pon":"Tiene la edad del curso","dato":true,"dice":"Una fecha de nacimiento señala casi tanto como un nombre."},". Falta muchos lunes ",{"t":"porque tiene ansiedad y se está medicando","pon":"por motivos personales","dato":true,"dice":"Es un dato de **salud**. La ley lo protege más que a los demás, y no cambia el plan."},". ",{"t":"Sabe derivar, pero no sabe plantear los problemas de optimización","pon":"Va mal en Matemáticas","dice":"Esto es justo lo que hay que resolver. Déjalo."},". El examen es ",{"t":"dentro de dos semanas","pon":"pronto","dice":"Hace falta: sin el plazo no hay plan."},". Su madre, ",{"t":"en el 600 000 000","pon":"por teléfono","dato":true,"dice":"Un teléfono lleva directo a una persona."},", me pide un plan de ",{"t":"veinte minutos al día","pon":"un rato al día","dice":"También hace falta: es lo que hace que el plan sea posible."},"."]}
```

La regla que se recuerda: **si no lo dirías en voz alta en el autobús, no lo pegues**.

Y si es de otra persona, no decides tú solo. Los datos de tus alumnos, de tus clientes o de tus pacientes no son tuyos. En un centro o en una empresa hay que usar la herramienta que **el centro o la empresa** haya autorizado, no tu cuenta personal.

### 4 · Cuánto cuesta

Hay dos maneras de pagar. Con una **suscripción** pagas al mes y tienes un tope de uso. Con la **API**, que es por donde se conectan los programas, pagas **por fichas**: un precio por lo que lee y otro, unas cinco veces mayor, por lo que escribe.

:::{tip} Predice
Una conversación de veinte turnos, ¿cuesta veinte veces lo que una de un turno?
:::

```{anywidget} ../widgets/coste.mjs
{"titulo":"La factura","etiqueta":"4 · Por fichas","idea":"Mueve los mandos. En color, lo que pagas por leer. En negro, por escribir.",
"nota":"Una pregunta suelta cuesta muy poco. Sube los turnos y pega un documento."}
```

Cuesta unas **sesenta** veces más. Con respuestas de 300 palabras, el primer turno sale en Opus 5.6 por menos de un céntimo de dólar. Los veinte, por 0,56 dólares. Y dos de cada tres céntimos se van en **releer**.

Es el [capítulo 14](14-contexto.md) convertido en dinero: no se acuerda de nada, así que **en cada turno lo relee todo desde el principio**. Para que duela menos, las empresas guardan lo ya leído y lo cobran mucho más barato: en Opus 5.6, 0,20 dólares por millón en lugar de 4.

Dos costumbres que se notan: **conversación nueva para tema nuevo**, y usar el modelo pequeño para lo pequeño. Entre el primero y el último de la lista hay **cuarenta veces** de diferencia.

**¿Y la energía?** Google [midió la suya en 2025](https://arxiv.org/abs/2508.15734): la mitad de las peticiones de texto a Gemini gastan menos de **0,24 vatios hora**. Es lo que gasta un microondas en un segundo. Mil peticiones son 0,24 kilovatios hora: menos que una lavadora. Con tres avisos: lo mide la propia empresa, no cuenta el entrenamiento, y un vídeo o un agente que trabaja una hora gastan muchísimo más que una pregunta.

### 5 · Qué está permitido

En Europa hay una ley de IA, el [Reglamento 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng). Lo primero que hay que saber es que **no clasifica modelos: clasifica usos**. Con el mismo modelo se puede hacer algo que no necesita nada y algo que está prohibido.

Tiene cuatro escalones:

```{anywidget} ../widgets/ley.mjs
{"titulo":"¿En qué escalón está?","etiqueta":"5 · Clasificar usos","idea":"Nueve usos. Casi todos podrían pasar en un centro educativo. Elige el escalón y mira por qué.",
"nota":"Piensa en **para qué se usa** y en qué le pasa a una persona si se equivoca.",
"casos":[
{"corto":"Corregir la ortografía","n":"Un corrector ortográfico que usa IA.","es":3,"dice":"No decide nada sobre nadie. La mayoría de los usos están aquí."},
{"corto":"Ver si se aburren","n":"Una cámara que mira la cara de los alumnos y avisa de quién se está aburriendo.","es":0,"dice":"Deducir emociones está prohibido **en centros educativos y en el trabajo**, salvo por motivos médicos o de seguridad."},
{"corto":"El chat de secretaría","n":"Un chat en la web del centro que contesta dudas de matrícula.","es":2,"dice":"Tiene que quedar claro que **se está hablando con una máquina**."},
{"corto":"Admitir alumnos","n":"Un programa que decide a quién se admite en un ciclo formativo.","es":1,"dice":"Decide si alguien puede estudiar. Tendrá que cumplir muchos requisitos: datos de calidad, registro, una persona que lo supervise…"},
{"corto":"Poner la nota","n":"Un programa que corrige los exámenes y pone la nota.","es":1,"dice":"Evaluar lo que se ha aprendido está en la lista, con nombre propio."},
{"corto":"Ideas para una clase","n":"Pedirle a un asistente cinco ideas para empezar el tema de derivadas.","es":3,"dice":"Este reglamento no te pide nada especial. Eso sí: sin datos de nadie."},
{"corto":"Vigilar si copian","n":"Un programa que vigila un examen en línea y avisa de quién parece que copia.","es":1,"dice":"Detectar conductas prohibidas durante un examen también está en la lista."},
{"corto":"Un vídeo falso","n":"Un vídeo hecho con IA en el que la alcaldesa dice algo que no ha dicho.","es":2,"dice":"Hay que **avisar de que es artificial**. Y si engaña o hace daño, además entran otras leyes."},
{"corto":"Puntuar a la gente","n":"Un ayuntamiento que puntúa a los vecinos por su comportamiento y, según los puntos, los trata peor.","es":0,"dice":"La puntuación social está prohibida."}]}
```

:::{note} Con fecha: 25 de diciembre de 2026
No todo se aplica desde el mismo día. En julio de 2026, [otro reglamento](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) retrasó una parte.

| Desde | Qué |
|---|---|
| 2 de febrero de 2025 | Lo **prohibido** |
| 2 de agosto de 2026 | **Avisar**: los chats y las imágenes, voces y vídeos falsos |
| 2 de diciembre de 2026 | También prohibido: crear imágenes íntimas de alguien sin su permiso y material de abuso de menores |
| **2 de diciembre de 2027** | El **alto riesgo** de la lista: educación, empleo, servicios esenciales… |
| 2 de agosto de 2028 | El alto riesgo dentro de productos, como un ascensor o un juguete |

Además, quien ofrece o usa IA en su trabajo tiene que tomar medidas para que **su gente la entienda**. España no tiene una ley propia de IA: había un proyecto en el Congreso, y [caducó el 6 de octubre de 2026](https://www.congreso.es/es/proyectos-de-ley?p_p_id=iniciativas&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_iniciativas_mode=mostrarDetalle&_iniciativas_legislatura=XV&_iniciativas_id=121%2F000096) al disolverse las Cortes. El reglamento europeo se aplica igual, sin esperar a ninguna ley española.
:::

Esta ley no es la única. La de **protección de datos** se aplica desde antes y a todo: también a pegar un nombre en un chat. En España, además, un menor solo puede dar permiso para usar sus datos **a partir de los 14 años**; antes, lo dan sus padres.

:::{warning} Un aviso
Esto es un mapa, no un consejo legal. Si vas a decidir algo que afecte a otras personas, pregunta a quien lleve la protección de datos en tu centro o en tu empresa.
:::

::::{div}
:class: afondo
### 6 · Por qué crece así

Si en cada turno se añaden $a$ fichas a la conversación, en el turno $t$ se leen $t \cdot a$. En total, tras $n$ turnos:

```{math}
a + 2a + 3a + \dots + na = \frac{n(n+1)}{2}\,a
```

Es una parábola. El doble de turnos, **cuatro veces** más de lectura. Lo que escribe el modelo, en cambio, crece en línea recta.

### 7 · Contar cuántos quedan

Con mil personas y detalles independientes, la media de los que coinciden contigo es mil por el producto de las proporciones. Curso (15 %), pueblo (12 %), mes (1 de 12), actividad (3 %):

```{math}
1000 \cdot 0{,}15 \cdot 0{,}12 \cdot \tfrac{1}{12} \cdot 0{,}03 \approx 0{,}045
```

Ni la vigésima parte de una persona. O sea: si alguien coincide, **eres tú**. Los detalles raros valen más, igual que en el [capítulo 17](17-pedir.md): remo descarta a 97 de cada 100; «nada fijo», a 74.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | La gestoría | Un aula | Tu próximo mensaje |
|---|---|---|---|
| Qué no sale | Los papeles de un cliente | Los datos de un alumno | Lo que señale a alguien |
| Qué cuesta | El tiempo | Las fichas | Releer lo de antes |
| Qué manda | Para qué es | Si decide sobre alguien | Si decide sobre alguien |
:::

## Conexiones

- En **estadística**, contar cuántas personas comparten unos datos se llama *k*-anonimato. Un archivo es más seguro cuantas más coinciden.
- En **derecho**, mirar el uso y no el aparato es lo normal: un cuchillo de cocina no está prohibido.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"sql","ruta":"/capitulos/agrupar","texto":"Contar cuántas filas comparten curso, pueblo y mes."},
{"libro":"r","ruta":"/capitulos/data-frames","texto":"Quitar columnas antes de compartir una tabla."},
{"libro":"python","ruta":"/capitulos/bucles","texto":"Una suma que crece dentro de otra: por qué sale una parábola."}
]}
```

## La grieta

Ya sabes qué no pegar, cuánto cuesta y qué no se puede.

Queda lo que más preguntan en un claustro y en una casa. No es si se puede. Es si **conviene**.

¿Ayuda a aprender, o a no aprender?

## Ejercicios

1. **Tu interruptor.** Abre los ajustes del asistente que uses y busca si tus conversaciones sirven para entrenar. ¿Estaba como tú creías?

2. **Quita y deja.** Reescribe este mensaje sin que señale a nadie y sin que pierda lo útil: «Mi vecino Ramón, el del tercero, que es bombero y se acaba de divorciar, pone música a las dos de la mañana. ¿Cómo se lo digo sin que se enfade?».

3. **La factura.** Con los precios del visualizador, ¿cuánto cuesta en Opus 5.6 que lea un documento de 20.000 palabras una sola vez? ¿Y si le haces diez preguntas en la misma conversación, contando solo la lectura del documento?

4. **El escalón.** Clasifica: a) un programa que ordena currículos para un puesto; b) uno que recomienda qué libro leer después; c) uno que deduce por la voz si un empleado está enfadado.

5. **Mismo modelo.** Pon dos usos del mismo asistente que estén en escalones distintos.

6. **¿Verdadero o falso?**
   - a) Si apago el entrenamiento, lo que escribo no sale de mi ordenador.
   - b) Sin nombre no hay datos personales.
   - c) Un turno más, al final de una conversación larga, cuesta más que el primero.
   - d) La ley europea dice qué modelos están prohibidos.

::::{div}
:class: afondo
7. **Parábola.** En una conversación se añaden 500 fichas por turno. ¿Cuántas se leen en total en 10 turnos? ¿Y en 20?

8. **Cuántos quedan.** En una ciudad de 80.000 personas, ¿cuántas comparten contigo el día y el mes de nacimiento? ¿Y si se añade el año, suponiendo que hubiera 80 años posibles igual de probables?
::::

## Solucionario

1. Es abierta. Lo importante es **haberlo mirado**.
2. Por ejemplo: «Un vecino pone música de madrugada. Tenemos buena relación y está pasando una mala racha. ¿Cómo se lo digo sin que se enfade?». El nombre, el piso, el oficio y el divorcio **sobran**.
3. 20.000 palabras son unas 30.000 fichas: 30.000 × 4 / 1.000.000 = **0,12 dólares**. Con diez preguntas lo lee diez veces: **1,20 dólares**, si no se aprovecha lo ya leído.
4. a) **Alto riesgo**: el empleo está en la lista. b) **Nada especial.** c) **Prohibido**: deduce emociones en el trabajo.
5. Es abierta. Por ejemplo: que te proponga preguntas para un examen (nada especial) y que **ponga la nota** (alto riesgo).
6. a) **Falso.** Sale igual; cambia lo que se hace después. b) **Falso.** Los detalles juntos señalan. c) **Verdadero.** Relee todo lo anterior. d) **Falso.** Dice qué **usos**.

::::{div}
:class: afondo
7. 10 · 11 / 2 · 500 = **27.500**. 20 · 21 / 2 · 500 = **105.000**: casi cuatro veces más.
8. 80.000 / 365 = unas **219**. Con el año, 219 / 80 = **2 o 3**. Tres números, y casi te han encontrado.
::::
