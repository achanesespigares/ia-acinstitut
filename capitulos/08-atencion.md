---
title: "Atención: a quién mirar"
subtitle: ¿En qué se fija para decidir?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Preguntas en clase: «¿Quién tiene un compás?».

Lo oyen veintiocho. Dos levantan la mano. Otro la levanta a medias: tiene uno, pero en casa.

No has mirado mochila por mochila. Has hecho **una pregunta**, cada cual la ha comparado con lo que lleva, y te acercas a los que han levantado la mano.

## La pregunta

El modelo va por aquí: «Las doncella…». ¿Pone una `s`?

Depende de una letra que está nueve puestos más atrás, la `s` de «Las». Las de en medio no ayudan.

¿Cómo sabe que tiene que mirar justo ahí, si en cada frase estará en un sitio distinto?

## La idea

| En clase | En el modelo |
|---|---|
| «¿Quién tiene un compás?» | La **pregunta** de la letra que está leyendo |
| Lo que cada uno sabe que lleva | La **etiqueta** de cada letra anterior |
| Levantar la mano, del todo o a medias | Cuánta **atención** se lleva cada una |
| El compás | Lo que **da** cada una |

Las tres cosas, pregunta, etiqueta y lo que da, son filas de números. Y las tres se aprenden.

## Construcción

### 1 · Contar no basta

Hay una manera sin preguntas: mirar siempre las últimas letras y recordar qué vino después las otras veces. Lo hemos hecho con el *Quijote*, y medido con la parte apartada:

| Se fija en las últimas… | Esa combinación ya había salido | Apuesta por la correcta |
|---|---|---|
| 1 | 100 % | 10 % |
| 3 | 99,8 % | 21 % |
| **5** | 97 % | **27 %** |
| 7 | 85 % | 25 % |
| 10 | 53 % | 21 % |

:::{tip} Predice
Al mirar más letras, ¿por qué empieza a ir **peor**?
:::

Porque diez letras seguidas forman combinaciones que casi nunca se repiten. La mitad de las veces no hay nada que recordar.

Mirar lejos a base de memoria no funciona. Hace falta **elegir dónde mirar**.

### 2 · Una cuenta que se puede hacer a mano

Volvemos a la palabra del capítulo anterior, `vino`. En la tabla tiene una sola fila, a medio camino entre la bebida y venir. Que lo decidan las de al lado.

:::{tip} Predice
«Sancho bebió vino». ¿A cuál de las tres debería hacer caso `vino`? ¿Y en «Ayer Sancho vino»?
:::

```{anywidget} ../widgets/mirada.mjs
{"frases":[["Sancho","bebió","vino"],["Ayer","Sancho","vino"]],"palabras":{"Sancho":{"etiqueta":[1,0],"da":[0,0]},"bebió":{"etiqueta":[0,1],"da":[4,0]},"Ayer":{"etiqueta":[0,1],"da":[0,4]},"vino":{"etiqueta":[1,0],"da":[2,2]}},"pregunta":[0,3],"ejes":["Beber","Moverse"],"lee":["una bebida","alguien que llega"],"titulo":"La misma palabra, dos finales","etiqueta":"2 · A mano","idea":"Los números están puestos por nosotros, para que salga a mano. Pulsa «Paso» y compruébalos.",
"nota":"La primera casilla de la etiqueta quiere decir «soy un nombre». La segunda, «soy una pista». `vino` pregunta (0; 3): **busco pistas**."}
```

Son tres cuentas: **comparar**, **repartir** el 100 % y **llevarse la mezcla**. No hay más.

### 3 · Una cabeza de verdad

Ahora, sin números puestos por nadie. Nuestro modelo tiene 24 mecanismos como ese, y a cada uno se le llama **cabeza**. Esta es la sexta del cuarto bloque.

:::{tip} Predice
Está leyendo la última `a` de «Las doncella». Pulsa «Predicción» y toca la letra a la que crees que mirará.
:::

```{anywidget} ../widgets/atencion.mjs
{"vistas":[{"nombre":"Las doncella","texto":"Las doncella","cabeza":"4.6","nota":"El **80 %** de su atención va a la `s` de «Las». Nadie le ha explicado qué es un plural."},{"nombre":"La doncella","texto":"La doncella","cabeza":"4.6","nota":"Mira el mismo sitio, justo detrás de «La». Pero ahí no hay una `s`: hay un **espacio**."},{"nombre":"Las dos hermosas…","texto":"Las dos hermosas y discretas doncella","cabeza":"4.6","nota":"Hay más pistas, y se reparte: la `s` de «discretas», la de «hermosas» y la de «Las»."}],"titulo":"¿Lleva s?","etiqueta":"3 · Cabeza 4.6","idea":"El modelo está leyendo aquí. Cuanto más oscura una letra, más la mira."}
```

Y se nota en lo que contesta. Esta es la probabilidad que le da a la `s`:

| Va por… | `s` |
|---|---|
| Las doncella | **98 %** |
| La doncella | 1 % |
| Las dos hermosas y discretas doncella | **99 %** |
| La muy hermosa y discreta doncella | 4 % |

En la tercera hay treinta y siete letras. Un modelo que solo recordara las cinco últimas vería `cella`, y no tendría ni idea.

### 4 · Veinticuatro cabezas

Cada una hace su pregunta. A algunas se les entiende el oficio:

```{anywidget} ../widgets/atencion.mjs
{"vistas":[{"nombre":"La de antes","texto":"Sancho Panza miró a su amo","cabeza":"1.6","nota":"Mira siempre **la letra anterior**, con el 100 %. Toca otras y compruébalo."},{"nombre":"Dos antes","texto":"Sancho Panza miró a su amo","cabeza":"1.3","nota":"La misma idea, un puesto más atrás. La 1.2 hace lo mismo con tres."},{"nombre":"El último espacio","texto":"En un lugar de la Mancha","cabeza":"3.6","nota":"Busca **espacios**: dónde ha empezado esta palabra."},{"nombre":"Cómo empieza","texto":"Sancho Panza miró a su amo y le dijo que","cabeza":"3.3","nota":"Mira a la **primera letra** de la palabra. Aquí, la `q`."},{"nombre":"Las iguales","texto":"En un lugar de la Mancha, de cuyo nombre","cabeza":"1.5","nota":"Se fija en **otras letras como ella**. Desde la `e`, las demás `e`."}],"rejilla":true,"principio":true,"titulo":"Las 24, una a una","etiqueta":"4 · Todas","idea":"Empieza por las cinco que tienen nombre. Después elige otras en la cuadrícula, y escribe tu frase."}
```

Los nombres se los hemos puesto nosotros **después**, mirando. Al empezar, las 24 repartían casi por igual. Se han especializado porque así se equivocaban menos, y en el capítulo 10 verás el momento.

Con la mayoría no hay manera de ponerles nombre. Reparten la atención de una forma que ayuda, pero que no sabemos contar con palabras.

### 5 · Apagarlas

Que una cabeza mire a un sitio no demuestra que sirva. Eso se prueba **quitándola**.

```{anywidget} ../widgets/atencion.mjs
{"vistas":[{"nombre":"Las doncella","texto":"Las doncella","cabeza":"1.6","nota":"Sin tocar nada, la `s` tiene el 98 %. Apaga la 1.6, la que mira a la letra de antes."}],"rejilla":true,"apagar":true,"principio":true,"titulo":"¿Y sin ella?","etiqueta":"5 · Apagar","idea":"Elige una cabeza y apágala. Mira qué le pasa a la siguiente letra. Puedes apagar varias."}
```

Hemos repetido la prueba con 15.360 letras que no había leído. Con todas encendidas, de media apuesta un **31 %** por la letra correcta.

| Apagamos | Se queda en |
|---|---|
| La 1.6, la letra de antes | **10 %** |
| La 1.3, dos antes | 18 % |
| La 1.2, tres antes | 28 % |
| La 3.6, el último espacio | 30 % |
| La 4.6, la del plural | 31 % |

La que mira a la letra de antes sostiene media casa. En cambio, **la del plural apenas se nota**: su trabajo hace falta pocas veces, y otras lo cubren en parte. Sin ella, la `s` de «Las doncella» todavía saca un 87 %.

### 6 · Lo que la atención no es

Se dice a menudo que con la atención el modelo «entiende» la frase. Prueba esta en el visualizador de arriba:

> La princesa, que venía de muy lejos, estaba muy cansad

Dice `o`, con el 72 %. Si en vez de una princesa viene un caballero, también, y casi con el mismo número. La `a` de «princesa» está ahí, a la vista. **Puede mirarla, y no la usa.**

Con los plurales le salía a cuenta aprenderlo: hay miles. Con esto, a un modelo tan pequeño, no le ha llegado. Los grandes lo hacen sin problema.

La atención es la posibilidad de mirar. Qué mirar, y qué hacer con ello, hay que aprenderlo.

### 7 · Probarlo en tu ordenador

La cuenta del apartado 2, entera:

```{literalinclude} ../programas/08-atencion.py
:language: python
```

```text
[0.045, 0.909, 0.045]
[3.73, 0.09]
```

Cambia la `pregunta` por `(3, 0)`, «busco nombres», y mira a quién hace caso ahora.

::::{div}
:class: afondo
### 8 · La fórmula

Se juntan las preguntas en una tabla $Q$, las etiquetas en otra, $K$, y lo que dan en $V$ (de *query*, *key* y *value*):

```{math}
\text{atención}(Q, K, V) = \operatorname{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d}}\right) V
```

Es lo del apartado 2 para todas las letras a la vez, con un detalle nuevo: dividir por $\sqrt{d}$, donde $d$ es lo largas que son las preguntas. En nuestro modelo, 32.

¿Para qué? Al sumar 32 productos salen notas grandes. Y con notas grandes la exponencial se lo da casi todo a una, y las demás dejan de aprender. Dividir por $\sqrt{32} \approx 5{,}7$ las devuelve a un tamaño razonable.

### 9 · Solo hacia atrás

Cada letra mira a las de antes y a sí misma, **nunca a las de después**. Si pudiera verlas, no habría nada que adivinar.

Tiene un premio. De un trozo de 256 letras salen 256 adivinanzas, una por posición, y se corrigen todas de una vez.

Y tiene un precio. La última mira a 256, la penúltima a 255… En total, 256 × 257 / 2 = 32.896 comparaciones por cabeza. Con el doble de letras, **cuatro veces más**. Con un millón de fichas, medio billón. Por eso leer textos muy largos es caro, y por eso hay tanta gente buscando atajos.
::::

## Conexiones

- En **matemáticas**, el resultado es una **media ponderada**: los pesos son positivos y suman 1. Como una nota final con el 60 % de exámenes y el 40 % de trabajos, pero con los porcentajes decididos en cada caso.
- En una **base de datos**, buscas por una clave exacta y sale una fila. Aquí se busca por parecido y salen todas, cada una en su proporción.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"sql","ruta":"/capitulos/join","texto":"Buscar en otra tabla la fila que encaja con la tuya."},
{"libro":"julia","ruta":"/capitulos/matrices","texto":"Multiplicar tablas: comparar todas con todas de una vez."}
]}
```

## La grieta

Una cabeza trae cosas de otro sitio. Pero solo **mezcla**: no decide nada con ellas.

Y hay algo más raro. La que mira «a la letra de antes» acierta siempre. ¿Cómo sabe cuál es la de antes? En la cuenta no aparecía el orden por ninguna parte.

Faltan piezas. El capítulo 9 las pone todas juntas.

## Ejercicios

1. **Repartir.** Una pregunta saca estas notas con tres palabras: 0, 0 y 2. ¿Qué parte se lleva cada una? ($e^2 \approx 7{,}39$)

2. **La mezcla.** Con esas partes, lo que da cada palabra es 10, 20 y 100. ¿Qué número se lleva la que pregunta?

3. **¿Dónde miraría?** Di a qué letra o palabra anterior convendría mirar para acertar lo que sigue:
   - a) «Los tres hermanos de mi vecina, que viven en Lugo, viene_»
   - b) «—¿Cómo te llamas_»
   - c) «El profesor explicó la elipse. Al día siguiente, el profeso_»

4. **La cuenta de la clase.** ¿Por qué con 7 letras la tabla del apartado 1 da 25 % y con 5 da 27 %? ¿Qué haría falta para que con 7 fuera mejor?

5. **Detective.** En el visualizador del apartado 4, escribe `Sancho Sancho San`. Desde la última `n`, busca una cabeza del bloque 1 que mire a las otras `n`, y una del bloque 3 o del 4 que mire a las `S`. ¿Para qué podría servir cada una?

6. **¿Verdadero o falso?**
   - a) Los porcentajes de una cabeza suman siempre 100 %.
   - b) Una letra puede mirar a las que vienen después.
   - c) Si una cabeza mira mucho a un sitio, quitarla empeora mucho el modelo.
   - d) Las cabezas se reparten el trabajo antes de empezar a entrenar.

::::{div}
:class: afondo
7. **El doble.** Un modelo mira 1.000 fichas. ¿Cuántas comparaciones hace cada cabeza? ¿Y con 10.000? ¿Por cuánto se ha multiplicado?

8. **Sin dividir.** Dos notas valen 8 y 4. ¿Qué parte se lleva la primera? ¿Y si antes divides las dos por 4? ($e^4 \approx 54{,}6$; $e \approx 2{,}72$)
::::

## Solucionario

1. Las exponenciales son 1, 1 y 7,39, que suman 9,39. Quedan en **11 %**, **11 %** y **79 %**.
2. 0,106 × 10 + 0,106 × 20 + 0,787 × 100 ≈ **82**. Se parece a lo que da la tercera, que es la que manda.
3. a) A «hermanos», o a «tres»: el verbo va en plural, `vienen`. «Vecina» despista. b) Al `¿` del principio: falta cerrar con `?`. c) A «profesor», que ya salió: la `r`.
4. Con 7 hay más pistas, pero un 15 % de las veces la combinación no había salido nunca, y muchas otras solo una o dos. Haría falta **mucho más texto**.
5. La **1.4** mira a las tres `n`: puede servir para encontrar otras veces que ha salido lo mismo. La **3.3** y la **4.1** miran a las `S`: por dónde empieza esta palabra y las que empiezan igual. Son suposiciones; para comprobarlas habría que apagarlas.
6. a) **Verdadero.** Es un reparto. b) **Falso.** Solo a las de antes y a sí misma. c) **Falso.** La del plural mira con el 80 % y casi no se nota si falta. d) **Falso.** Empiezan todas repartiendo casi por igual.

::::{div}
:class: afondo
7. 1.000 × 1.001 / 2 = **500.500**. Con 10.000, **50.005.000**. Por diez el texto, por **cien** el trabajo.
8. La diferencia es 4, así que 54,6 / 55,6 = **98 %**. Divididas, quedan 2 y 1, con diferencia 1: 2,72 / 3,72 = **73 %**. La segunda sigue contando.
::::
