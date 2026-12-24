---
title: "El transformer, pieza a pieza"
subtitle: ¿Qué le pasa a una letra por dentro?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

:::{note} Un capítulo A fondo
Este capítulo entero es «A fondo». Si vas por la ruta base, puedes saltar al siguiente sin perderte nada. Quédate con una frase: **un transformer son varios bloques iguales, y en cada uno la letra primero mira a las de antes y después piensa en lo que ha visto**.
:::

## Punto de partida

Llega un expediente a una oficina. Es una carpeta casi vacía: un nombre y una fecha.

Pasa por cuatro despachos. En cada uno alguien consulta otras carpetas, piensa y **añade** una hoja. Nadie arranca las hojas de los anteriores.

Al final sale por la ventanilla con una respuesta.

## La pregunta

Tenemos las piezas sueltas: una tabla con una fila por letra, cabezas que miran atrás, neuronas que deciden. ¿Cómo se montan?

Y quedó algo pendiente: ¿cómo sabe una letra **en qué sitio está**?

## La idea

| La oficina | El modelo |
|---|---|
| La carpeta, casi vacía | 192 números: la **letra** más su **lugar** |
| Un despacho | Un **bloque** |
| Consultar otras carpetas | **Mirar**: las cabezas del capítulo 8 |
| Pensar y escribir la hoja | **Pensar**: una red como la del capítulo 4 |
| Añadir sin arrancar | **Sumar** a lo que había |
| La ventanilla | Una nota para cada una de las 75 letras |

Se llama **transformer**. Se publicó en 2017, en un artículo titulado *Attention Is All You Need*, y es lo que hay debajo de casi todos los asistentes de hoy.

## Construcción

### 1 · Letra más lugar

En las cuentas de la atención no sale el orden por ninguna parte. Si solo entra la fila de cada letra, el primer «mirar» ve lo mismo desde la última `a` de «roma» que desde la de «mora»: una `r`, una `o`, una `m` y una `a`.

El arreglo es sencillo. Hay **otra tabla**, con una fila para el puesto 1, otra para el 2, y así hasta el 256. Se busca la fila de la letra, la del puesto, y **se suman**.

Con eso, una cabeza ya puede preguntar «¿quién está en el puesto anterior al mío?». Es lo que hace la 1.6.

### 2 · Mirar y pensar

Dentro de cada bloque pasan dos cosas, siempre en el mismo orden:

1. **Mirar.** Las seis cabezas traen cosas de las letras de antes. Cada letra se entera de lo que hay a su alrededor.
2. **Pensar.** Cada letra, ya sin mirar a nadie, pasa por una red de 768 neuronas y vuelve a 192 números.

Mirar mueve información **de una letra a otra**. Pensar la trabaja **dentro de cada una**. Sin lo primero, cada letra iría a ciegas. Sin lo segundo, todo se quedaría en mezclas.

### 3 · Sumar, no sustituir

Lo que sale de cada paso no reemplaza a los 192 números: **se les suma**. Es la hoja que se añade a la carpeta.

Sirve para dos cosas. Si un bloque no tiene nada que aportar, suma casi cero y no estropea nada. Y al entrenar, la cuesta del error encuentra un camino directo hasta el principio, sin tener que atravesarlo todo.

Antes de cada paso, además, los números se **normalizan**: se les resta la media y se dividen para que tengan todos un tamaño parecido. Es fontanería, pero sin ella cuesta mucho entrenar.

### 4 · Por dónde va decidiendo

¿Y si le preguntamos antes de tiempo? Se puede coger la carpeta tras cada bloque y llevarla directamente a la ventanilla.

:::{tip} Predice
«El caballero entró en la vent…» acaba diciendo `a`. ¿Lo tendrá claro desde el primer bloque?
:::

```{anywidget} ../widgets/capas.mjs
{"ejemplos":["El caballero entró en la vent","Las doncella","Don Quijote de la Manch"],"titulo":"Si se parase aquí","etiqueta":"4 · Bloque a bloque","idea":"Cada tira se reparte el 100 % entre las letras posibles. En vino, la que gana al final.",
"nota":"Al entrar solo sabe que acaba de leer una `t` y en qué puesto. Lo que dice no vale para nada."}
```

Tras el primer bloque dice `e`; tras el segundo, `u`, y hasta el último bloque no llega a la `a`. Con «Las doncella», la `s` aparece en el segundo y se impone en el tercero.

Medido con 15.360 letras que no había leído:

| Si se para… | Apuesta por la correcta |
|---|---|
| Al entrar | 2 % |
| Tras el bloque 1 | 10 % |
| Tras el bloque 2 | 14 % |
| Tras el bloque 3 | 22 % |
| Tras el bloque 4 | **31 %** |

Cada bloque añade algo. Una advertencia: la ventanilla solo se entrenó para el final, así que preguntar antes es una mirada **aproximada**.

### 5 · Quitar piezas

La mejor manera de saber para qué sirve una pieza es quitarla.

:::{tip} Predice
¿Qué le hará más daño: quitarle el primer «mirar», el segundo, o la tabla de lugares?
:::

```{anywidget} ../widgets/piezas.mjs
{"examen":"Don Quijote les suplicó le diesen licencia para partirse aquel mismo día, pues a los vencidos caballeros, como él, más les convenía habitar una zahúrda que no reales palacios. Diéronsela de muy buena gana, y la duquesa le preguntó si quedaba en su gr","principio":"Sancho miró a su amo y","titulo":"El taller","etiqueta":"5 · Quitar piezas","idea":"Toca una pieza para quitarla. El examen son 250 letras del final del libro, que nunca ha leído. Después escribe, sin esa pieza.",
"nota":"Con todo puesto, y sin haber leído este trozo, apuesta de media un 30 % por la letra correcta."}
```

Con las 15.360 letras sale esto:

| Sin… | Apuesta por la correcta |
|---|---|
| Nada: con todo puesto | 31 % |
| La tabla de lugares | **6 %** |
| El primer «mirar» | **6 %** |
| El segundo «mirar» | 30 % |
| El primer «pensar» | 13 % |
| El último «pensar» | 23 % |

Sin la tabla de lugares se hunde: sabe **qué** letras hay, pero no en qué orden. Y el primer «mirar» es el que trae la letra de antes, la de dos antes y la de tres. En cambio, el segundo apenas se echa de menos.

No quiere decir que sobre. Las piezas se entrenaron juntas, y cada una cuenta con las demás. Un modelo entrenado desde el principio sin una de ellas se habría organizado de otra manera.

### 6 · Dónde están los números

Los 1.857.867, uno a uno:

| Pieza | Números | De dónde sale |
|---|---|---|
| Tabla de letras | 14.400 | 75 × 192 |
| Tabla de lugares | 49.152 | 256 × 192 |
| Mirar, cuatro veces | 592.896 | preguntas, etiquetas, lo que da y juntarlo |
| Pensar, cuatro veces | **1.183.488** | de 192 a 768, y vuelta |
| Normalizar | 3.456 | |
| Ventanilla | 14.475 | 192 × 75, y un sesgo por letra |

La atención se lleva la fama. Pero casi **dos de cada tres números están en «pensar»**.

### 7 · El bloque, en Python

Esto es un bloque entero, tal como está en el programa que entrena el modelo:

```{literalinclude} ../programas/09-bloque.py
:language: python
```

Trece líneas. Lee la última: `x` más lo que ha pensado. Y la anterior: `x` más lo que ha mirado.

El programa completo son unas cien líneas y está [en el repositorio del libro](https://github.com/achanesespigares/ia-acinstitut/blob/main/modelo/entrena.py).

### 8 · De este a los grandes

Las piezas son las mismas. Cambia el tamaño:

| | El nuestro | GPT-2 (2019) | GPT-3 (2020) |
|---|---|---|---|
| Bloques | 4 | 48 | 96 |
| Cabezas en cada bloque | 6 | 25 | 96 |
| Ancho | 192 | 1.600 | 12.288 |
| Piezas que mira | 256 letras | 1.024 fichas | 2.048 fichas |
| Números | 1,9 millones | 1.500 millones | 175.000 millones |

Son las versiones más grandes de cada uno. De los modelos comerciales de ahora, las empresas no suelen publicar estas medidas. Y con los años se han cambiado detalles: cómo se dice el lugar, cómo se reparte el trabajo de pensar. El plano general sigue siendo este.

## Conexiones

- En **matemáticas**, sumar en lugar de sustituir es avanzar a pasitos: x + f(x), y otra vez. Así se resuelven también las ecuaciones diferenciales paso a paso.
- En **programación**, un bloque es una función que recibe y devuelve lo mismo, 192 números por letra. Por eso se pueden poner cuatro seguidos, o noventa y seis.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"mojo","ruta":"/capitulos/gpu","texto":"Por qué estas cuentas se hacen en una tarjeta gráfica."},
{"libro":"julia","ruta":"/capitulos/ecuaciones-diferenciales","texto":"Avanzar sumando un poco en cada paso."}
]}
```

## La grieta

Ya está montado. Lo enciendes por primera vez y escribe esto:

> `Sancho miró a su amo ydJyqrTnLLJoQéFvyiAoIGáBYJn?Cñ`

Tiene las cuatro capas, las 24 cabezas y todos sus números. Lo que no tiene es ni una sola letra leída.

## Ejercicios

1. **El camino.** Ordena lo que le pasa a una letra: pensar, sumar el lugar, buscar su fila, ventanilla, mirar. ¿Qué dos pasos se repiten, y cuántas veces?

2. **Mora y roma.** Un modelo con **un solo bloque** y sin tabla de lugares. ¿Contestará lo mismo después de «roma» que después de «mora»? ¿Y después de «amor»?

3. **Contar.** Un modelo como el nuestro, pero con 1.000 fichas en lugar de 75 letras. ¿Cuántos números tendría la tabla de fichas? ¿Y la de lugares?

4. **¿Mirar o pensar?** Di qué paso hace falta para cada cosa:
   - a) Enterarse de que tres puestos atrás hay un `¿`.
   - b) Decidir que, con una `q` detrás, lo que toca es una `u`.
   - c) Que la `s` de «Las» llegue hasta «doncella».

5. **La pieza que no se nota.** Quitas el segundo «mirar» y el modelo empeora muy poco. Un compañero dice: «pues sobra, y el próximo lo hacemos con tres». ¿Qué le contestas? ¿Cómo lo comprobarías?

6. **¿Verdadero o falso?**
   - a) Cada bloque borra lo que habían hecho los anteriores.
   - b) La mayoría de los números de nuestro modelo está en las cabezas.
   - c) Al «pensar», una letra no mira a las otras.
   - d) GPT-3 usa piezas completamente distintas a las del nuestro.

7. **Los de «pensar».** Comprueba el 1.183.488. Cada capa tiene un número por conexión y un sesgo por neurona de salida: de 192 a 768, y de 768 a 192. Y hay cuatro bloques.

## Solucionario

1. Buscar su fila, sumar el lugar, **mirar, pensar**, ventanilla. Mirar y pensar se repiten **cuatro** veces.
2. Después de «mora», **sí**: acaba en la misma letra y detrás tiene las mismas otras tres, en distinto orden. Después de «amor», no: está leyendo una `r`, no una `a`. Con varios bloques, algo del orden se cuela: en el segundo, cada letra ya lleva apuntado cuáles tenía delante. En el nuestro no basta, como has visto.
3. 1.000 × 192 = **192.000**. La de lugares no cambia: **49.152**.
4. a) **Mirar.** b) **Pensar.** Solo necesita la letra que tiene delante. c) **Mirar.**
5. Que las otras se entrenaron contando con ella, y que en algún texto puede hacer falta. Se comprueba **entrenando de cero** uno de tres bloques y otro de cuatro, y examinándolos con lo mismo.
6. a) **Falso.** Suma. b) **Falso.** En «pensar», casi dos de cada tres. c) **Verdadero.** d) **Falso.** Las mismas, más grandes y con algún cambio.
7. 192 × 768 + 768 = 148.224. 768 × 192 + 192 = 147.648. Juntas, 295.872. Por cuatro, **1.183.488**.
