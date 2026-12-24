---
title: "Aprender o memorizar"
subtitle: ¿Y si solo se sabe las respuestas?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Un alumno consigue los exámenes de los últimos diez años y se los aprende. Enteros, con las soluciones.

Le pones uno de esos exámenes y saca un 10. Otro, y otro 10.

El día del examen de verdad salen preguntas nuevas, y saca un 3.

¿Mentían los dieces? No. **Medían otra cosa.**

## La pregunta

La red del capítulo 4 aprende veinte cifras y las acierta todas. Con las demás, falla cuatro de cada diez.

Si solo miras su nota con lo que ya ha visto, parece perfecta. ¿Cómo se sabe si un modelo ha aprendido o se lo ha aprendido de memoria?

## La idea

| El alumno | El modelo |
|---|---|
| Los exámenes de otros años | Los datos con los que **aprende** |
| El examen de verdad | Datos **apartados**, que no ve nunca al aprender |
| Entender la asignatura | **Generalizar** |
| Saberse las respuestas | **Sobreajuste**, en inglés *overfitting* |

La nota que cuenta es la del examen que no ha visto. La otra solo dice si ha estudiado.

## Construcción

### 1 · Doce pingüinos

Volvemos a la aleta y la masa, pero con doce pingüinos en lugar de 342. Y con una regla más flexible: el mando dice **cuánto se puede doblar** la curva.

:::{tip} Predice
Si dejas que se doble todo lo que quiera, ¿cuánto se equivocará con esos doce? ¿Y con los demás?
:::

```{anywidget} ../widgets/grado.mjs
{"doce":[123,107,288,311,276,336,208,272,268,151,217,329],"titulo":"Doblar hasta acertarlos todos","etiqueta":"1 · Doce puntos","idea":"Sube el mando poco a poco hasta el final. Después, enseña los otros y vuelve atrás.",
"nota":"Empezamos con una recta. Se equivoca en unos 250 g con los doce."}
```

| | Error con los doce | Error con los otros 293 |
|---|---|---|
| Recta | 254 g | 343 g |
| Grado 3 | 231 g | **333 g** |
| Grado 7 | 90 g | 399 g |
| Grado 11 | **0 g** | 6.732 g |

La curva que acierta los doce falla por casi siete kilos con los demás. Es la peor de todas, y **mirando solo los doce parecía la mejor**.

¿Qué ha pasado? Con tanta libertad, ha tomado las casualidades por reglas. Uno de los doce había comido más, otro era muy joven. Eso no se repite en el siguiente pingüino.

### 2 · Apartar antes de empezar

La defensa es una costumbre, y es la más importante de este libro:

> **Antes de entrenar, aparta una parte de los datos. No la mires hasta el final.**

Es lo que hemos hecho con las cifras: 1.437 para aprender y 360 en un cajón.

En la práctica se hacen **tres** montones:

| | Para qué | Como si fuera |
|---|---|---|
| Entrenamiento | Mover los mandos | Los apuntes |
| Validación | Elegir: ¿grado 3 o grado 7?, ¿cuántas neuronas?, ¿cuándo paro? | Los simulacros |
| Prueba | Una sola vez, al final | El examen |

¿Por qué no basta con dos? Porque si usas el examen para elegir, y pruebas cien modelos, alguno sacará buena nota **por suerte**. El examen habrá dejado de ser un examen.

### 3 · El remedio más seguro

La misma red, 32 neuronas en medio, aprendiendo con más y más cifras. La nota nueva es siempre con las mismas 360 que no ha visto:

| Cifras para aprender | Con las que ha visto | Con las nuevas |
|---|---|---|
| 20 | 100 % | 60 % |
| 50 | 100 % | 81 % |
| 100 | 100 % | 88 % |
| 200 | 100 % | 92 % |
| 500 | 100 % | 96 % |
| 1.437 | 100 % | 98 % |

:::{tip} Predice
Tapa la última columna. Con las otras dos, ¿podrías decir cuál de las seis redes es mejor?
:::

La columna del medio no sirve para nada. **Las seis parecen iguales.**

La última cuenta la historia: con más ejemplos, memorizar deja de salir a cuenta, y a la red le resulta más fácil encontrar la regla. Y cada vez cuesta más ganar un poco. De 20 a 50 se ganan veinte puntos; de 500 a 1.437, dos.

### 4 · Un modelo que se sabe un capítulo de memoria

Los modelos de lenguaje también memorizan. Lo hemos provocado: un modelo pequeño que solo lee **10.000 letras** del *Quijote*, unas cinco páginas, una y otra vez.

:::{tip} Predice
A medida que las repasa, ¿qué le pasará a su error con esas páginas? ¿Y con otras del mismo libro?
:::

```{anywidget} ../widgets/curvas.mjs
{"archivo":"datos/memoria.json","tope":5,"marcas":[0,300,600,900,1200,1500],"titulo":"Estudiar de más","etiqueta":"4 · 10.000 letras","idea":"La línea entera es lo que falla con lo que lee. La de trazos, con otra parte del libro.",
"nota":"Las dos líneas empiezan arriba: no sabe nada. Pulsa «Entrenar»."}
```

Al principio mejoran las dos: está aprendiendo que las palabras acaban en espacio, que detrás de la `q` va la `u`. Desde el paso 200, solo mejora con lo suyo. Lo demás **empeora**.

Al final, le damos el principio y le dejamos seguir solo:

> En un lugar de la Mancha, el cual me mandó que me presentase y peligros donde, acabándolos, cobrase eterno nombre y fama. Imaginábase el pobre ya coronado por el valor de su brazo, por lo menos, del imperio de Trapisonda; y asencaba en allende robó aquel ídolo de Mahoma que era todo de oro, según dice su historia.

Parece que escribe de maravilla. Pero de 424 letras, **414 están copiadas** en trozos largos de lo que ha leído. Es Cervantes, recortado y pegado.

Con un principio que no estaba en sus páginas, se le ve el truco:

> La princesa le contestó que nien los augar la ventierdo, como la sus ginombresuento, amás cuando ho— tenombre de Quijada, o Quesada, que en en est

En cuanto puede, vuelve a lo que se sabe: Quijada o Quesada.

### 5 · El nuestro

Y este es el modelo que montamos en la parte II, que ha leído el libro casi entero. Apartamos el 5 % del final, y no lo ha visto nunca.

```{anywidget} ../widgets/curvas.mjs
{"archivo":"datos/entrenamiento.json","tope":5,"marcas":[0,1000,2000,3000,4000,5000],"titulo":"Con dos millones de letras","etiqueta":"5 · El Quijote","idea":"La misma gráfica, con doscientas veces más texto.",
"nota":"¿Se separarán las dos líneas esta vez? Pulsa «Entrenar»."}
```

Casi no se separan. Hay demasiado texto para sabérselo, así que le toca aprender cómo suena.

Para comparar los dos, esto es lo que apostaban, de media, por la letra correcta:

| | Con lo que ha leído | Con lo que no |
|---|---|---|
| El de las 10.000 letras | 82 % | **1 %** |
| El del libro entero | 32 % | 30 % |

El primero parece mucho más listo hasta que sale de casa. Fuera, lo hace peor que apostando a ciegas entre las 75 letras, que daría un 1,3 %.

### 6 · Más remedios

No siempre hay más datos. Entonces se puede:

- **Usar un modelo más pequeño.** Con menos mandos no cabe la memoria.
- **Parar a tiempo.** En la gráfica del apartado 4, en el paso 200.
- **Apagar neuronas al azar** mientras aprende. Así ninguna se confía en las de al lado. Se llama *dropout*, y al del *Quijote* le apagábamos un 15 %.
- **Preferir pesos pequeños.** Una curva que se retuerce necesita pesos enormes; si se penalizan, se alisa.

### 7 · La pregunta que tienes que hacer

Cuando alguien te enseñe un modelo y diga «acierta el 99 %», pregunta:

> **¿Con qué datos lo has probado? ¿Los había visto antes?**

Con los modelos grandes no es una pregunta tonta. Han leído tanto que quizá el examen con el que se miden **ya estaba en lo que leyeron**. Que resuelva un problema famoso no demuestra que sepa resolver problemas. Cámbiale los números y vuelve a preguntar.

Lo mismo vale para ti. Releer los apuntes hasta que te suenan es la columna del medio. Cerrarlos e intentar un problema nuevo es la última.

::::{div}
:class: afondo
### 8 · Por qué el grado 11 acierta siempre

Un polinomio de grado 11 tiene doce coeficientes. Con doce puntos de aletas distintas, son **doce ecuaciones con doce incógnitas**, y el sistema tiene siempre solución única. Acertarlos todos no tiene ningún mérito: lo haría con doce números al azar.

Cuantos más mandos por cada dato, más fácil es memorizar. El modelo de las 10.000 letras tiene 622.539 mandos: sesenta y dos por letra.

Y aun así, no es una ley de hierro. Los modelos grandes tienen muchísimos mandos y generalizan bien, mejor de lo que esta cuenta haría esperar. Por qué ocurre es una pregunta en la que todavía se trabaja.

### 9 · Cuando el examen se filtra

A veces los datos apartados no son tan nuevos como parecen, y la nota sale mejor de lo que toca.

Nos pasa a nosotros. Las 1.797 cifras las escribieron **trece personas**. Al apartar 360 al azar, la red ha visto otras cifras escritas por la misma mano. Nuestro 97,8 % vale para gente de ese grupo. Con tu letra, seguramente será más bajo: pinta unas cuantas en el capítulo 4 y míralo.

Para medirlo bien habría que apartar **personas**, no cifras. El archivo que usamos no dice quién escribió cada una, así que no podemos. Lo honesto es decirlo.
::::

## Conexiones

- En matemáticas, por doce puntos pasa siempre un polinomio de grado 11, el **de interpolación**. Pasar por los puntos y describir bien lo que hay entre ellos son cosas distintas.
- En ciencia, una teoría se pone a prueba con lo que **todavía no se sabía**. Explicar lo ya conocido es más fácil: siempre se le puede añadir un parche.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"r","ruta":"/capitulos/modelos","texto":"Predecir diciendo también cuánto te puedes equivocar."},
{"libro":"python","ruta":"/capitulos/probar-y-depurar","texto":"Con los programas pasa igual: probar lo que no esperabas."}
]}
```

## La grieta

Milímetros de aleta, gramos de masa, tinta en un cuadro. Todo lo que ha entrado en nuestros modelos eran **números**.

Ahora queremos que entre esto: «En un lugar de la Mancha».

¿Cuánto vale una `M`? ¿Es más que una `a`?

De eso va la parte II.

## Ejercicios

1. **Diagnóstico.** Tres modelos, con su nota en lo que han visto y en lo que no. Di qué le pasa a cada uno y qué probarías:
   - a) 99 % y 61 %
   - b) 62 % y 60 %
   - c) 94 % y 93 %

2. **¿Qué montón?** Di con cuál de los tres (entrenamiento, validación, prueba) harías cada cosa:
   - a) Decidir si pones 16 neuronas o 32.
   - b) Mover los pesos.
   - c) Escribir en el informe cuánto acierta.

3. **La trampa.** Una compañera prueba cuarenta modelos con los datos de prueba, se queda con el mejor y anuncia su nota. ¿Qué ha hecho mal? ¿Será la nota de verdad más alta o más baja?

4. **Cuándo parar.** Este es el error con los datos de validación, cada cien pasos: 2,43 · 2,37 · 2,33 · 2,34 · 2,43 · 2,82. ¿En qué paso te quedas? ¿Qué le ha pasado después?

5. **Con tu clase.** Quieres un modelo que diga si un alumno necesitará ayuda en mayo, y tienes datos de tres cursos. ¿Qué apartarías: alumnos al azar o un curso entero? ¿Por qué?

6. **¿Verdadero o falso?**
   - a) Un modelo que acierta el 100 % de lo que ha visto es muy bueno.
   - b) Con más datos es más difícil memorizar.
   - c) Una curva más flexible siempre predice mejor.
   - d) Si un modelo repite un texto palabra por palabra, seguramente lo ha visto.

::::{div}
:class: afondo
7. **Ecuaciones e incógnitas.** ¿Qué grado tiene que tener un polinomio para pasar seguro por 5 puntos con abscisas distintas? ¿Y por 342?

8. **La mano.** Tienes 1.000 cifras, 100 de cada una de diez personas, y sabes de quién es cada una. ¿Cómo harías los montones para saber si la red leerá la letra de alguien nuevo?
::::

## Solucionario

1. a) **Memoriza.** Más datos, un modelo más pequeño o parar antes. b) **No ha aprendido bastante**, ni siquiera lo que tiene delante: un modelo más grande, más pasos u otras entradas. c) **Va bien.**
2. a) Validación. b) Entrenamiento. c) Prueba.
3. Ha usado el examen para elegir. De cuarenta, alguno habrá tenido suerte, y se ha quedado justo con ese. La nota de verdad será, casi seguro, **más baja**. Tenía que elegir con la validación y hacer la prueba una vez.
4. En el **300**, donde vale 2,33. Después ha empezado a memorizar: seguirá mejorando con lo suyo y empeorando con lo demás.
5. **Un curso entero.** Lo usarás con el curso que viene, que será otro. Si apartas alumnos al azar, el modelo ya habrá visto a sus compañeros, al mismo profesor y el mismo examen. Y antes de hacerlo, habla con el centro: son datos personales de menores.
6. a) **Falso.** Puede que se lo sepa de memoria. b) **Verdadero.** c) **Falso.** Mira el grado 11. d) **Verdadero**, si el trozo es largo. No sale por casualidad.

::::{div}
:class: afondo
7. Grado **4**: cinco coeficientes para cinco ecuaciones. Para 342, grado **341**. En nuestros datos no serviría ni así, porque hay pingüinos con la misma aleta y distinta masa: ninguna función pasa por los dos.
8. Apartando **personas**: por ejemplo, seis para entrenar, dos para validar y dos para la prueba. Así, las manos del examen son nuevas de verdad.
::::
