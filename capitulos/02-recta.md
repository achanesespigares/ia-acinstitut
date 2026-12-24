---
title: "Una recta que aprende"
subtitle: ¿Cómo encuentra sola el sitio de los mandos?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Estás en una montaña y baja la niebla. No ves nada. El pueblo está abajo, en el fondo del valle, pero no sabes hacia dónde.

Lo que sí notas es **la cuesta que tienes bajo los pies**. Das un paso hacia donde baja. Vuelves a notarla. Otro paso.

No necesitas un mapa. Te basta con repetir dos cosas: notar la cuesta y dar un paso.

## La pregunta

En el capítulo 1 has colocado la recta a ojo. Miras la nube, mueves un mando, miras el error.

Un ordenador no ve la nube. Solo puede hacer cuentas. ¿Cómo sabe si tiene que subir la pendiente o bajarla?

## La idea

| La montaña | El modelo |
|---|---|
| El sitio donde estás | Cómo están puestos los mandos ahora |
| La altura del suelo | El **error** |
| La cuesta bajo los pies | Cuánto cambia el error si mueves un poco un mando |
| Dar un paso hacia abajo | Mover el mando hacia donde el error baja |
| El largo del paso | El **ritmo de aprendizaje** |
| El pueblo | Los mandos con menos error |

Se llama **descenso por gradiente**. «Gradiente» es la palabra técnica para la cuesta. Con esto, y nada más, se entrenan todos los modelos de este libro. Y los grandes también.

## Construcción

### 1 · Un solo mando

Dejamos quieta la altura y movemos solo la pendiente. Para cada pendiente hay un error, así que podemos dibujarlo: sale un valle.

:::{tip} Predice
La bola empieza a la izquierda, con una pendiente al revés: aletas largas, pingüinos ligeros. ¿Hacia dónde irá? ¿Dará siempre pasos iguales?
:::

```{anywidget} ../widgets/baja.mjs
{"modo":"uno","titulo":"Rodar hasta el fondo","etiqueta":"1 · Un mando","idea":"A la izquierda, la recta. A la derecha, el error que tiene. Es la misma cosa vista dos veces.",
"nota":"La bola está en una ladera. La raya verde es la cuesta que nota. Pulsa «Un paso»."}
```

Los pasos se acortan solos. Donde la cuesta es fuerte, el paso es largo; cerca del fondo casi no hay cuesta, y el paso es corto. Nadie le ha dicho que frene.

### 2 · Por qué el error va al cuadrado

En el capítulo 1 hacíamos la media de los errores sin signo. Aquí los elevamos al cuadrado antes de hacer la media.

| Error | Al cuadrado |
|---|---|
| 1 | 1 |
| 2 | 4 |
| 10 | 100 |

Tiene dos efectos. El primero: un error diez veces mayor pesa cien veces más, así que la recta se cuida de no fallar mucho con nadie. El segundo: el valle sale **redondo**, sin esquinas, y siempre se nota hacia dónde baja.

Por eso los números del visualizador no son gramos. Lo que importa es que bajen.

### 3 · Los dos mandos a la vez

Ahora el terreno es un valle de verdad, y lo miramos desde arriba. Cuanto más oscuro, menos error.

:::{tip} Predice
Empieza con todo a cero: según la regla, los pingüinos no pesan nada. ¿Qué mando corregirá primero?
:::

```{anywidget} ../widgets/baja.mjs
{"modo":"dos","titulo":"Un mapa que él no ve","etiqueta":"3 · Dos mandos","idea":"Tú ves el mapa entero. El modelo solo nota la cuesta del punto en el que está. Prueba los cuatro tamaños de paso.",
"nota":"La recta está en el suelo: altura cero, pendiente cero. Pulsa «Diez pasos»."}
```

En cada paso mide **dos** cuestas, una por mando, y mueve los dos a la vez.

Con 1.857.867 mandos hace lo mismo: 1.857.867 cuestas, y un paso. No se puede dibujar, pero la cuenta es la misma.

### 4 · El largo del paso

Es el único mando que **no** aprende. Lo elige quien entrena. Desde cero, después de cuarenta pasos:

| Paso | Error | |
|---|---|---|
| Pasitos (0,01) | 3,56 | Va bien, pero le falta muchísimo |
| Normal (0,1) | 0,154 | En el fondo |
| Zancadas (0,45) | 0,154 | En el fondo, dando bandazos |
| Demasiado (0,6) | Más de 300.000 millones | Cada paso cae más arriba que el anterior |

El último es el que hay que entender. El paso cruza el valle y aterriza en la otra ladera, **más arriba**. Allí la cuesta es mayor, así que el siguiente paso es aún más largo. Y así hasta el infinito.

Al entrenar modelos grandes pasa de verdad, y se ve igual: un error que bajaba y, de pronto, se dispara.

### 5 · Notar la cuesta, sin derivadas

¿Y cómo se nota una cuesta con números? Moviéndose un poquito y mirando.

Con la altura bien puesta y la pendiente a cero, el error es 0,6433. Con la pendiente a 0,01, es 0,6238.

Ha bajado 0,0195 al avanzar 0,01. Es casi el doble de lo que has avanzado, hacia abajo: una cuesta de **−1,95**. Como baja al aumentar la pendiente, hay que aumentarla.

Es todo lo que hace falta saber. Si has dado derivadas, ya has visto que esto es una. Para no tener que probar mando por mando, los programas la calculan de golpe con una fórmula (apartado 8).

### 6 · En Python

Sin ninguna librería. Lee los pingüinos y da cien pasos:

```{literalinclude} ../programas/02-recta.py
:language: python
```

```text
49.7 g por milímetro; 4156 g con 200 mm
```

Las tres líneas del bucle son el capítulo entero: **medir los errores, notar las dos cuestas y dar un paso**. El archivo [`pinguinos.csv`](https://github.com/achanesespigares/ia-acinstitut/tree/main/programas) tiene que estar en la misma carpeta.

### 7 · Cuando hay demasiados datos

Para notar la cuesta hemos mirado los 342 pingüinos en cada paso. Con el *Quijote*, que tiene dos millones de letras, sería lentísimo.

La solución es sencilla: en cada paso se mira **un puñado al azar**, y se nota la cuesta con ellos. Es menos exacta. A veces apunta un poco mal, pero da para muchos más pasos en el mismo tiempo, y los fallos se compensan.

El modelo del *Quijote*, en el capítulo 10, da 5.000 pasos, mirando dieciséis trozos de texto en cada uno.

::::{div}
:class: afondo
### 8 · Las dos cuestas, con derivadas

El error es la media de los cuadrados:

```{math}
E(p, h) = \frac{1}{n} \sum_i (h + p\,x_i - y_i)^2
```

Llamemos $e_i = h + p\,x_i - y_i$ a lo que se equivoca con el pingüino $i$. Derivando respecto a cada mando:

```{math}
\frac{\partial E}{\partial p} = \frac{2}{n} \sum_i e_i\, x_i \qquad\qquad \frac{\partial E}{\partial h} = \frac{2}{n} \sum_i e_i
```

Son las dos líneas del programa. La primera se lee así: **cada error empuja su mando según lo que ese mando ha influido**. Si la entrada $x_i$ era cero, la pendiente no tuvo nada que ver, y no se toca. En el capítulo 4 esa frase nos llevará muy lejos.

### 9 · Para una recta hay un atajo

En una recta no hace falta bajar a tientas. Igualando a cero las dos derivadas se despeja el fondo:

```{math}
p = \frac{\operatorname{cov}(x, y)}{\operatorname{var}(x)}
```

Sale 0,4969 kg por centímetro, o sea, 49,69 g por milímetro. Es la **recta de regresión** de Bachillerato.

¿Para qué bajar, entonces? Porque el atajo solo existe en casos muy sencillos como este. En cuanto pongamos una neurona, ya no habrá fórmula que despejar. Bajar por la cuesta funciona siempre.
::::

## Conexiones

- En matemáticas, el fondo del valle es un **mínimo**: el punto donde la derivada vale cero. En lugar de resolver una ecuación, nos acercamos.
- En física, la bola no rueda exactamente así. Una bola de verdad coge impulso y se pasa. Hay métodos que copian esa idea, y se llaman precisamente «con momento».

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"julia","ruta":"/capitulos/ecuaciones-optimizacion","texto":"Buscar el mínimo de una función, paso a paso."},
{"libro":"julia","ruta":"/capitulos/datos-estadistica","texto":"La recta de regresión, con su fórmula."}
]}
```

## La grieta

«¿Cuánto pesa?» se contesta con un número, y para eso una recta va bien.

Pero ahora te preguntan: «¿Es un pingüino de Adelia o de Papúa?». La respuesta es sí o no.

Una recta no sabe parar. Te dirá 0,3, o 1,8, o −4. ¿Qué haces con un −4 % de pingüino?

## Ejercicios

1. **Hacia dónde.** Con la pendiente a 1, el error es 0,6558. Con la pendiente a 1,01, es 0,6759. ¿Cuánto vale la cuesta? ¿Hay que subir la pendiente o bajarla?

2. **Tres pasos a mano.** El error de un mando $v$ es $v^2$, y su cuesta, $2v$. Empiezas en $v = 5$ y el paso es 0,1: en cada vuelta, al valor le quitas 0,1 × la cuesta. ¿Dónde estás después de tres pasos?

3. **El paso perfecto y el peor.** Repítelo con un paso de 0,5 y con otro de 1,1. ¿Qué ocurre en cada caso?

4. **Diagnóstico.** Entrenas un modelo y apuntas el error de cada paso. Di qué le pasa a cada uno y qué cambiarías:
   - a) 18,3 · 18,2 · 18,1 · 18,0 · 17,9
   - b) 18,3 · 22,1 · 41 · 130 · 610
   - c) 18,3 · 4,2 · 0,9 · 0,2 · 0,16

5. **Al cuadrado.** Dos rectas fallan así con cuatro pingüinos. A: 3, 3, 3, 3. B: 0, 0, 0, 10. ¿Cuál tiene menos error medio sin signo? ¿Y con los cuadrados? ¿Cuál preferirías si de eso depende la dosis de una medicina?

6. **¿Verdadero o falso?**
   - a) Para bajar, el modelo tiene que ver todo el valle.
   - b) Cerca del fondo, los pasos se acortan solos.
   - c) Un paso más largo siempre llega antes.
   - d) El largo del paso también se aprende.

::::{div}
:class: afondo
7. **La cuesta exacta.** En el apartado 5 ha salido −1,95, y con la derivada sale −1,967. ¿Por qué no coinciden? ¿Cómo te acercarías más?

8. **Dos valles.** Si el terreno tuviera dos hondonadas, una más profunda que la otra, ¿acabaría siempre en la más profunda? ¿De qué depende?
::::

## Solucionario

1. Ha subido 0,0201 al avanzar 0,01: una cuesta de **+2,01**. Como sube hacia la derecha, hay que **bajar** la pendiente.
2. La cuesta es 10, y el paso, 1: vas a **4**. Después, a **3,2**. Después, a **2,56**. Cada vez avanzas menos.
3. Con 0,5: 5 − 0,5 × 10 = **0**. Has caído en el fondo a la primera, y de ahí ya no te mueves. Con 1,1: vas a **−6**, a **7,2** y a **−8,64**. Saltas de lado a lado y cada vez más lejos.
4. a) El paso es demasiado corto: súbelo. b) Es demasiado largo: bájalo. c) Va bien, y ya casi ha llegado: déjalo.
5. Sin signo, A tiene 3 y B tiene 2,5: gana **B**. Con los cuadrados, A tiene 9 y B tiene 25: gana **A**. Con una medicina es mejor A: un fallo enorme es peor que cuatro pequeños.
6. a) **Falso.** Le basta con la cuesta de donde está. b) **Verdadero.** Hay menos cuesta. c) **Falso.** Si se pasa, no llega nunca. d) **Falso.** Lo elige quien entrena.

::::{div}
:class: afondo
7. Porque la cuesta va cambiando mientras avanzas: 0,01 es poco, pero no es nada. Con un paso de 0,0001 se parecería mucho más. La derivada es lo que sale cuando ese avance se hace tan pequeño como quieras.
8. **No.** Baja por la ladera en la que está, así que depende de **dónde empieza**. Con una recta no pasa, porque hay un solo valle. Con las redes del capítulo 4, sí, y lo verás.
::::
