---
title: "Palabras como vectores"
subtitle: ¿Cómo se pone cerca lo que se parece?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Lo dice Sancho, en la segunda parte del *Quijote*:

> Dime con quién andas, decirte he quién eres.

Lo haces tú también. Llegas a un trabajo nuevo y no conoces a nadie. A la semana sabes quién se parece a quién, y no porque te lo hayan contado: has visto con quién come cada uno.

## La pregunta

Las letras y las fichas ya tienen número, pero es un dorsal. Nada dice que la `A` y la `a` sean la misma letra, ni que un caballo y un rocín tengan algo que ver.

¿Se puede sacar **solo del texto**, sin que nadie lo explique?

## La idea

| El refrán | El modelo |
|---|---|
| Quién eres | Una fila de números: un **vector** |
| Con quién andas | Las letras o palabras que tienes alrededor |
| Os parecéis | Las dos flechas **apuntan al mismo sitio** |
| Conocer a todo el mundo | La **tabla**, con una fila por pieza |

Dos palabras se parecen si salen en los mismos sitios. Es todo lo que hace falta.

## Construcción

### 1 · Una fila para cada una

En el capítulo 6 quedó pendiente qué hay detrás del dorsal. Es esto: una **tabla** con una fila por pieza. La nuestra tiene 75 filas, y en cada una hay 192 números.

Cuando el modelo lee una `a`, va a la fila 36 y coge esos 192 números. Con ellos sí hace cuentas.

¿Quién los escribe? Nadie. Empiezan **al azar** y son mandos como los demás: se mueven cuesta abajo mientras el modelo aprende. En inglés se llaman *embeddings*.

### 2 · Parecerse es apuntar al mismo sitio

Con 192 números no se puede dibujar. Con dos, sí. Pongamos comida, y solo dos cosas: cuánto tiene de dulce y cuánto de salado.

:::{tip} Predice
Una galleta es dulce y un poco salada: (4, 3). ¿A qué se parecerá más: a la miel (5, 0) o al kétchup (3, 4)?
:::

```{anywidget} ../widgets/flechas.mjs
{"ejes":["Dulce","Salado"],"cosas":{"miel":[5,0],"galleta":[4,3],"kétchup":[3,4],"anchoa":[0,5],"dos galletas":[8,6]},"elige":["galleta","miel"],"tope":[8,6],"titulo":"Dos números, una flecha","etiqueta":"2 · A mano","idea":"Elige dos y compara. La cuenta de la derecha se puede hacer a mano.",
"nota":"La galleta y la miel: 0,80. Prueba con el kétchup. Y después, con dos galletas."}
```

El parecido va de 1, misma dirección, a 0, ángulo recto. Puede ser negativo, si apuntan a lados contrarios.

Fíjate en «dos galletas». La flecha es el doble de larga y el parecido con una sigue siendo 1. **Cuenta hacia dónde apunta, no lo que mide.**

### 3 · Lo que ha aprendido el nuestro

Esta es la tabla de verdad, la del modelo del *Quijote*. Nadie le ha dicho qué es una mayúscula, una vocal o un signo.

:::{tip} Predice
¿Qué letra habrá quedado más cerca de la `n`? ¿Y del punto?
:::

```{anywidget} ../widgets/mapa.mjs
{"archivo":"datos/mapa-letras.json","que":"letra","todas":true,"elige":"n","ejemplos":["n","t","a","á",".","¿","x"],"titulo":"Las 75 letras, según el modelo","etiqueta":"3 · De verdad","idea":"Toca una letra en el mapa o en la lista. Con «Predicción», dilo tú antes.",
"nota":"La más cercana a la `n` es la `N`, con 0,67. Un parecido así no sale por casualidad: entre dos filas al azar rondaría el 0,06.",
"dice":{"t":"Otra vez su mayúscula.","a":"Su mayúscula, y después la `á`. La `e` y la `o` quedan lejos: para el modelo, que las tres sean vocales no las hace iguales.","á":"Las que llevan tilde van juntas.",".":"El punto, con `?` y `!`: **los tres acaban una frase**, y detrás viene una mayúscula.","¿":"Con el otro signo que abre.","x":"La `x` es de las que fallan. La `X` mayúscula del libro es casi siempre un número romano: «Capítulo XIV». Hace otro trabajo."}}
```

De las 24 letras con mayúscula, **22** tienen su mayúscula como la más cercana.

¿Por qué? Porque le salía a cuenta. Detrás de «A» y detrás de «a» suelen venir las mismas letras. Con filas parecidas, lo que aprende de una le sirve para la otra.

### 4 · Ahora, con palabras

Nuestro modelo no ve palabras. Para hacer su mapa usamos otro método, más antiguo y muy directo: **contar compañías**.

1. Para cada palabra, se mira qué hay a cuatro o menos de distancia, en todo el libro.
2. Se apunta qué compañías salen más de lo que tocaría por casualidad.
3. Se resume todo eso en 80 números.

:::{tip} Predice
«Caballo». ¿Qué palabra del *Quijote* quedará más cerca?
:::

```{anywidget} ../widgets/mapa.mjs
{"archivo":"datos/mapa-palabras.json","que":"palabra","elige":"caballo","ejemplos":["caballo","cura","princesa","dos","respondió","blanco","vino"],"anclas":["espada","castillo","ojos","hija","dios","noche","libro","comer","camino","gobernador","dijo","mil"],"titulo":"Dime con quién andas","etiqueta":"4 · 1.667 palabras","idea":"Cada punto es una palabra que sale al menos veinte veces. Toca una o búscala.",
"nota":"Rocinante, el rucio, el asno, el jumento. En ninguna parte pone que sean animales. Ha salido de **con quién van**: la silla, las riendas, subir, bajar.",
"dice":{"cura":"El barbero, el canónigo, el bachiller, el licenciado: gente que entra, habla y opina.","princesa":"Reina, infanta… y Dulcinea del Toboso. Don Quijote estaría de acuerdo.","dos":"Los números van juntos.","respondió":"Los verbos de los diálogos: dijo, replicó.","blanco":"Su contrario, el primero. **Cerca no quiere decir igual**: quiere decir que salen en los mismos sitios.","vino":"Aquí hay algo raro. ¿Es la bebida, o alguien que vino? Quédate con esta."}}
```

El mapa está aplastado a dos dimensiones, y algo se pierde. Los parecidos de la lista se calculan con los 80 números.

### 5 · Cerca no es lo mismo

`blanco` y `negro` tienen un parecido de 0,75. `loco` y `cuerdo`, otro 0,75. `vida` y `muerte`, 0,64.

Son contrarios, y están pegados. Tiene sentido: donde cabe «blanco» suele caber «negro». El método mide **si se pueden cambiar una por otra**, no si quieren decir lo mismo.

También se cuela lo que va siempre junto. `triste` está cerca de `figura`, por el Caballero de la Triste Figura.

### 6 · Hereda lo que lee

Busca `mujer` y busca `hombre`. Esto es lo que sale:

| | Las más cercanas |
|---|---|
| `mujer` | honrada, hija, honesta, hermosa, Teresa, marido |
| `hombre` | viejo, labrador, honrado, loco, hermoso, talle |

De ella, si es honrada, si es guapa y de quién es hija o mujer. De él, la edad, el oficio, si está cuerdo y qué tal planta tiene.

No hemos puesto nada de nuestra parte. Es cómo hablaba de unas y de otros un libro de hace cuatro siglos. Pero el modelo no sabe que eso es una época: para él **es lo que significan las palabras**.

Los modelos grandes leen internet, que tampoco es neutral. Si uno ayuda a elegir currículums, lo que lleva en esa tabla importa.

### 7 · La resta famosa

Quizá la hayas visto: con estos vectores se pueden hacer cuentas.

> rey − hombre + mujer = reina

La hemos hecho con los nuestros. Sale **rey** (0,59), después **mujer** (0,54), después **hija** (0,42). `reina` no aparece.

Con 381.306 palabras no hay bastante: «reina» sale 56 veces. Con miles de millones funciona mejor. Pero hay letra pequeña: en las demostraciones se suele **prohibir que la respuesta sea una de las palabras de la pregunta**. Sin esa regla, muchas veces la ganadora sería otra vez «rey».

### 8 · Probarlo en tu ordenador

Contar compañías cabe en veinte líneas, sin instalar nada:

```{literalinclude} ../programas/07-vectores.py
:language: python
```

```text
gato perro 0.87
piano violín 0.81
gato piano 0.53
```

Con ocho frases ya sabe que un gato se parece más a un perro que a un piano. El 0,53 es alto porque los dos van con «el». Los métodos de verdad quitan peso a las palabras que van con todas.

::::{div}
:class: afondo
### 9 · El coseno

El parecido de este capítulo es el **coseno del ángulo** entre los dos vectores:

```{math}
\cos\theta = \frac{\mathbf{u}\cdot\mathbf{v}}{|\mathbf{u}|\,|\mathbf{v}|}
```

Arriba, el producto escalar: multiplicar cada número por el suyo y sumar. Abajo, los dos largos. Con dos números es el ángulo que ves. Con 192 no se ve, pero la cuenta es la misma y sigue yendo de −1 a 1.

### 10 · En 192 dimensiones sobra sitio

En un plano, dos flechas al azar se parecen bastante: de media, 0,64 en un sentido o en el contrario. En 192 dimensiones, **casi todo es casi perpendicular**. De media, 0,06. Entre un millón de parejas al azar, la más parecida nos ha salido con 0,37.

Por eso caben tantas cosas sin estorbarse. Y por eso el 0,67 de la `n` y la `N` es muchísimo.

### 11 · De contar a ochenta números

«Más de lo que tocaría por casualidad» tiene fórmula. Si $p(a,b)$ es lo que sale la pareja, y $p(a)$ y $p(b)$, lo que sale cada una:

```{math}
\operatorname{PMI}(a,b) = \ln\frac{p(a,b)}{p(a)\,p(b)}
```

Sale una tabla enorme, casi toda de ceros. Se resume con la **descomposición en valores singulares**, que busca las 80 direcciones que mejor la cuentan.

Un modelo grande no hace nada de esto. Su tabla se mueve sola al entrenar, como la de nuestras letras. Pero los dos caminos aprovechan lo mismo: las compañías.
::::

## Conexiones

- En **lingüística** esta idea es de los años cincuenta. John R. Firth la resumió en una frase muy parecida a la de Sancho: a una palabra se la conoce por las compañías que tiene.
- En **matemáticas**, el parecido es el producto escalar de dos vectores de largo 1. Cero quiere decir perpendiculares.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"julia","ruta":"/capitulos/algebra-lineal","texto":"Producto escalar, normas y descomposiciones."},
{"libro":"r","ruta":"/capitulos/vectores","texto":"Operar con filas enteras de números a la vez."}
]}
```

## La grieta

Vuelve a `vino`. Sus vecinas son `vinieron`, `hizo`, `suelo`, `gigante`. Ni una jarra, ni una bota.

En el libro sale 137 veces: unas es la bebida, y otras, alguien que llega. Pero en la tabla tiene **una sola fila**, y ahí han ido a parar las dos.

Tú no dudas nunca. Lees «bebió vino» o «ayer vino», miras la palabra de al lado y ya está.

¿Y si el modelo pudiera hacer eso, mirar alrededor?

## Ejercicios

1. **A mano.** Calcula el parecido entre (5, 0) y (3, 4). ¿Y entre (0, 5) y (3, 4)? ¿A cuál de las dos se parece más el kétchup?

2. **Flechas largas.** ¿Cuánto se parecen (1, 2) y (3, 6)? Contesta antes de calcular.

3. **Contar compañías.** Tres frases: «el gato duerme», «el perro duerme», «el coche corre». Las compañías son `el`, `duerme` y `corre`. Escribe el vector de `gato`, `perro` y `coche`, y calcula el parecido de `gato` con cada uno.

4. **¿Cuáles quedarán cerca?** Se hace un mapa con miles de recetas. Di cuáles de estas parejas saldrán cerca y por qué: `hornear` y `freír`; `sal` y `pimienta`; `caliente` y `frío`; `harina` y `sartén`.

5. **El currículum.** Una empresa entrena un modelo con los currículums de la gente que contrató en los últimos veinte años, casi todos hombres. ¿Qué puede pasar con la palabra «capitana», de «capitana del equipo de fútbol»? ¿Basta con quitar la casilla de hombre o mujer?

6. **¿Verdadero o falso?**
   - a) Los números de cada fila los escribe una persona.
   - b) Dos contrarios pueden tener vectores muy parecidos.
   - c) Una flecha el doble de larga es menos parecida.
   - d) En una tabla así, una palabra con dos significados tiene dos filas.

::::{div}
:class: afondo
7. **Perpendiculares.** Busca un vector de dos números que tenga parecido 0 con (4, 3). ¿Hay solo uno?

8. **La pareja que no se busca.** En un texto de 1.000 palabras, `a` sale 100 veces y `b`, 50. Por casualidad, ¿qué fracción de las parejas vecinas sería `a b`? Si en realidad lo son 20 de cada 1.000, ¿cuánto vale su PMI?
::::

## Solucionario

1. Con (5, 0): 15 / (5 × 5) = **0,60**. Con (0, 5): 20 / 25 = **0,80**. El kétchup se parece más a la anchoa que a la miel.
2. **1.** La segunda es tres veces la primera: misma dirección.
3. En el orden `el`, `duerme`, `corre`: `gato` (1, 1, 0), `perro` (1, 1, 0), `coche` (1, 0, 1). Gato y perro, 2 / (√2 × √2) = **1**. Gato y coche, 1 / 2 = **0,5**, y solo por el «el».
4. Cerca, `hornear` y `freír` (van con lo mismo), `sal` y `pimienta` (van juntas) y `caliente` y `frío` (contrarios en el mismo hueco). `Harina` y `sartén`, menos: hacen papeles distintos.
5. Que la penalice. Casi no salía entre los contratados, y la trata como mala señal. Quitar la casilla **no basta**: la información sigue en otras palabras.
6. a) **Falso.** Empiezan al azar y se mueven al aprender. b) **Verdadero.** Blanco y negro. c) **Falso.** Solo cuenta la dirección. d) **Falso.** Tiene una.

::::{div}
:class: afondo
7. **(−3, 4)**: 4 × (−3) + 3 × 4 = 0. Vale también (3, −4), y cualquiera de los dos multiplicado por lo que quieras. Son las dos puntas de la recta perpendicular.
8. Por casualidad, 0,1 × 0,05 = 0,005: **5 de cada 1.000**. Son 20, cuatro veces más. La PMI es ln 4 = **1,39**.
::::
