---
title: Entrenarlo con el Quijote
subtitle: ¿Cuánto hay que leer para escribir así?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Coge un libro, el que tengas más cerca. Ábrelo por cualquier página, pon el dedo a mitad de una línea y tapa lo que sigue.

¿Qué letra viene ahora? Di una. Corre el dedo y mira.

Ya tienes delante la siguiente pregunta. Y la otra. En una página hay unas dos mil, y todas llevan la respuesta debajo del dedo.

## La pregunta

El modelo del capítulo 9 tiene todas las piezas en su sitio y no sabe nada. Sus 1.857.867 números están puestos al azar.

Nadie le va a explicar qué es una vocal, ni dónde acaba una palabra, ni quién es Sancho. Solo le vamos a dejar **jugar a ese juego**. ¿Bastará?

## La idea

| El juego del dedo | El entrenamiento |
|---|---|
| Una línea cualquiera del libro | Un trozo de 256 letras, elegido al azar |
| Lo que hay debajo del dedo | La letra correcta |
| Decir una letra | Repartir el 100 % entre las 75 |
| Llevarse una sorpresa, grande o pequeña | El **error** |
| Hacerlo un poco mejor la próxima vez | Un **paso** cuesta abajo |

Es lo mismo del capítulo 2: medir el error, notar la cuesta y dar un paso. Lo nuevo es **de dónde salen las respuestas**.

## Construcción

### 1 · Juega tú

Estas líneas son del final del *Quijote*, y el modelo no las ha leído. Ve lo mismo que tú: lo que hay a la izquierda del dedo.

:::{tip} Predice
Te quedan veinte letras por delante. ¿Cuántas acertarás? ¿Y el modelo?
:::

```{anywidget} ../widgets/dedo.mjs
{"lineas":[["una de las señales por donde conjeturaron se moría ","fue el haber vuelto "],["Yo tengo juicio ya, ","libre y claro, sin l"],["Para mí sola ","nació don Quijote, y"]],"titulo":"El juego del dedo","etiqueta":"1 · Tú y el modelo","idea":"Toca la letra que crees que viene. Las tildes y las mayúsculas no cuentan.",
"nota":"El dedo tapa una letra. Puedes fijarte en todo lo que ya se ve."}
```

Fíjate en **cuándo** fallas. Al empezar una palabra casi todo vale. Con tres o cuatro letras ya la tienes. Al modelo le pasa igual.

En los capítulos 3 y 4, alguien había puesto antes las respuestas: esto es un papúa, esto es un 7. Aquí no hace falta nadie. **El texto trae las respuestas puestas.** Por eso sirve cualquier libro, cualquier carta y cualquier página. Se llama **aprendizaje autosupervisado**.

Y un trozo da para mucho. En 256 letras hay 256 preguntas: qué viene después de la primera, después de las dos primeras… En cada paso le damos dieciséis trozos:

> 16 × 256 = **4.096 preguntas** en cada paso. En 5.000 pasos, **veinte millones**.

Para aprender tenía 1.984.502 letras. Es como si hubiera leído el libro unas **diez veces**, a saltos.

### 2 · Cuánta sorpresa

¿Cómo se le pone nota? Mirando **solo** cuánto había apostado por la letra correcta.

| Apostó por la correcta | Error |
|---|---|
| 100 % | 0 |
| 90 % | 0,11 |
| 50 % | 0,69 |
| 30 % | **1,20** |
| 10 % | 2,30 |
| 1,3 %, a ciegas entre 75 | **4,32** |
| 0,1 % | 6,91 |

Si estaba seguro y acierta, casi nada. Si estaba seguro de otra cosa, muchísimo. Es la entropía cruzada del capítulo 3, el logaritmo con el signo cambiado.

:::{tip} Predice
Antes del primer paso, con los números al azar, ¿cuánto error tendrá, más o menos?
:::

4,36. Casi lo mismo que apostar a ciegas. Es una buena comprobación antes de gastar media hora: si sale otra cosa, algo está mal montado.

### 3 · Verlo aprender

Hemos parado el entrenamiento en trece momentos. En todos le damos el mismo principio y el mismo azar para la rifa. Lo único que cambia es cuánto ha jugado.

:::{tip} Predice
¿Qué aprenderá antes: a separar palabras, a escribir palabras que existen o a hacer frases con sentido?
:::

```{anywidget} ../widgets/etapas.mjs
{"modo":"texto","titulo":"El mismo modelo, trece veces","etiqueta":"3 · De verdad","idea":"Mueve el mando o pulsa «Entrenar». Lee lo que escribe en cada parada.",
"nota":"Paso 0. Todos los números están al azar, y lo que escribe también.",
"dice":{"0": "Ruido. Las 75 letras salen más o menos por igual.", "100": "Ya hay espacios, y vocales entre las consonantes. Las palabras que existen son casi todas muy cortas: `de`, `con`, `los`.", "300": "Doscientos pasos más, y casi lo único nuevo es algún guion de diálogo. **Se ha atascado.** En el apartado siguiente verás por qué.", "500": "Se ha soltado. La mitad de las palabras ya existe.", "1000": "Más de tres de cada cuatro. Salen «Sancho» y «don Quijote».", "1500": "Cinco de cada seis. Lo que no pegan son unas con otras.", "2000": "Empieza a haber trozos que se dejan leer.", "2500": "Nueve de cada diez existen. Las que se inventa suenan a castellano.", "3000": "Se inventa hasta los nombres: «Arcel» en un texto, «Carcelia» en otro.", "3500": "Frases largas, con sus comas en su sitio.", "4000": "Cada vez cambia menos.", "4500": "Mejora, pero hay que fijarse.", "5000": "Suena a Cervantes. Ahora intenta contar qué ha pasado en esa frase."}}
```

| Paso | Palabras que existen | Lo que se ve |
|---|---|---|
| 0 | 12 % | Ruido |
| 100 | 37 % | Espacios, y vocales entre consonantes |
| 1.000 | 78 % | Palabras y nombres propios |
| 3.000 | 92 % | Trozos que se dejan leer |
| 5.000 | 96 % | Suena a Cervantes |

Ni al principio es cero, porque una `a` suelta ya es una palabra.

Nadie le ha dado ese orden. Sale solo, porque lo primero que se aprende es **lo que más rebaja el error**. Acertar los espacios sirve en todas las líneas; saber cerrar una exclamación, en muy pocas.

Lo último, que lo que dice tenga sentido, no llega. Suena a Cervantes y no cuenta nada.

### 4 · El atasco

Vuelve a los pasos 100 y 300. El error se queda parado en 2,24. En el capítulo 8, quien se fijaba en **una sola letra** apostaba un 10 % por la correcta, y eso es un error de 2,26. Es casi el mismo sitio.

:::{tip} Predice
Tiene 24 cabezas para mirar atrás. En el paso 300, ¿las estará usando?
:::

```{anywidget} ../widgets/etapas.mjs
{"modo":"mira","titulo":"Cuándo aprende a mirar atrás","etiqueta":"4 · El atasco","idea":"Son las tres cabezas del capítulo 8 que miran a una, dos y tres letras atrás. Pulsa «Entrenar».",
"nota":"Paso 0. Las cabezas están, pero reparten su atención por igual entre todo lo que hay detrás.",
"dice":{"100":"El error ha bajado de golpe, y las cabezas siguen sin mirar a ningún sitio. Le basta con la letra que está leyendo.","300":"**Parado.** Con una sola letra no se puede mejorar más.","500":"Algo se mueve: la primera ya le hace un poco de caso a la letra de antes.","1000":"**Lo ha descubierto.** La primera pone el 98 % de su atención en la letra anterior, y el error se ha desplomado.","1500":"Ahora, dos atrás. Y la tercera va detrás.","2000":"Dos atrás, resuelto. Tres atrás, al 70 %. Acabará en el 90 %."}}
```

No las usaba. Repartían la atención por igual, que es casi como no mirar.

| Paso | Error | A la de antes | A dos atrás | A tres atrás |
|---|---|---|---|---|
| 300 | 2,24 | 1 % | 1 % | 1 % |
| 500 | 2,07 | 15 % | 3 % | 2 % |
| 1.000 | 1,61 | **98 %** | 55 % | 11 % |
| 1.500 | 1,45 | 99 % | **90 %** | 48 % |
| 5.000 | 1,20 | 100 % | 100 % | **90 %** |

Primero ha exprimido lo fácil. Cuando con una letra ya no se podía más, lo que más rebajaba el error era mirar a la de antes. Después, a dos. Después, a tres.

**Nadie ha programado eso.** En el capítulo 8 viste esas cabezas ya hechas. Aquí las has visto nacer.

### 5 · Arrancar, correr y frenar

En el capítulo 2, el largo del paso era siempre el mismo. Aquí cambia:

| Pasos | El ritmo |
|---|---|
| Del 1 al 200 | Crece poco a poco, desde casi nada |
| A partir del 200 | El máximo, y baja despacio |
| Los últimos | Unas treinta veces más corto que el máximo |

Es como aparcar. Al final no quieres avanzar mucho, sino quedarte en el sitio.

Es la receta habitual, y la hemos usado sin inventar nada. No hemos probado todas las demás.

### 6 · ¿Y si es más grande?

Hemos repetido el entrenamiento con el mismo libro, los mismos pasos y las mismas piezas. Solo cambia el **ancho**: cuántos números lleva cada letra.

:::{tip} Predice
Si tiene cuatro veces más números, ¿se equivocará cuatro veces menos?
:::

| Ancho | Números en total | Apuesta por la correcta |
|---|---|---|
| 24 | 38.763 | 15 % |
| 48 | 132.747 | 20 % |
| 96 | 486.603 | 25 % |
| **192, el nuestro** | 1.857.867 | **30 %** |

Ni cuatro veces menos ni nada parecido. Cada vez que lo hacemos casi cuatro veces mayor, gana **unos cinco puntos**. Para ganar los siguientes cinco habría que volver a multiplicar.

También tarda más en arrancar cuanto más pequeño es. En el paso 1.000, el de 24 seguía metido en el atasco del apartado 4.

Con modelos mucho mayores se han hecho tablas como esta. Se llaman **leyes de escala**, y sirven para calcular si merece la pena el siguiente antes de pagarlo. La nuestra tiene cuatro filas y un solo libro: no dice cuándo se acaba la mejora, y con el mismo texto tiene que acabarse.

### 7 · ¿Y no bastaba con contar?

Es una pregunta justa. En el capítulo 8, recordar qué venía detrás de cada cinco letras llegaba al 27 %. Todo esto, al 30 %.

Así sigue cada uno «Sancho miró a su amo y». Es lo primero que ha salido, sin elegir:

> **Contando:** razones y de la quien en su amo le salimos bendición, y así, no ha de verme envían acomodóse la formado en la manera

> **Entrenado:** el viejo que vinió a la más de la más que aquel caballero no se la principal barbero; mas cuanto le haya le visto

De las palabras que escribe el que cuenta, existen el 97 %. De las del modelo, el 96 %. A simple vista, **empatan**.

¿Para qué tanto trabajo, entonces? Porque contar **tiene techo**. Con seis letras ya iba peor que con cinco, y con diez, mucho peor: la mitad de las combinaciones no habían salido nunca. Con más libros podría mirar algo más lejos, pero las combinaciones crecen mucho más deprisa que las bibliotecas.

Vuelve a la tabla del apartado 6. Los tres pequeños **pierden** contra quien cuenta: 15, 20 y 25 %, frente al 27 %. Hace falta cierto tamaño para ganarle. Pero cada vez que el modelo ha crecido, ha mejorado.

Con un libro, la diferencia son tres puntos. Lo que lo hace distinto es que, con más texto, **se puede seguir**.

### 8 · Lo que cuesta

El nuestro ha tardado **treinta y cinco minutos**, en un ordenador con dos núcleos y sin tarjeta gráfica.

| | El nuestro | GPT-3 (2020) |
|---|---|---|
| Números que mueve | 1,9 millones | 175.000 millones |
| Lo que lee al entrenar | 20 millones de letras | 300.000 millones de fichas |

Cada pregunta cuesta más cuanto más grande es el modelo, y encima hay que hacerle más. Las dos cosas **se multiplican**. Por eso entrenar uno grande desde cero está al alcance de pocas empresas, y uno pequeño, al tuyo.

### 9 · El tuyo

Está todo en el [repositorio del libro](https://github.com/achanesespigares/ia-acinstitut). Con Python instalado, son cuatro órdenes:

```bash
git clone https://github.com/achanesespigares/ia-acinstitut
cd ia-acinstitut
pip install torch numpy
python3 modelo/entrena.py 1000 mi_texto.txt
```

`mi_texto.txt` es el tuyo: un libro libre de derechos, tus apuntes de los últimos años. Que sea largo. Con uno corto se lo aprenderá de memoria, como en el capítulo 5.

Y para que escriba:

```bash
python3 modelo/escribe.py "Hoy" 0.8 modelo/mi_texto.pt
```

El 0.8 es la temperatura, y es cosa del capítulo que viene.

:::{note} Si el texto no es solo tuyo
Todo ocurre en tu ordenador, y el texto no sale de ahí. Pero un modelo pequeño **repite lo que ha leído**. Si le das tus conversaciones, no compartas el modelo: dentro van también las palabras de los demás.
:::

::::{div}
:class: afondo
### 10 · Hacia dónde empuja

¿Qué hace un paso con las 75 notas? La cuesta de cada una es una resta, la misma del capítulo 3:

$$
\text{cuesta}_i = p_i - y_i
$$

$p_i$ es lo que ha apostado por esa letra. $y_i$ vale 1 en la correcta y 0 en las demás.

Con tres letras, `a` 50 %, `e` 30 % y `o` 20 %, y era la `e`:

| | Apostó | Tocaba | Cuesta | Así que… |
|---|---|---|---|---|
| `a` | 0,5 | 0 | **+0,5** | baja |
| `e` | 0,3 | 1 | **−0,7** | sube |
| `o` | 0,2 | 0 | **+0,2** | baja, menos |

Suman cero: lo que gana una lo pierden las otras, cada una según lo que se había llevado. De ahí hacia atrás, por los cuatro bloques y hasta la fila de cada letra, lo reparte la regla de la cadena del capítulo 4.

### 11 · Jugar mucho es aprender a contar

Aquí está el entrenamiento más pequeño posible. No hay atención ni bloques: solo una tabla, con una fila de notas para cada letra que acaba de leer. Juega al dedo y resta.

```{literalinclude} ../programas/10-dedo.py
:language: python
```

```text
0 3.5
1000 2.16
2000 2.16
3000 2.16
u tras la q: 99.9% jugando, 99.9% contando
contando: 2.16
```

En ningún sitio pone que cuente parejas. Y acaba en el mismo número que quien las cuenta todas, **porque no hay nada mejor** que se pueda hacer mirando una sola letra. Es el atasco del apartado 4, y esta tabla no saldrá nunca de él: no tiene con qué mirar atrás.

(Los números no son los del capítulo 8 porque aquí solo hay letras y espacios, sin signos ni mayúsculas.)

### 12 · ¿Cuánto se puede bajar?

El error se puede decir en **bits**, dividiendo por $\ln 2$. El nuestro, 1,20, son 1,74 bits por letra.

En 1951, Claude Shannon hizo este mismo juego con personas y textos en inglés, dejándoles ver cien letras. Calculó que la incertidumbre estaba **entre 0,6 y 1,3 bits por letra**. No se puede comparar directamente: él usaba 27 símbolos, sin mayúsculas ni signos, y otro idioma. Pero dice algo importante. **El cero no existe.** Aunque supieras castellano a la perfección, no sabrías qué va a escribir Cervantes.
::::

## Conexiones

- En **matemáticas**, el error es un logaritmo porque las apuestas de letras seguidas se multiplican, y el logaritmo convierte ese producto en una suma.
- En **informática**, adivinar bien es lo mismo que comprimir: lo que se puede adivinar no hace falta guardarlo.
- Al estudiar un **idioma**, los ejercicios de rellenar huecos son este juego.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/diccionarios","texto":"Contar cuántas veces sale cada cosa."},
{"libro":"git","ruta":"/capitulos/viajar","texto":"Qué hace el git clone del apartado 9."}
]}
```

## La grieta

Ya sabe. Le das «Sancho miró a su amo y», y te devuelve una lista: la `d`, tanto; la `l`, tanto; la `p`, tanto. Setenta y cinco números que suman 100.

Tú le habías pedido que siguiera la frase. ¿Quién elige?

## Ejercicios

1. **Preguntas.** En una clase entrenan un modelo con trozos de 100 letras, 8 trozos en cada paso y 2.000 pasos. ¿Cuántas preguntas contesta en total?

2. **¿Quién se lleva más error?** Venía una `r`. Ana apostó un 50 % por la `r`. Berta, un 10 %. Carla apostó un 99 % por la `s` y dejó un 0,1 % para la `r`. Búscalo en la tabla y di qué castiga más: no estar seguro o estar seguro de lo que no era.

3. **Algo va mal.** Montas un modelo que conoce 75 letras. Antes de entrenar mides el error, y sale 0,40. ¿Es una buena noticia?

4. **¿Qué se aprende antes?** Ordena, y di por qué: cerrar un signo de exclamación que se abrió; poner un espacio detrás de la coma; que después de «Dul» viene la `c` de «Dulcinea».

5. **El juego en papel.** En parejas: uno lee una línea de un libro letra a letra y el otro va diciendo cuál viene. Apuntad los fallos en dos columnas: primera letra de una palabra, o las demás. ¿En cuál hay más?

6. **¿Verdadero o falso?**
   - a) Para entrenarlo, alguien ha tenido que marcar las vocales.
   - b) Con más pasos, el error acabaría en cero.
   - c) Un modelo con el doble de números se equivoca la mitad.
   - d) El modelo no elige qué trozo del libro lee en cada paso.

::::{div}
:class: afondo
7. **El empujón.** Apostó `s` 60 %, `n` 30 % y `r` 10 %, y era la `n`. Calcula la cuesta de cada una. ¿Cuánto suman? ¿Y si hubiera apostado un 100 % por la `n`?

8. **Bits.** El modelo que cuenta cinco letras tiene un error de 1,30. ¿Cuántos bits por letra son? ($\ln 2 \approx 0{,}693$)
::::

## Solucionario

1. 100 × 8 × 2.000 = **1.600.000**.
2. Ana, 0,69. Berta, 2,30. Carla, **6,91**. Lo que más se paga es estar seguro de lo que no era.
3. **No.** A ciegas debería salir unos 4,3. Un 0,40 quiere decir que apuesta casi un 70 % por la correcta sin haber aprendido nada: seguramente **está viendo la respuesta**. Por ejemplo, porque puede mirar hacia delante.
4. El espacio, la `c` y la exclamación. El espacio detrás de la coma sale en casi todas las líneas, y basta con mirar una letra. Para la `c` de «Dulcinea» hay que mirar tres atrás. Para la exclamación, acordarse de algo que se abrió hace rato. Lo hemos medido. En el paso 100 ya apuesta un **94 %** por ese espacio, y un 1 % por la `c`. En el 1.000, un **84 %** por la `c`. Por cerrar la exclamación, al acabar, solo un **14 %**.
5. Depende de vuestra línea, pero lo normal es que haya muchos más fallos en **la primera letra**.
6. a) **Falso.** El texto trae las respuestas. b) **Falso.** Con lo que no ha leído, no: siempre hay varias letras posibles. Con lo leído podría bajar mucho, pero sería memoria. c) **Falso.** Lo has visto en el apartado 6. d) **Verdadero.** Se elige al azar.

::::{div}
:class: afondo
7. `s`: **+0,6**. `n`: **−0,7**. `r`: **+0,1**. Suman 0. Con un 100 % por la `n`, las tres serían 0: no hay nada que corregir.
8. 1,30 ÷ 0,693 ≈ **1,88 bits**.
::::
