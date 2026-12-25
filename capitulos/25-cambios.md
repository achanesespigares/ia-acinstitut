---
title: "Qué ha cambiado"
subtitle: ¿Cómo se lee una noticia de IA?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En un barco hay un cuaderno. Cada día se apunta el rumbo, el viento y lo que ha pasado. Casi siempre, dos líneas.

No se escribe para recordar cada ola. Se escribe para saber, dentro de un mes, **dónde se torció algo y desde cuándo**.

## La pregunta

Cada semana hay veinte noticias de IA, y todas dicen que ha cambiado todo. ¿Cuáles te tocan a ti? ¿Qué haces con las demás?

## La idea

| El barco | Tu cuaderno |
|---|---|
| El día y la hora | La **fecha** |
| Lo que ha pasado | **Qué** ha cambiado, en una frase |
| Quién lo ha visto | La **fuente**: de dónde sale |
| «Hay que virar» | **¿Y a mí qué?** |
| Un día sin nada | También se apunta: «nada» |

La cuarta línea es la que falta en casi todas las noticias. La tienes que poner tú.

## Construcción

### 1 · El diario de este libro

Esto es lo que ha pasado desde agosto de 2026 en lo que toca a los capítulos 22, 23 y 24. No está todo lo que ha salido en las noticias, ni mucho menos. Cada entrada lleva su fuente, y al lado, a quién le toca hacer algo.

:::{tip} Predice
De dieciséis cosas en cinco meses, ¿cuántas te obligan a hacer algo si no programas?
:::

```{anywidget} ../widgets/diario.mjs
{"titulo":"El cuaderno de a bordo","etiqueta":"1 · Lo que ha cambiado","idea":"Lo más nuevo, arriba. Quédate con un tema, o solo con lo que te toca.",
"nota":"Pulsa «Solo lo que me toca» y mira cuántas quedan."}
```

Cuatro. Y una es un fallo nuestro.

La mitad son modelos que salen y modelos que se van. Son las que más ruido hacen. Si no tienes un programa hecho con ellos, **la única tarea que te dan es una que ya sabes hacer**: pasarles tus diez pruebas, si te apetece.

### 2 · Leer un titular

A muchos titulares les falta una pieza. Casi siempre es una de estas tres:

- **¿Quién lo ha medido?** Si es el que lo vende, hay que esperar a otro.
- **¿En qué?** «Supera a las personas», ¿haciendo qué?
- **¿Comparado con qué?** «Diez veces mejor», ¿que cuál? ¿Que el suyo de hace dos años?

```{anywidget} ../widgets/ley.mjs
{"titulo":"¿Qué le falta?","etiqueta":"2 · Leer un titular","idea":"Ocho titulares inventados, de los que salen cada semana. Di qué pieza falta. Alguno está entero.",
"nota":"Léelo dos veces. La primera, como lo leería cualquiera. La segunda, buscando el hueco.","pide":"¿Qué falta?","acaba":"No queda ninguno.","barras":["El titular","Lo que faltaba"],
"escalones":["Quién lo mide","En qué","Comparado con qué","No falta nada"],
"casos":[
{"corto":"Más lista que tú","n":"«La nueva IA ya es más lista que una persona».","es":1,"dice":"¿Más lista **haciendo qué**? Una calculadora también gana a una persona, en lo suyo."},
{"corto":"Nuestro modelo es el mejor","n":"«Nuestro modelo es el número uno en matemáticas, según nuestras propias pruebas».","es":0,"dice":"Lo ha medido **quien lo vende**. Puede ser verdad. Falta que lo mida otro."},
{"corto":"El doble de rápido","n":"«El nuevo modelo es el doble de rápido escribiendo código».","es":2,"dice":"¿El doble **que cuál**? Si es el suyo de hace dos años, los demás también lo son."},
{"corto":"El estudio de Turquía","n":"«Un estudio con casi mil alumnos: quienes practicaron con un asistente sacaron un 17 % menos en el examen que quienes no lo usaron».","es":3,"dice":"Dice con cuántos, en qué y comparado con quién. Es el del capítulo 21, y ahora ya puedes discutirlo."},
{"corto":"El 40 % menos de tiempo","n":"«Con esta herramienta, los profesores tardan un 40 % menos», dice la web de la herramienta.","es":0,"dice":"Otra vez, **quien la vende**. Pregunta cuántos profesores, y quién contó el tiempo."},
{"corto":"Acierta el 98 %","n":"«Una universidad comprueba que el programa acierta el 98 % de las veces».","es":1,"dice":"¿El 98 % **de qué**? ¿De los que copian, o de los que no? El detector del capítulo 21 daba pocas falsas alarmas, y en una clase honesta todos los acusados eran inocentes."},
{"corto":"Un 30 % más barato","n":"«Usarlo cuesta un 30 % menos desde hoy».","es":2,"dice":"¿Menos **que qué**? ¿Que ayer, que el de otra empresa, que hacerlo a mano?"},
{"corto":"La norma con su fecha","n":"«Desde el 2 de agosto de 2026, un chat tiene que decir que es una máquina. Lo dice el artículo 50 del Reglamento 2024/1689».","es":3,"dice":"Fecha, qué, a quién y dónde comprobarlo. **Así da gusto.**"}]}
```

La cuarta pregunta es la que cierra: **¿lo puedo probar yo?** Si la respuesta es sí, no discutas. Pruébalo.

### 3 · Tu cuaderno

Una hoja de cálculo o un papel. Cinco columnas:

| Fecha | Qué | Fuente | ¿Y a mí qué? | Hecho |
|---|---|---|---|---|
| 2 dic 2026 | Prohibido crear imágenes íntimas falsas | Reglamento 2026/1744 | Contarlo en la tutoría | ✓ |
| 15 dic 2026 | Google retira un modelo | Página de retiradas | Nada | ✓ |

Y un horario, para que no se coma tu semana:

- **Una vez al mes, media hora.** Miras las fuentes, no las redes.
- **Lo urgente te encuentra solo.** Si algo deja de funcionar mañana, tu herramienta te lo dirá.
- **Si la cuarta columna dice «nada»**, se acabó. No hace falta tener una opinión.

### 4 · Cómo se cuida este

Los capítulos 22, 23, 24 y 25 están hechos para que se puedan mantener sin volver a escribirlos:

- **Lo que caduca está fuera del texto**, en [unos archivos](https://github.com/achanesespigares/ia-acinstitut/tree/main/datos/vivo): modelos, retiradas, herramientas, normas y cambios. Cada dato, con su fuente.
- **Cada uno lleva su fecha.** Debajo del visualizador pone cuándo se revisó. Si pasa mucho tiempo, él mismo avisa de que ha podido cambiar.
- **Hay [un programa](https://github.com/achanesespigares/ia-acinstitut/blob/main/herramientas/revisa.py) que ayuda.** Dice qué se ha quedado viejo en todo el libro, qué norma está a punto de llegar y qué enlaces se han roto. No corrige nada: eso lo hace una persona, leyendo.
- **Todo queda apuntado.** Se puede ver [qué ponía antes y cuándo se cambió](https://github.com/achanesespigares/ia-acinstitut/commits/main).

La primera entrada del diario es de este libro. El capítulo 20 contaba como futura una ley que ya había caducado. No habíamos comprobado en qué estaba.

Si encuentras otro, [dilo aquí](https://github.com/achanesespigares/ia-acinstitut/issues). Un libro que se corrige vale más que uno que no se equivoca nunca, entre otras cosas porque el segundo no existe.

### 5 · Lo que no ha cambiado

En estos cinco meses han salido o se han ido más de diez modelos. Y todos, los que llegaron y los que se fueron:

- son una cuenta con mandos, y los mandos se colocaron bajando una cuesta;
- leen números, y dan una probabilidad para lo que viene después;
- contestan porque les enseñaron, y gustan porque les premiaron;
- no se acuerdan de nada que no esté en su ventana;
- se inventan cosas con la misma voz con la que aciertan.

Son las cuatro primeras partes. Eso no lo cambia ningún lanzamiento.

::::{div}
:class: afondo
### 6 · Cuánto fiarse de un dato viejo

Un dato no caduca de golpe. Digamos que, cada mes, cambia uno de cada diez. Pasados $m$ meses, sigue siendo bueno con probabilidad

```{math}
0{,}9^{m}
```

Al mes, el 90 %. A los seis, el 53 %: **una moneda**. Al año, el 28 %.

El uno de cada diez es un ejemplo, no una medida. Pero la forma de la curva es la que importa: con un número así, un resumen de hace un año está mal más veces que bien. Y no lo parece, porque está igual de bien escrito.

Esa es la razón de que los datos de aquí lleven fecha, y de que el visualizador avise cuando se hacen viejos.

### 7 · El sesgo de lo que sale

Las noticias no son una muestra al azar. Se publica lo que sube, lo que gana y lo que asusta. «Hemos probado y da igual» casi nunca sale.

En ciencia se llama *sesgo de publicación*. Si solo lees lo que se publica, todo funciona. Por eso tus diez tareas valen tanto: en tu cuaderno también caben los «da igual».
::::

(frases)=
## El libro en veinticinco frases

| | |
|---|---|
| [1](01-modelo.md) | Un modelo es una cuenta con mandos. |
| [2](02-recta.md) | Aprender es bajar una cuesta a pasitos. |
| [3](03-neurona.md) | Una neurona pesa, suma y aplasta. |
| [4](04-red.md) | Una sola no llega. Unas cuantas en medio, sí. |
| [5](05-memorizar.md) | La nota que cuenta es la del examen que no ha visto. |
| [6](06-fichas.md) | No lee palabras. Lee números de una lista. |
| [7](07-vectores.md) | Dos palabras se parecen si andan con las mismas. |
| [8](08-atencion.md) | Cada letra pregunta a las de antes, y escucha a unas más que a otras. |
| [9](09-transformer.md) | Mirar, pensar y sumar. Y otra vez. |
| [10](10-entrenar.md) | Tapar la letra siguiente, adivinarla y corregir. Cinco mil veces. |
| [11](11-elegir.md) | El modelo pone las papeletas. No elige. |
| [12](12-responder.md) | Contesta porque le enseñaron a contestar. |
| [13](13-preferir.md) | Se le premia por gustar, y gustar no es acertar. |
| [14](14-contexto.md) | No se acuerda: lo vuelve a leer. |
| [15](15-inventar.md) | Inventa porque callar no daba puntos. |
| [16](16-medir.md) | «Mejor» no significa nada si no dices en qué. |
| [17](17-pedir.md) | Pedir bien es descartar. |
| [18](18-documentos.md) | Dale el papel, y que enseñe dónde lo pone. |
| [19](19-agentes.md) | Él escribe. Quien hace cosas es un programa. |
| [20](20-ley.md) | Tapar el nombre no basta. |
| [21](21-aula.md) | ¿Quién ha hecho el esfuerzo? |
| [22](22-modelos.md) | Diez tareas tuyas valen más que cualquier lista. |
| [23](23-herramientas.md) | No eliges un motor. Eliges algo que se conduce. |
| [24](24-normas.md) | La fecha que importa es la de abrir la puerta. |
| [25](25-cambios.md) | ¿Y a mí qué? |

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El barco | El médico | Este libro |
|---|---|---|---|
| Se apunta | Rumbo y viento | La historia de cada paciente | Lo que ha cambiado, con su fuente |
| Para | Saber desde cuándo | Saber desde cuándo | Saber desde cuándo |
| Lo que más sale | Sin novedad | Sin novedad | A nadie |
:::

## Conexiones

- En **periodismo**, las preguntas del titular tienen siglos: quién, qué, cuándo, dónde y por qué.
- En **ciencia**, un cuaderno de laboratorio apunta también lo que no salió. Es lo que más ayuda al siguiente.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"git","ruta":"/capitulos/commit","texto":"Un cuaderno que apunta solo quién, cuándo y por qué."},
{"libro":"git","ruta":"/capitulos/actions","texto":"Que un programa compruebe lo que siempre se comprueba igual."},
{"libro":"r","ruta":"/capitulos/informes-quarto","texto":"Un informe que se rehace solo cuando cambian los datos."}
]}
```

## La última grieta

Empezamos con una frutera que miraba un melón y decía: dos kilos y medio.

Tenía una regla, y la regla salía de miles de melones. Todo lo que ha venido después es eso. Más mandos, más melones, y al final una máquina que mira media frase y dice qué cree que viene.

A veces acierta tanto que parece que sabe. Ya has visto por dentro qué hace: una cuenta, una rifa, y otra vez.

Pero la frutera hacía algo más. Después de decirlo, ponía el melón en la báscula.

**Eso te toca a ti.**

## Ejercicios

1. **¿Y a mí qué?** Pon la cuarta columna, para ti:
   - a) Sale un modelo que gana en un examen de Medicina.
   - b) Tu asistente cambia sus condiciones: desde el lunes entrena con lo que escribes, si no lo apagas.
   - c) Una empresa que no usas cierra su aplicación.
   - d) Tu comunidad autónoma publica unas instrucciones sobre IA en los centros.

2. **El titular de hoy.** Busca una noticia de IA de esta semana. ¿Quién lo mide? ¿En qué? ¿Comparado con qué? ¿Lo puedes probar?

3. **La moneda al aire.** Alguien te dice: «He leído que esa herramienta no guarda nada». Lo leyó hace un año. ¿Qué haces?

4. **Empieza el tuyo.** Abre una hoja con las cinco columnas y pon tres entradas. Una, por lo menos, que diga «nada».

5. **La frase que falta.** De las veinticinco, ¿con cuál no estás de acuerdo, o cuál dirías de otra manera? Escríbela.

6. **¿Verdadero o falso?**
   - a) Si no sigues las noticias cada día, te quedas atrás.
   - b) Una empresa puede medir bien su propio modelo.
   - c) Lo que caduca y lo que no caduca conviene escribirlo en sitios distintos.
   - d) Un libro con fechas está peor escrito que uno sin ellas.

::::{div}
:class: afondo
7. **Media vida.** Si cada mes cambia uno de cada veinte datos, ¿a los cuántos meses te queda bien la mitad?

8. **Solo lo que sale.** Se prueban veinte herramientas que no sirven para nada. Por suerte, una de cada veinte pruebas sale bien. Se publica solo la que sale bien. ¿Qué lee el lector? ¿Qué le faltaría saber?
::::

## Solucionario

1. a) **Nada**, salvo que lo tuyo sea ese examen. b) **Hoy**: entrar y mirar el interruptor. Es la más importante de las cuatro y la que menos sale en las noticias. c) **Nada.** d) **Leerlas**, y mirar desde cuándo se aplican.
2. Es abierta. Si contestas a las cuatro, ya sabes más que el titular.
3. Mirarlo tú, en la página de la empresa. Tardas tres minutos, y un año es mucho.
4. Es abierta. El «nada» es para acostumbrarse a que **casi todo se puede dejar pasar**.
5. Es abierta. Si la tuya es mejor, [cuéntanosla](https://github.com/achanesespigares/ia-acinstitut/issues).
6. a) **Falso.** Una vez al mes basta, y lo que hay por dentro no se ha movido. b) **Verdadero**: puede medirlo bien. Lo que falta es que lo repita otro. c) **Verdadero.** d) **Falso.** Está diciendo hasta dónde puedes fiarte.

::::{div}
:class: afondo
7. 0,95 elevado a $m$ = 0,5, así que $m$ = ln 0,5 / ln 0,95 = **13,5 meses**.
8. Lee «un estudio demuestra que la herramienta funciona». Le falta saber que hubo **otras diecinueve**.
::::
