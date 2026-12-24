---
title: "De letras a fichas"
subtitle: ¿Cuánto vale una M?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Cuando tomas apuntes deprisa, abrevias. «Que» es una `q`. «También» es `tb`. «Porque», `xq`.

«Otorrinolaringólogo» lo escribes entero.

Nadie te ha dado la lista. Has abreviado **lo que sale mucho**, porque es donde ahorras. Con lo que sale una vez al año no merece la pena.

## La pregunta

Todo lo que ha entrado en nuestros modelos eran números: milímetros, gramos, tinta. Ahora tiene que entrar «En un lugar de la Mancha».

¿Qué número le ponemos a una `M`? ¿Y conviene ir letra a letra, o palabra a palabra?

## La idea

| Tus apuntes | El modelo |
|---|---|
| La lista de abreviaturas | El **vocabulario** |
| Un signo para «que» | Una **ficha**, en inglés *token* |
| «Otorrinolaringólogo», entero | Varias fichas seguidas |
| El sitio de cada una en la lista | Su **número** |

Un modelo no lee letras ni palabras. Lee **números de una lista**.

## Construcción

### 1 · Un dorsal, no una cantidad

Lo más sencillo es ordenar las letras y darle a cada una su puesto:

```{literalinclude} ../programas/06-fichas-1.py
:language: python
```

```text
[' ', 'E', 'M', 'a', 'c', 'd', 'e', 'g', 'h', 'l', 'n', 'r', 'u']
[1, 10, 0, 12, 10, 0, 9, 12, 7, 3, 11, 0, 5, 6, 0, 9, 3, 0, 2, 3, 10, 4, 8, 3]
```

La `M` es la 2 y la `a` es la 3. ¿Es más una `a` que una `M`? No. Es como el dorsal de una camiseta: el 9 no juega el triple que el 3.

Por eso el modelo **no hace cuentas con ese número**. Solo lo usa para buscar una fila en una tabla. Qué hay en esa fila es el capítulo que viene.

### 2 · ¿Letras o palabras?

Los dos extremos, contados en el *Quijote*:

| | Letra a letra | Palabra a palabra |
|---|---|---|
| Piezas distintas | 75 | 22.946 |
| Piezas en todo el libro | 2.088.950 | 381.306 |
| Si aparece algo nuevo | Se escribe con las 75 | **No está en la lista** |

Con letras, el texto se hace larguísimo. Con palabras, la lista es enorme y nunca se acaba: **la mitad de esas palabras, 11.182, sale una sola vez**.

:::{tip} Predice
Hacemos la lista con el 95 % del libro. En el 5 % que falta hay 18.889 palabras. ¿Cuántas no estarán en la lista: ninguna, unas pocas o cientos?
:::

Son **722**. «Aprietos», «brotar», «fraudes». Es el mismo libro y el mismo autor, y aun así un modelo de palabras se quedaría mudo 722 veces. Imagínatelo con «inteligencia artificial».

### 3 · Unir la pareja que más sale

Hay un camino en medio, y es el de los apuntes. Se empieza con letras. Se busca la pareja que más veces sale junta, y se convierte en una pieza. Y otra vez. Y otra.

:::{tip} Predice
De todas las parejas del *Quijote*, ¿cuál crees que es la que más sale? Una pista: los espacios también cuentan.
:::

```{anywidget} ../widgets/fichas.mjs
{"modo":"une","texto":"En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivía un hidalgo","titulo":"Unir, contar y volver a unir","etiqueta":"3 · Las parejas","idea":"Se cuenta en el libro entero. Aquí ves cómo queda la primera frase. Con «Predicción», dilo tú antes.",
"nota":"Cada recuadro es una pieza, con su número debajo. El espacio también es una letra: se ve como `␣`."}
```

La octava unión ya es `que`. Nadie le ha dicho que «que» sea una palabra. Ha salido **de contar**.

Este método se llama *byte pair encoding*, BPE. Se inventó para comprimir archivos, y es el que usan muchos modelos de lenguaje, con más o menos cambios.

### 4 · Cuántas veces

¿Cuándo se para? Cuando tú digas. Cada unión acorta el texto y **alarga la lista en una ficha**.

```{anywidget} ../widgets/fichas.mjs
{"modo":"mando","texto":"El otorrinolaringólogo no quiere que Sancho coma","empieza":0,"titulo":"De letras a fichas","etiqueta":"4 · El mando","idea":"Mueve el mando y mira qué se junta antes y qué se queda a trozos. Después escribe una frase tuya.",
"nota":"Sin uniones, 48 piezas para 48 letras."}
```

| Uniones | Fichas distintas | El *Quijote* ocupa | Letras por ficha |
|---|---|---|---|
| 0 | 75 | 2.088.950 | 1 |
| 100 | 175 | 1.145.130 | 1,8 |
| 1.000 | 1.075 | 703.767 | 3 |
| 4.000 | 4.075 | 549.694 | 3,8 |

Las cien primeras lo dejan casi en la mitad. De 1.000 a 4.000, en cambio, solo se ahorra una quinta parte más. Los modelos grandes tienen decenas o cientos de miles.

Y fíjate en «otorrinolaringólogo». No sale en el *Quijote*, pero **cabe**: a trozos.

### 5 · Un repartidor de verdad

Este es el que publica OpenAI con el nombre `o200k_base`, el de GPT-4o. Tiene unas doscientas mil fichas, aprendidas con muchísimo texto de internet.

:::{tip} Predice
«Ferrocarril». ¿En cuántas fichas la cortará? ¿Y «Barcelona»?
:::

```{anywidget} ../widgets/fichas.mjs
{"modo":"real","archivo":"datos/repartos.json","titulo":"Cómo corta un modelo grande","etiqueta":"5 · De verdad","idea":"Elige un ejemplo, di cuántas fichas serán y pulsa «Cortar». El número de debajo es lo único que recibe el modelo.",
"dice":{"ferrocarril":"Cuatro. Y ningún trozo es «ferro» ni «carril»: corta por donde le sale a cuenta, no por donde lo haría un filólogo.","Barcelona":"Una. Sale tanto que tiene la suya.","murciélago":"Cuatro trozos. Las cinco vocales están, pero el modelo no las ve: ve cuatro números.","strawberry":"Tres. En inglés tampoco corta por donde esperas.","1857867":"Los números van de tres en tres **desde la izquierda**: 185, 786 y 7. Tú lo leerías 1.857.867.","¿Cómo te llamas?":"El signo de abrir va pegado a «Cómo». Y «llamas» son dos.","👩‍🏫":"Cinco fichas para un solo dibujo. No hay letras que valgan: son trozos de los bytes. Está en el apartado 9."}}
```

### 6 · Tres rarezas que ya puedes explicar

**Contar letras.** Pregunta a un asistente cuántas erres tiene «ferrocarril». Para ti es mirar y contar. A él le llegan cuatro números, el 855, el 27212, el 1614 y el 311, y en ninguno pone cuántas erres lleva dentro. Si acierta, es porque lo ha aprendido o porque antes la deletrea. Verlas, no las ve.

**Las cuentas.** 1.857.867 le llega como `185`, `786`, `7`. Las unidades de millar están repartidas entre dos fichas. Sumar así es como sumar con los números mal alineados.

**Los idiomas.** El primer artículo de la Declaración Universal de Derechos Humanos, en cuatro lenguas, con ese mismo repartidor:

| | Letras | Fichas |
|---|---|---|
| Inglés | 170 | **33** |
| Español | 171 | **38** |
| Catalán | 166 | **50** |
| Euskera | 178 | **54** |

Dice lo mismo y ocupa lo mismo. Pero en euskera son un 64 % más de fichas que en inglés, porque el repartidor aprendió con mucho más inglés. Y **se paga por fichas**, y por fichas se cuenta lo que cabe.

:::{note} Con fecha: 24 de diciembre de 2026
Cada empresa tiene su repartidor, y lo cambia. El de los Claude posteriores a Opus 4.7 saca, para el mismo texto, [en torno a un 30 % más de fichas](https://platform.claude.com/docs/en/build-with-claude/token-counting) que el de antes. Si comparas precios «por millón de fichas», comprueba primero cuántas fichas son **tu** texto en cada uno.
:::

### 7 · Por qué el nuestro va letra a letra

Porque así se ve todo: 75 barras caben en una pantalla, y doscientas mil no.

Lo pagamos. Nuestro modelo mira **256 piezas** hacia atrás. Con letras son tres o cuatro líneas de este libro. Con las 4.075 fichas serían casi mil letras.

### 8 · Probarlo en tu ordenador

Aprender fichas son quince líneas:

```{literalinclude} ../programas/06-fichas-2.py
:language: python
```

```text
r + o · 3 veces
r + a · 3 veces
q + u · 2 veces
qu + e · 2 veces
ra + m · 2 veces
e|l p|e|r|ro d|e s|a|n ro|que n|o t|i|e|n|e ra|b|o p|o|r|que ram|ó|n ram|í|r|e|z s|e l|o h|a ro|b|a|d|o
```

La cuarta unión ya es `que`, de «roque» y «porque».

Cambia la frase por un texto tuyo largo y pide cien uniones. Verás aparecer tus muletillas.

::::{div}
:class: afondo
### 9 · Que no se quede nada fuera

Nosotros empezamos con 75 letras. Si llega una `ß` o un emoji, no hay ficha. Los repartidores de verdad no empiezan con letras, sino con **bytes**: los 256 valores en los que se guarda cualquier archivo.

Una `a` es un byte. La `ñ` son dos. El dibujo de la profesora, 👩‍🏫, son once: cuatro de la mujer, tres de una «cola de pegar» invisible y cuatro de la escuela.

Con 256 fichas de partida se puede escribir **cualquier cosa**: cirílico, chino, un emoji del año que viene. Saldrá a trozos, pero saldrá.

### 10 · Lo que cuesta una lista larga

Cada ficha tiene una fila en la tabla, y en esa fila hay tantos números como diga el **ancho** del modelo. El nuestro usa 192, así que la tabla son 75 × 192 = 14.400 números.

Con 200.000 fichas y el mismo ancho serían 38.400.000: veinte veces nuestro modelo entero, y solo para la tabla de entrada. Por eso no se une sin parar.
::::

## Conexiones

- En **lengua**, unas pocas palabras lo hacen casi todo. Diez, de «que» a «se», son el 28,7 % de las del *Quijote*. Y casi la mitad de las distintas sale una vez. Pasa en cualquier texto largo, y se llama **ley de Zipf**.
- El **código morse** es la misma idea: la `E`, que en inglés sale mucho, es un solo punto. La `Q` son cuatro signos.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"python","ruta":"/capitulos/diccionarios","texto":"Contar cuántas veces sale cada cosa, con un diccionario."},
{"libro":"c","ruta":"/capitulos/cadenas","texto":"Un texto por dentro: una fila de bytes."}
]}
```

## La grieta

Ya entra el texto. «Mancha» son seis números.

Pero son dorsales. La `A` es la 12 y la `a` es la 36, y nada dice que sean la misma letra. Tampoco que «caballo» y «rocín» tengan algo que ver.

¿Cómo se le explica a una máquina que dos cosas se parecen?

## Ejercicios

1. **Con el dorsal puesto.** La lista es: `0` espacio, `1` a, `2` d, `3` e, `4` l, `5` n. Escribe con números «la nada».

2. **Unir a mano.** El texto es «ana come pan y banana», y las uniones no cruzan de una palabra a otra. ¿Cuál es la primera pareja que se une? ¿Y la segunda? ¿Cuántas piezas quedan, sin contar espacios?

3. **Lo que cabe.** Nuestro modelo mira 256 piezas. Con las 1.075 fichas de la tabla, ¿cuántas letras vería, más o menos?

4. **La factura.** Un servicio cobra por fichas. Un documento en español te cuesta 10 €. Con los números del apartado 6, ¿cuánto costaría la traducción al catalán?

5. **El truco del deletreo.** Un asistente se equivoca al contar las erres de «ferrocarril». Le pides que la escriba primero letra a letra, separadas por guiones, y que después cuente. ¿Por qué ayuda?

6. **¿Verdadero o falso?**
   - a) Una letra con un número más alto pesa más en las cuentas del modelo.
   - b) Cada unión añade una ficha a la lista.
   - c) Una palabra que no está en la lista no se puede escribir con fichas.
   - d) Todos los modelos cortan igual el mismo texto.

::::{div}
:class: afondo
7. **Bytes.** Las letras corrientes son un byte, y la `ñ` y las vocales con tilde, dos. ¿Cuántos bytes tiene «año»? ¿Y «murciélago»?

8. **La tabla.** Un modelo tiene 100.000 fichas y un ancho de 4.096. ¿Cuántos números hay en su tabla de entrada? ¿Cuántas veces nuestro modelo entero, que tiene 1.857.867?
::::

## Solucionario

1. **4 1 0 5 1 2 1.**
2. La primera es `a` + `n`: sale **4** veces (una en «ana», una en «pan» y dos en «banana»). `n` + `a` sale 3. La segunda es `an` + `a`, 2 veces. Quedan `ana`, `c·o·m·e`, `p·an`, `y`, `b·an·ana`: **11** piezas, de las 17 letras del principio.
3. Tres letras por ficha: 256 × 3 ≈ **770 letras**.
4. 38 fichas son 10 €, así que 50 son 10 × 50 / 38 = **13,16 €**. Suponiendo que todo el documento se comporte como ese artículo.
5. Al deletrear, cada letra pasa a ser una ficha suelta, y el modelo ya tiene delante lo que hay que contar. Antes solo tenía cuatro trozos.
6. a) **Falso.** Es un dorsal. b) **Verdadero.** c) **Falso.** Se escribe a trozos. d) **Falso.** Cada uno tiene su lista.

::::{div}
:class: afondo
7. «Año»: 1 + 2 + 1 = **4**. «Murciélago»: diez letras y una tilde, **11**.
8. 100.000 × 4.096 = **409.600.000**. Unas **220 veces** el nuestro.
::::
