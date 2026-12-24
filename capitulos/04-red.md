---
title: "Una red"
subtitle: ¿Para qué sirven las neuronas de en medio?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Una revista elige el mejor restaurante del año. El director no ha pisado ninguno.

Tiene tres catadores, y cada uno se fija en **una sola cosa**: la cocina, el servicio o el ruido. Cada cual pone su nota.

El director junta las tres notas y decide. No necesita saber cómo llegó cada catador a la suya. Le basta con saber cuánto fiarse de cada uno.

## La pregunta

¿Macho o hembra, sabiendo solo lo que pesa? El porcentaje de machos sube, baja y vuelve a subir.

Una neurona hace una curva que sube una vez. ¿Cuántas hacen falta para una que suba, baje y suba? ¿Y cómo se juntan?

## La idea

| La revista | La red |
|---|---|
| El restaurante | Las **entradas** |
| Los catadores | Las neuronas **de en medio** |
| La nota de cada uno | Lo que sale de cada una |
| El director | La neurona del **final** |
| Cuánto se fía de cada catador | Sus pesos |

Una **red neuronal** es esto: neuronas cuyas entradas son lo que dicen otras neuronas. A cada fila se la llama **capa**. Si hay muchas, una detrás de otra, se habla de aprendizaje **profundo**.

## Construcción

### 1 · Por qué pasa algo tan raro

Antes de arreglarlo, conviene entenderlo. Falta un dato que nadie le ha dado al modelo: **la especie**.

| Masa típica | Hembras | Machos |
|---|---|---|
| Adelia | 3,4 kg | 4,0 kg |
| Barbijo | 3,55 kg | 3,95 kg |
| Papúa | **4,7 kg** | 5,5 kg |

En las tres, los machos pesan más. Pero una hembra de Papúa pesa más que un macho de Adelia.

Por eso alrededor de los 4 kg casi todos son machos, y alrededor de los 4,8, casi todas hembras. No hay ningún misterio: hay dos historias mezcladas.

### 2 · Escalones

Piensa en cada neurona como un **escalón**: a un lado dice 0, al otro dice 1, y tú eliges dónde está. El director los suma, unos a favor y otros en contra.

:::{tip} Predice
Con un escalón, ¿cuántos pingüinos de 333 crees que se pueden acertar? ¿Y con tres?
:::

```{anywidget} ../widgets/capa.mjs
{"modo":"mano","titulo":"Construir una curva a mano","etiqueta":"2 · Escalones","idea":"Empieza con una neurona y busca el mejor sitio. Después añade otra, y otra.",
"nota":"La curva color vino es lo que contesta la red. Intenta que pase cerca de los círculos, sobre todo de los grandes."}
```

Con uno, lo máximo son 241 de 333. Con tres bien puestos, 264.

El truco es que **ninguna neurona hace la curva**. Una dice «pasa de 3,7». Otra, «pasa de 4,5». Otra, «pasa de 5». La curva aparece al juntarlas.

Con bastantes escalones se puede imitar cualquier curva, igual que con bastantes ladrillos pequeños se puede hacer un arco.

### 3 · Que los encuentre sola

Ahora nadie coloca nada. La red empieza con los pesos **al azar** y baja por la cuesta del error, como siempre. La diferencia es que mueve a la vez los pesos del director y los de los catadores.

:::{tip} Predice
Con tres neuronas, ¿encontrará los mismos sitios que tú? ¿Y si empieza en otro lugar?
:::

```{anywidget} ../widgets/capa.mjs
{"modo":"aprende","titulo":"Tres neuronas y nadie al mando","etiqueta":"3 · Aprende","idea":"Elige cuántas neuronas hay en medio y pulsa «Aprender». Repite empezando en otro sitio.",
"nota":"Sin aprender, la curva es cualquier cosa. Los colores de abajo son las neuronas de en medio."}
```

No siempre le sale. Hemos probado diez comienzos distintos con cada tamaño, y contado cuántas veces descubre el sube, baja y sube:

| En medio | Lo consigue |
|---|---|
| 1 | 0 de 10 |
| 2 | 3 de 10 |
| 3 | 9 de 10 |
| 6 | 10 de 10 |

¿Te acuerdas de la pregunta de los dos valles, en el capítulo 2? Es esto. El terreno de una red tiene **muchas hondonadas**, y a veces cae en una que no es la buena.

Y fíjate en la tabla: con dos neuronas ya se puede, pero cuesta encontrarlo. Con más de las justas casi siempre sale. Es una de las razones por las que las redes se hacen grandes.

### 4 · Repartir la culpa

El director se ha equivocado. Su cuesta se nota como en el capítulo 3: lo que ha fallado, por lo que entraba. Pero ¿qué culpa tiene **cada catador**?

Depende de dos cosas: de cuánto se fía el director de él, y de cuánto habría cambiado su nota. Si el director no le hace ni caso, ninguna.

Con números, una red mínima de dos pesos y sin aplastar:

> entra **1** → × **2** = 2 → × **3** = 6. Y tenía que salir **5**.

Se ha pasado en 1. Empezamos por el final y vamos hacia atrás:

| Peso | De qué depende su cuesta | Cuesta |
|---|---|---|
| El último (3) | 2 × fallo × lo que le entraba: 2 × 1 × 2 | **4** |
| El primero (2) | 2 × fallo × **el peso de delante** × lo que le entraba: 2 × 1 × 3 × 1 | **6** |

La cuesta del primero **pasa a través** del último. Con diez capas pasa a través de nueve, una detrás de otra.

Se llama **retropropagación**, *backpropagation*, porque el error viaja hacia atrás. Gracias a ella, notar 1.857.867 cuestas cuesta solo unas pocas veces más que hacer una predicción.

### 5 · Leer cifras

Otra vez las cifras a mano, y ahora las diez. Entran 64 cuadros, hay **16** neuronas en medio y salen diez, una por cifra. En total, 1.210 pesos.

:::{tip} Predice
Las últimas ocho cifras de la fila son las que falla. Antes de tocarlas, di tú qué número son.
:::

```{anywidget} ../widgets/cifras.mjs
{"modo":"red","titulo":"Dieciséis catadores y diez directores","etiqueta":"5 · La red","idea":"Elige una cifra, o borra y pinta la tuya. Todo se calcula aquí.",
"nota":"En medio, las dieciséis neuronas. A la derecha, cuánto se parece a cada cifra. Las diez barras suman 100 %."}
```

De 360 cifras que no había visto, acierta **352**. Un 97,8 %.

¿Qué mira cada una de las dieciséis? No es fácil decirlo. A veces un trazo, a veces un hueco, casi siempre una mezcla. En una neurona sola podíamos leer los pesos. Aquí, **ya no del todo**, y por eso cuesta tanto explicar por qué una red ha dicho lo que ha dicho.

### 6 · No siempre hace falta

Un dato que no se suele contar. Sin capa de en medio, las diez neuronas del final aciertan **351**. La capa ha servido para una cifra más.

No es que esté mal hecha. Es que estas cifras, tan pequeñas y centradas, casi se separan con cortes rectos. Con los pingüinos, la capa de en medio lo cambiaba todo. Aquí, casi nada.

**Antes de poner una red, prueba lo sencillo.** Es más barato, se entiende, y a veces basta.

### 7 · Probarlo en tu ordenador

Este pide una librería, scikit-learn: `pip install scikit-learn`. Trae las cifras y las redes ya hechas.

```{literalinclude} ../programas/04-cifras.py
:language: python
```

```text
lo que ha visto: 0.999
lo que no:       0.972
```

No sale 97,8 porque aparta otras cifras y empieza en otro sitio. Con otro `random_state` te saldrá otro número, parecido.

::::{div}
:class: afondo
### 8 · Sin aplastar no hay red

¿Y si las neuronas de en medio no aplastan, y solo multiplican y suman? Con dos seguidas:

```{math}
y = c\,(a\,x + b) + d = (ca)\,x + (cb + d)
```

Es otra recta. **Cien capas rectas, una detrás de otra, son una sola recta**, y todo el trabajo de en medio se pierde. Lo que da la forma no son los pesos: es que haya algo que no sea recto entre capa y capa.

### 9 · El doblez más barato

La sigmoide fue la elegida durante décadas. Hoy se usa mucho una más simple, la **ReLU**: si la suma es negativa, 0; si no, se deja como está.

```{math}
\operatorname{ReLU}(z) = \max(0, z)
```

Una sola tiene un doblez. Sumando varias sale una línea quebrada con los dobleces donde haga falta. Es rapidísima de calcular, y no se aplana en el lado positivo, así que la cuesta no se apaga al pasar por muchas capas. Las dieciséis del apartado 5 son de estas: por eso algunas salen en blanco, **apagadas del todo**.
::::

## Conexiones

- En matemáticas, una red es una **composición de funciones**, y la retropropagación es la **regla de la cadena**: derivar lo de fuera y multiplicar por la derivada de lo de dentro.
- Que un porcentaje suba y baje porque hay grupos mezclados pasa mucho en estadística. En el peor de los casos, el resultado de todos juntos dice lo contrario que el de cada grupo. Se llama **paradoja de Simpson**.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"r","ruta":"/capitulos/matrices","texto":"Una capa entera es multiplicar por una matriz."},
{"libro":"mojo","ruta":"/capitulos/gpu","texto":"Por qué las redes se entrenan en tarjetas gráficas."}
]}
```

## La grieta

El programa ha escrito dos números. Con lo que ha visto, 99,9 %. Con lo que no, 97,2 %.

Es poca diferencia. Pero hemos repetido la prueba enseñándole **solo veinte cifras**. Con esas veinte, acierta el 100 %. Con las demás, el 60 %.

Se sabe perfectamente veinte cifras. ¿Ha aprendido a leer?

## Ejercicios

1. **Contar pesos.** Una red tiene 2 entradas, 3 neuronas en medio y 1 al final. ¿Cuántos pesos hay, contando los sesgos? Compruébalo con la regla: cada neurona tiene uno por entrada, y su sesgo.

2. **Escalones.** Quieres que una red diga «sí» solo entre 6 y 7 minutos: el punto de un huevo cocido con la yema cremosa. ¿Cuántos escalones necesitas en medio? ¿Dónde los pones, y con qué signo los suma el director?

3. **Repartir la culpa.** Entra un 2, se multiplica por 1 y después por 4, y sale 8. Tenía que salir 6. Calcula las dos cuestas, empezando por el final.

4. **Nadie le hace caso.** El peso que el director da a un catador es 0. ¿Cuánto vale la cuesta de los pesos de ese catador? ¿Aprenderá algo en ese paso?

5. **¿Red o no?** Di si probarías primero algo sencillo o irías directamente a una red:
   - a) Calcular el precio de un piso por sus metros cuadrados.
   - b) Decir qué animal sale en una foto.
   - c) Avisar si un correo contiene tu número de cliente.

6. **¿Verdadero o falso?**
   - a) Cada neurona de en medio sabe lo que quiere la red.
   - b) Si entrenas dos veces la misma red desde sitios distintos, puede acabar distinta.
   - c) Una red siempre es mejor que una neurona.
   - d) En una red grande se puede leer cada peso y saber qué hace.

::::{div}
:class: afondo
7. **Dos rectas seguidas.** La primera capa hace $3x + 1$, y la segunda, $2z - 5$. ¿Qué recta sola hace lo mismo?

8. **Una línea quebrada.** Dibuja $\operatorname{ReLU}(x) - 2\operatorname{ReLU}(x - 1) + \operatorname{ReLU}(x - 2)$ entre −1 y 3. ¿Qué forma tiene? ¿A qué ejercicio de esta lista te recuerda?
::::

## Solucionario

1. En medio, 3 × (2 + 1) = 9. Al final, 3 + 1 = 4. En total, **13**.
2. **Dos.** Uno en 6, que suma, y otro en 7, que resta. Antes de 6 no hay ninguno; entre 6 y 7, solo el primero; después, se anulan.
3. Se ha pasado en 2. El último: 2 × 2 × 2 = **8**. El primero: 2 × 2 × 4 × 2 = **32**.
4. **Cero.** La culpa pasa a través de ese peso, y por cero no pasa nada. En ese paso no aprende. El que sí puede cambiar es el peso del director; cuando deje de ser cero, empezará a llegarle.
5. a) **Sencillo**: una recta es un comienzo estupendo. b) **Red**: no hay manera de escribir esa regla a mano. c) **Ninguna de las dos**: basta con buscar el número en el texto. No todo es aprender.
6. a) **Falso.** Solo hace su cuenta; la curva sale del conjunto. b) **Verdadero.** Puede caer en otra hondonada. c) **Falso.** En las cifras, casi empatan. d) **Falso.** Ya con dieciséis cuesta.

::::{div}
:class: afondo
7. $2(3x + 1) - 5 = \mathbf{6x - 3}$.
8. Es un **tejado**: 0 hasta $x = 0$, sube hasta 1 en $x = 1$, baja hasta 0 en $x = 2$ y se queda en 0. Es la loma del ejercicio 2, hecha con ReLU.
::::
