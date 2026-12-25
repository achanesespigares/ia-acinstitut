---
title: "Pedir bien"
subtitle: ¿Por qué al otro le sale a la primera?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Entras en una peluquería nueva, te sientas y dices: «Córtame el pelo».

Te lo cortan. Muy bien cortado. Y no es lo que querías.

La de al lado ha traído una foto y ha dicho: «Las puntas, dos dedos, y que me lo pueda recoger». Sale contenta. Es el mismo peluquero.

## La pregunta

Hay quien le pide algo a un asistente y le sirve a la primera, y quien lo deja por imposible. Los dos usan el mismo modelo. ¿Qué hace distinto el primero? ¿Hay un truco, unas palabras mágicas?

## La idea

| La peluquería | La petición |
|---|---|
| «Córtame el pelo» | Hay **cientos** de respuestas que cumplen |
| «Las puntas, dos dedos» | Cada detalle **descarta** muchas |
| Lo que no dices lo decide él | Pone **lo más corriente** |
| La foto | Un **ejemplo** |
| Mirarte en el espejo antes de irte | Saber **cómo comprobarlo** |

No hay palabras mágicas. Pedir bien es **descartar**.

## Construcción

### 1 · Cada detalle descarta

Quieres una hoja de ejercicios. Puede ser de cuatro temas, para cuatro cursos, de tres tamaños, de cuatro tipos, y con soluciones o sin ellas. Son 384 hojas distintas, y todas son «una hoja de ejercicios».

:::{tip} Predice
Si solo dices el tema, ¿cuántas quedan? ¿Y si dices el tema y el curso?
:::

```{anywidget} ../widgets/descarta.mjs
{"modo":"hojas","empieza":["tema"],"titulo":"Las hojas posibles","etiqueta":"1 · Descartar","idea":"A la izquierda, la hoja que tienes en la cabeza. Pulsa lo que le vas a decir y mira cuántas quedan.",
"nota":"No le has dicho nada."}
```

Lo que no le dices no se queda en blanco. **Lo decide él**, y ya sabes cómo: en el [capítulo 11](11-elegir.md) vimos que, si no hay motivo para otra cosa, gana lo más probable. Lo más probable es lo de siempre.

Por eso las respuestas a una petición corta se parecen todas entre sí. No es que el modelo sea soso. Es que no le has dicho nada que lo saque del camino más pisado.

### 2 · Qué decir

No hace falta decirlo todo. Hace falta decir **lo que no va a adivinar**. Casi siempre son cinco cosas:

| | Pregunta que contesta | Si no lo dices |
|---|---|---|
| **Para quién y para qué** | ¿Quién lo va a leer? ¿Qué tiene que pasar después? | Escribe para un lector cualquiera |
| **Qué quieres** | ¿Un correo, una tabla, tres ideas? ¿Cómo de largo? | Lo alarga, y con títulos |
| **Con qué** | ¿De dónde salen los datos? | Los pone de memoria |
| **Un ejemplo** | ¿Cómo es uno bueno? | Coge el estilo de siempre |
| **Cómo sabrás que está bien** | ¿Qué vas a mirar tú antes de usarlo? | No sabes si te vale |

La última es la más olvidada y la más útil. Si no sabes decir cómo se comprueba, todavía no sabes qué quieres.

```{anywidget} ../widgets/pedido.mjs
{"titulo":"El taller","etiqueta":"2 · Escribir la petición","idea":"Elige un caso y cámbialo, o empieza en blanco. Lo de la derecha se copia y se pega donde quieras.",
"nota":"Borra una casilla y mira debajo de la petición: ahí sale lo que va a decidir él.",
"campos":[
{"id":"quien","n":"Para quién y para qué","sino":"escribirá para un lector cualquiera."},
{"id":"que","n":"Qué quieres","sino":"elegirá él la forma y el tamaño."},
{"id":"con","n":"Con qué","sino":"los datos saldrán de su memoria, y puede inventarlos."},
{"id":"como","n":"Un ejemplo, o cómo es uno bueno","sino":"sonará como todo lo que escribe."},
{"id":"mira","n":"Cómo sabrás que está bien","sino":"no te avisará de lo que falta."}],
"casos":[
{"n":"Un correo a las familias","v":{"quien":"Es para las familias de un grupo de 3.º de ESO. Quiero que el viernes todo el mundo traiga la autorización firmada.","que":"Escribe un correo de cinco líneas como mucho.","con":"La excursión es el viernes 16. Salimos a las 8:00 y volvemos a las 15:00. Hay que llevar bocadillo y la autorización firmada.","como":"Tono cercano y directo. La primera frase tiene que decir qué hay que hacer y para cuándo.","mira":"Si falta algún dato para que una familia sepa qué hacer, no lo pongas tú: dímelo aparte."}},
{"n":"Entender algo","v":{"quien":"Estudio 2.º de Bachillerato. Sé derivar, pero no entiendo para qué sirve la segunda derivada.","que":"Explícamelo en menos de 150 palabras, con un solo ejemplo.","con":"Usa la función x³ − 3x, que es la que estamos haciendo en clase.","como":"Empieza por algo que se pueda ver en la gráfica y deja la fórmula para el final.","mira":"Acaba con una pregunta corta para que yo compruebe si lo he entendido. No me des la respuesta."}},
{"n":"Una hoja de ejercicios","v":{"quien":"Es para 1.º de Bachillerato. Acabamos de ver la probabilidad condicionada y confunden P(A|B) con P(B|A).","que":"Hazme 5 problemas con texto, en una página, y las soluciones aparte, al final.","con":"","como":"Este es uno bueno: «En un instituto, el 40 % hace deporte y, de ellos, la mitad come en el comedor…». Números que salgan sin calculadora.","mira":"Comprueba cada solución con una tabla de doble entrada y enséñame la tabla."}},
{"n":"Un resumen","v":{"quien":"Tengo una reunión dentro de diez minutos y no he leído el documento.","que":"Dame las tres decisiones que hay que tomar y quién tiene que tomarlas.","con":"Usa solo el texto que pego debajo:","como":"Una línea por decisión.","mira":"Al lado de cada una, copia la frase del texto de donde la has sacado."}}]}
```

### 3 · Un ejemplo vale más que tres adjetivos

«Que sea ameno, pero riguroso, y con un tono cercano». ¿Cuántos textos caben ahí? Muchísimos. Cada uno entiende «ameno» a su manera, y el modelo también.

Un ejemplo, en cambio, descarta por diez sitios a la vez: la longitud, el tono, el orden, lo que sale y lo que no.

Este hallazgo le dio nombre a un artículo famoso. En 2020, el de GPT-3 se tituló [«Los modelos de lenguaje aprenden con pocos ejemplos»](https://arxiv.org/abs/2005.14165). Bastaba con ponerle delante unos cuantos casos resueltos para que hiciera una tarea que nadie le había enseñado. Sin tocar ni un número por dentro: solo con lo que hay **en la ventana**.

Nuestro modelo es demasiado pequeño para eso, y por eso enseña algo que en los grandes ya no se ve. Pregúntale lo mismo de cuatro maneras:

```{anywidget} ../widgets/chat.mjs
{"modelos":[{"id":"responde","nombre":"El modelo del capítulo 12"}],"seguro":true,
"preguntas":["¿Cuál es el plural de «camino»?","Dime el plural de «camino».","Pon «camino» en plural.","¿«Camino», en plural?"],
"titulo":"La misma pregunta, dicha de otra manera","etiqueta":"3 · Las palabras importan","idea":"Son cuatro maneras de pedir lo mismo. Solo practicó con la primera.",
"nota":"Prueba las cuatro y mira la seguridad.",
"despues":"Tú has entendido las cuatro. **Él solo ha practicado con la primera.**"}
```

Con 162 palabras que no había practicado:

| Se lo pides así | Acierta |
|---|---|
| ¿Cuál es el plural de «reverencia»? | **99 %** |
| Plural de «reverencia» | 94 % |
| Dime el plural de «reverencia». | 84 % |
| ¿Cómo se dice más de un «reverencia»? | 3 % |
| Pon «reverencia» en plural. | **0 %** |
| ¿«reverencia», en plural? | **0 %** |

Se ha agarrado a dos palabras: «plural de». Si están, funciona. Si no, contesta «Mucho gusto». Sabe hacer plurales, y **no sabe que se los estás pidiendo**. Ni con tres ejemplos delante pasa del 4 %.

Los grandes han visto pedir las cosas de millones de maneras, y ya no hay que hablarles en clave. Pero queda un resto: preguntar «¿verdad que…?» no es lo mismo que preguntar «¿es verdad que…?». En la primera ya le has dicho qué quieres oír. En el [capítulo 13](13-preferir.md) viste por qué te da la razón.

### 4 · Que piense antes de hablar

En el [capítulo 11](11-elegir.md) vimos que elige una ficha y no puede borrarla. Si le pides solo el resultado, tiene que decirlo **antes** de haber hecho la cuenta.

De ahí salió un consejo muy repetido: «Piensa paso a paso». Con él, escribe primero los pasos, los pasos entran en la ventana, y el resultado sale de ellos.

Funcionaba, y mucho, en los modelos de 2022: en un examen de problemas de cuentas se pasó [del 18 % al 79 %](https://arxiv.org/abs/2205.11916) solo con eso. Hoy la mayoría de los asistentes **ya lo hacen solos**. Un grupo de la escuela de negocios de Wharton [lo midió en 2025](https://arxiv.org/abs/2506.07142): en los que ya razonan, pedirlo casi no cambia nada, y tarda más. En los demás ayuda un poco de media, y a veces estropea una que iba bien.

:::{note} Con fecha: 25 de diciembre de 2026
Los trucos caducan. Lo que no caduca es decir **para quién, qué, con qué, un ejemplo y cómo se comprueba**. Eso le hace falta a un modelo, a un becario y a un pintor.
:::

### 5 · Pedir es una conversación

Nadie acierta a la primera siempre. El que saca partido no es el que escribe la petición perfecta. Es el que **mira lo que le ha dado y dice qué cambia**.

- **«Está mal»** no descarta casi nada. **«El segundo párrafo repite el primero: quítalo»**, sí.
- **Si se atasca, empieza de nuevo.** Todo lo que ha salido mal sigue en la ventana, y él lo relee en cada turno ([capítulo 14](14-contexto.md)). Coge lo que has aprendido, escribe una petición mejor y abre otra conversación.
- **Que pregunte él.** «Antes de empezar, hazme las tres preguntas que más cambiarían el resultado». Te enseña lo que no habías pensado.
- **Pide varias.** Tres versiones distintas y eliges tú. Reconocer lo que quieres es más fácil que describirlo.

::::{div}
:class: afondo
### 6 · Cuánto vale un detalle

En el capítulo 10 medimos en **bits**: cuántas veces hay que partir por la mitad. Sirve también aquí.

Si las 384 hojas fueran igual de probables, dar con la tuya son $\log_2 384 = 8{,}58$ bits. Decir el curso, que tiene cuatro opciones, da 2. Decir «con soluciones» da 1. Y todos suman:

```{math}
\underbrace{2}_{\text{tema}} + \underbrace{2}_{\text{curso}} + \underbrace{1{,}58}_{\text{cuántos}} + \underbrace{2}_{\text{tipo}} + \underbrace{1}_{\text{soluciones}} = 8{,}58
```

Pero no son igual de probables. Decir algo que él ya iba a poner **no da nada**. «Escríbelo en español», si le hablas en español, son casi cero bits. «Sin introducción» puede ser el detalle más valioso de toda la petición, porque es lo que él **no** iba a hacer.

La regla sale sola: **gasta las palabras en lo raro**.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | La peluquería | La hoja de ejercicios | Tu próxima petición |
|---|---|---|---|
| Cuántas cumplen | Todos los cortes | 384 | Muchísimas |
| Qué descarta | La foto | El curso, el tipo… | Para quién, con qué, un ejemplo |
| Quién decide lo demás | El peluquero | Lo corriente | Lo corriente |
:::

## Conexiones

- En **programación**, una petición es una especificación. Y «cómo sabrás que está bien» son las pruebas: conviene escribirlas antes.
- En **clase**, un enunciado ambiguo también tiene muchas respuestas correctas. El alumno contesta a la más corriente, que no siempre es la que tú pensabas.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/especificacion","texto":"Decir qué tiene que hacer un programa antes de escribirlo."},
{"libro":"sql","ruta":"/capitulos/where","texto":"Cada condición descarta filas. Pedir es filtrar."},
{"libro":"git","ruta":"/capitulos/issues","texto":"Una petición a otra persona, con lo que hay y lo que se espera."}
]}
```

## La grieta

Pides mejor. Has dicho para quién, qué y cómo.

Pero le preguntas a qué hora es el examen de tu hija, o qué dice el convenio de tu empresa. Y eso no lo ha leído nunca. Puede inventárselo, y muy bien, como en el [capítulo 15](15-inventar.md).

¿Y si le das tú el papel?

## Ejercicios

1. **Cuántas quedan.** De las 384 hojas, ¿cuántas quedan si dices el tipo y que lleve soluciones? ¿Y si dices todo menos el tema?

2. **Qué falta.** Di qué dato importante falta en cada petición y qué va a poner él en su lugar:
   - a) «Escribe un discurso para la boda de mi hermano».
   - b) «Traduce esto».
   - c) «Hazme un plan para aprobar Física».
   - d) «Resume este informe».

3. **De adjetivo a descarte.** Cambia cada adjetivo por algo que se pueda comprobar: «breve», «sencillo», «profesional», «original».

4. **Lo que sobra.** ¿Qué parte de esta petición no descarta casi nada? «Eres un experto mundial en nutrición. Por favor, actúa con la máxima calidad. Dame cinco cenas sin horno para una persona que no come carne. Es muy importante para mí».

5. **Empujar.** Reescribe para que no le digas qué quieres oír: «¿Verdad que es mejor alquilar que comprar?».

6. **¿Verdadero o falso?**
   - a) Cuanto más larga es la petición, mejor.
   - b) Lo que no dices se queda sin decidir.
   - c) Un ejemplo descarta por varios sitios a la vez.
   - d) Si la conversación se ha torcido, lo mejor es seguir insistiendo en ella.

::::{div}
:class: afondo
7. **Bits.** Un detalle deja la décima parte de las respuestas posibles. ¿Cuántos bits vale? ¿Y uno que deja 9 de cada 10?

8. **No son iguales.** El asistente pone diez ejercicios el 90 % de las veces. ¿Cuántos bits le das diciendo «diez»? ¿Y diciendo «tres», si solo lo haría una vez de cada cien?
::::

## Solucionario

1. El tipo deja una de cada cuatro y las soluciones, una de cada dos: 384 / 8 = **48**. Todo menos el tema deja **4**, una por tema.
2. a) Cómo es tu hermano, y una anécdota: pondrá una boda cualquiera. b) **A qué idioma y para quién**: pondrá el tuyo o inglés, en tono neutro. c) Qué sabes, cuándo es el examen y cuántas horas tienes: pondrá cuatro semanas de alguien que empieza. d) **Para qué lo quieres**: resumirá todo por igual.
3. Es abierta. Por ejemplo: «menos de 100 palabras»; «que lo entienda alguien de 12 años, sin ninguna palabra técnica»; «sin exclamaciones ni emojis, de usted»; «que no aparezca ninguna de estas tres ideas: …».
4. **La primera, la segunda y la última.** Lo que descarta es «cinco», «cenas», «sin horno», «una persona» y «no come carne».
5. «¿En qué casos sale mejor alquilar y en cuáles comprar? Dime qué datos míos te harían falta para decirlo».
6. a) **Falso.** Cuenta lo que descarta, no lo que ocupa. b) **Falso.** Lo decide él. c) **Verdadero.** d) **Falso.** Lo que ha salido mal sigue en la ventana.

::::{div}
:class: afondo
7. $\log_2 10 = $ **3,32 bits**. El otro, $\log_2(10/9) = $ **0,15**.
8. «Diez»: $\log_2(1/0{,}9) = $ **0,15 bits**. «Tres»: $\log_2 100 = $ **6,64**. Lo raro vale cuarenta veces más.
::::
