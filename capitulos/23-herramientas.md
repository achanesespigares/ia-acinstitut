---
title: "Herramientas"
subtitle: ¿Dónde lo uso, y para qué?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

El mismo motor lleva una furgoneta, una lancha y un generador.

Nadie compra un motor. Compras **algo que se conduce**, con sus puertas, su seguro y su edad mínima. Y no eliges por el motor: eliges por si hay que cruzar un río o llevar una nevera.

## La pregunta

Has visto qué es un modelo. Lo que abres en el móvil es otra cosa. ¿Qué pone la aplicación y qué pone el modelo? ¿Y cuál te conviene para cada trabajo?

## La idea

| El vehículo | La herramienta |
|---|---|
| El motor | El **modelo** |
| Las ruedas, el volante, el remolque | Lo que le ponen alrededor: **memoria**, archivos, búsqueda, permisos |
| El carné | La **edad mínima** y la cuenta |
| De quién es el coche | Quién lo **autoriza**: tú, tu centro, tu empresa |
| Cambiar de coche | Si te puedes **llevar** lo tuyo |

Casi todo lo que notas al usarla no es el modelo. Es lo de alrededor.

## Construcción

### 1 · Lo que pone la aplicación

Ya lo has visto todo, por separado:

| Cuando la herramienta… | Lo que pasa por debajo | Capítulo |
|---|---|---|
| «se acuerda» de ti | Pega unas notas al principio de cada conversación | [14](14-contexto.md) |
| contesta con tu PDF | Busca los trozos que más se parecen y los pega | [18](18-documentos.md) |
| busca en internet o mira tu calendario | El modelo lo pide por escrito y un programa lo hace | [19](19-agentes.md) |
| tiene un tono, y no habla de ciertas cosas | Lleva unas instrucciones que tú no ves | [12](12-responder.md) |

Por eso el mismo modelo, en dos aplicaciones, parece dos. Y por eso probar uno en la suya no te dice cómo irá en la de otro.

### 2 · Cinco familias

Hay cientos de herramientas. Familias hay cinco, y con eso basta para elegir.

:::{tip} Predice
Tienes que resumir mil informes, y en ellos salen nombres de personas. ¿Qué familia te queda?
:::

```{anywidget} ../widgets/elige.mjs
{"titulo":"¿Qué necesito?","etiqueta":"2 · Descartar familias","idea":"Pulsa lo que pide tu trabajo. Se ve qué familias lo cumplen y, en las que no, por qué.",
"pide":{"datos":"Salen datos de otras personas","menores":"Lo usan mis alumnos, de 14 a 17 años","fuente":"Que enseñe de dónde lo saca","hoy":"Empezar en cinco minutos","sinred":"Sin internet","repetir":"Hacer lo mismo mil veces"},
"formas":[
{"nombre":"Tu cuenta en un asistente","como":"La aplicación de siempre, con tu correo.","no":{"datos":"esos datos no son tuyos. No los puedes sacar tú con tu cuenta","menores":"unas lo permiten con permiso de sus padres y otras no. Y la que se usa en clase la autoriza el centro","sinred":"todo viaja a la empresa","repetir":"hay que pegarlo a mano, y hay un tope de uso"},"si":{"fuente":"si busca en internet o le das el documento"}},
{"nombre":"La cuenta de tu centro o tu empresa","como":"La misma aplicación, con otras condiciones y alguien que responde de ella.","no":{"sinred":"todo viaja a la empresa","repetir":"hay que pegarlo a mano, y hay un tope de uso"},"si":{"datos":"si la han autorizado **para eso**. Pregúntalo","menores":"si el centro la activa","fuente":"si busca en internet o le das el documento","hoy":"si ya la tienes"}},
{"nombre":"Un cuaderno con tus documentos","como":"Subes unos textos y solo contesta con ellos.","no":{"datos":"con tu cuenta, no. Con la del centro, si está autorizado para eso","sinred":"los documentos se suben","repetir":"está hecho para leer y preguntar, no para repetir"},"si":{"menores":"con la cuenta del centro","fuente":"es para lo que está hecho"}},
{"nombre":"Un modelo abierto, en tu ordenador","como":"Descargas el modelo y funciona ahí.","no":{"hoy":"hay que descargar varios gigas, y que te quepa"},"si":{"datos":"no salen de ahí. El permiso para tenerlos lo sigues necesitando","menores":"lo instala y lo decide el centro","fuente":"si le das el documento","repetir":"con un programa pequeño"}},
{"nombre":"Un programa tuyo, con la API","como":"Tu programa llama al modelo y pagas por fichas.","no":{"datos":"salen igual de tu ordenador. Hace falta un contrato y que lo autorice quien responde de esos datos","menores":"lo que montes es responsabilidad tuya","hoy":"hay que programarlo","sinred":"llama a la empresa cada vez"},"si":{"fuente":"si lo programas","repetir":"es para lo que está hecha"}}],
"notas":["Las cinco sirven para algo. Pulsa la primera cosa que necesites.","**Queda una.** Ya no hay nada que comparar.","**# te sirven.** Entre ellas, la que ya tengas.","**Ninguna lo cumple todo.** Hay que soltar algo, o hacerlo en dos pasos."]}
```

Mil informes con nombres: solo queda **el modelo en tu ordenador**. No porque sea el mejor. Porque es el único que cumple las dos cosas.

Y si añades «empezar en cinco minutos», no queda nada. Eso también es una respuesta: **hoy no se puede**.

### 3 · Las que hay hoy

No están todas. Son ejemplos de tres sitios: tu cuenta, la de tu centro y tu ordenador. Con la edad que pide cada una en España.

```{anywidget} ../widgets/tabla.mjs
{"titulo":"El garaje","etiqueta":"3 · Con fecha","idea":"Los nombres y las edades cambian. Aquí pone cuándo se miró, y al lado de cada una está la página de donde sale."}
```

Si la tuya no está, mejor: busca tú su página de condiciones. Se tarda tres minutos y es el ejercicio 2.

### 4 · Cinco preguntas antes de empezar

Valen para cualquiera, también para la que salga el mes que viene:

| Pregunta | Dónde se mira | Mala señal |
|---|---|---|
| **¿Adónde va lo que escribo?** | «Privacidad», «Controles de datos» | No lo encuentras |
| **¿Quién la puede usar?** | «Condiciones», «Edad mínima» | Pide 18 y tus alumnos tienen 15 |
| **¿Quién la autoriza?** | Pregunta en tu centro o en tu empresa | «Todo el mundo la usa» |
| **¿Me puedo llevar lo mío?** | Busca el botón de exportar, **antes** de meter nada | No hay |
| **¿Y si cierra, o sube el precio?** | Piensa qué harías mañana | No sabes qué harías |

La última no es teoría. En septiembre de 2026 OpenAI [cerró Sora 2](https://developers.openai.com/api/docs/deprecations), su modelo de vídeo, para los programas que lo usaban. No llegó a cumplir un año.

### 5 · En tu propio ordenador

Es la familia que menos se conoce, y la única en la que no sale nada. Hay dos programas muy usados, [Ollama](https://ollama.com) y [LM Studio](https://lmstudio.ai). Los dos hacen lo mismo: descargan un modelo abierto y te dejan hablar con él, aunque quites el wifi.

Lo que manda es **la memoria**. El modelo entero tiene que caber dentro.

:::{tip} Predice
Un portátil corriente tiene 16 GB. ¿Cabrá un modelo de doce mil millones de números?
:::

```{anywidget} ../widgets/pesa.mjs
{"titulo":"¿Cabe?","etiqueta":"5 · La memoria","idea":"Elige la memoria de tu ordenador y con cuántos bits se guarda cada número. Son modelos abiertos: algunos ya salieron en el capítulo 22.",
"nota":"Con 16 GB y los números redondeados a 4 bits caben tres. El de doce mil millones, sí. Prueba con tu ordenador."}
```

En la terminal, con Ollama instalado, es una línea:

```bash
ollama run gemma4:e2b
```

Descarga unos gigas la primera vez. Después puedes apagar el wifi y seguir.

¿Qué se pierde? Un modelo que cabe en un portátil es de los pequeños: escribe bien, resume bien, y se equivoca más cuando hay que pensar o saber algo raro. Pásale tus diez tareas del [capítulo 22](22-modelos.md) y lo ves en media hora.

:::{note} Con fecha: 25 de diciembre de 2026
Ollama ofrece también modelos que **no** se descargan: funcionan en sus ordenadores, y ahí sí sale lo que escribes. Se distinguen por el nombre, y [se pueden desactivar](https://docs.ollama.com/faq). Si lo has instalado para que no salga nada, míralo.
:::

### 6 · ¿Cuántas necesito?

Dos. Una **para lo de cada día**, la que tenga tu centro o la que ya usas. Y otra **para lo que no puede salir**, o para lo que tiene que enseñar de dónde lo saca.

Aprender bien una vale más que tener siete a medias. Casi todo lo que has aprendido en este libro sirve igual en la siguiente.

::::{div}
:class: afondo
### 7 · La cuenta de la memoria

Cada número ocupa unos cuantos bits, y ocho bits son un byte. Con $N$ números de $b$ bits, y una quinta parte más para trabajar:

```{math}
\text{memoria} \approx 1{,}2\cdot N\cdot\frac{b}{8}
```

Con 31.270 millones de números y 4 bits salen 18,8 miles de millones de bytes, que son **17,5 GB** de los que cuenta el ordenador (de 1.024 en 1.024). Es lo mismo que pone [la tabla de Google](https://ai.google.dev/gemma/docs/core) para ese modelo. Con 16 bits, 69,9: también.

Es una aproximación. Una conversación muy larga pide bastante más, y no todos los modelos guardan todos sus números con los mismos bits.

¿Y se nota el redondeo? De 16 bits a 8, casi nada. A 4, un poco. Es lo mismo que guardar una foto con menos calidad: hasta cierto punto no se ve, y a partir de ahí se ve de golpe.

El modelo de este libro tiene 1.857.867 números. Con 8 bits, **menos de 2 MB**. Por eso funciona dentro de la página.

### 8 · Cabe, pero ¿va rápido?

Para escribir **cada ficha** hay que pasar por los números del modelo. Cuantos más sean, más tarda.

Muchos de los grandes tienen un truco: están hechos de trozos, y para cada ficha solo usan unos pocos. Se llama **mezcla de expertos**. Mistral 5 Nano tiene 95.200 millones de números y [para cada ficha usa 6.700](https://docs.mistral.ai/models/mistral-5-nano). Tiene que **caber** como uno de 95.000 y **corre** como uno de 7.000.

Así que son dos preguntas distintas: cuántos tiene, para saber si cabe. Cuántos usa, para saber si vuela.
::::

:::{admonition} La misma idea en tres sitios
:class: seealso
| | El garaje | La cocina | La herramienta |
|---|---|---|---|
| Lo de dentro | El motor | La receta | El modelo |
| Lo que notas | Las puertas y el maletero | El local y el servicio | La memoria, los archivos, la búsqueda |
| Lo que se mira antes | El seguro y el carné | Los alérgenos | Datos, edad y permiso |
:::

## Conexiones

- En **economía**, que cueste irse de un sitio se llama *coste de cambio*. Por eso el botón de exportar se mira el primer día.
- En **música** hay un disco sin comprimir y un MP3. Guardar un modelo con 4 bits es la misma idea.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[
{"libro":"git","ruta":"/capitulos/permisos","texto":"Qué dejas tocar a una herramienta, y qué no."},
{"libro":"python","ruta":"/capitulos/bucles","texto":"Hacer lo mismo mil veces, sin pegarlo a mano."},
{"libro":"rust","ruta":"/capitulos/prestar","texto":"Quién tiene la memoria, y quién solo la mira."}
]}
```

## La grieta

Sabes qué familia te conviene. Y en casi todas hay una frase que no depende de ti: *«si el centro la autoriza»*, *«con permiso de sus padres»*, *«desde los 14»*.

¿Quién ha decidido eso? ¿Es una ley, es una empresa, es tu director?

¿Y lo que oíste en las noticias, que lo iban a cambiar?

## Ejercicios

1. **La familia.** Para cada trabajo, di cuál elegirías.
   - a) Preguntar dudas a los apuntes de todo un curso, y que enseñe la página.
   - b) Ordenar en una tabla 400 correos de clientes, con sus nombres.
   - c) Que treinta alumnos de 3.º de ESO practiquen inglés.
   - d) Buscar un título para una charla.

2. **Tres minutos.** Coge una herramienta que uses y busca su página de condiciones. Apunta la edad mínima, si entrena con lo que escribes y si se puede exportar.

3. **¿Cabe?** Tienes un ordenador con 32 GB. ¿Qué modelos del visualizador caben con 4 bits? ¿Y con 8?

4. **El mismo motor.** Dos aplicaciones usan el mismo modelo. En una contesta con lo que hay en tus documentos; en la otra, no. ¿Qué ha cambiado?

5. **El día que cierre.** Elige la herramienta que más uses. Si mañana no existiera, ¿qué perderías? ¿Qué puedes hacer hoy, en diez minutos, para no perderlo?

6. **¿Verdadero o falso?**
   - a) Si el modelo es el mismo, las dos aplicaciones contestan igual.
   - b) Un modelo en tu ordenador funciona sin internet.
   - c) Si no sale nada de mi ordenador, puedo tener los datos que quiera.
   - d) Con la mitad de bits, ocupa la mitad.

::::{div}
:class: afondo
7. **A mano.** ¿Cuánta memoria necesita un modelo de 8.000 millones de números con 8 bits? Da el resultado en miles de millones de bytes.

8. **Cabe y corre.** Un modelo tiene 422.100 millones de números y usa 24.100 para cada ficha. ¿Qué parte es? ¿Cabe en 128 GB con 4 bits?
::::

## Solucionario

1. a) **Un cuaderno con tus documentos.** b) **Un modelo en tu ordenador**, o la cuenta de la empresa si está autorizada para eso. c) **La cuenta del centro**, si está activada para su edad. d) **La que tengas a mano.**
2. Es abierta. Si alguna de las tres no la encuentras, **ya has aprendido algo de esa herramienta**.
3. Con 4 bits, los cinco primeros: hasta los de treinta mil millones, que ocupan unos 17 GB. Con 8, tres: los de treinta mil millones piden más de 33 GB, y no caben.
4. Lo de alrededor: una **busca** en tus documentos y **pega** lo que encuentra. El modelo no ha aprendido nada.
5. Es abierta. Lo más corriente: **exportar** las conversaciones que importan y guardar en un documento tuyo las peticiones que mejor te funcionan.
6. a) **Falso.** b) **Verdadero.** c) **Falso.** La protección de datos no habla de cables: también vale en tu disco duro. d) **Verdadero.**

::::{div}
:class: afondo
7. 1,2 · 8.000 millones · 1 byte = **9,6 miles de millones de bytes**. El ordenador dirá que son 8,9 GB.
8. 24.100 / 422.100 = **5,7 %**: más o menos, uno de cada dieciocho. Y no, no cabe: pide unos 236 GB.
::::
