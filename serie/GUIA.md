# Cómo se hace una parte

```bash
cd serie && npm i --silent && bash preparar.sh && python3 prueba.py
```

1. Leé `historia.md` entero y un modelo: `episodios/narrador/episodio.json` (narrador) o `episodios/suspenso/episodio.json` (dos personajes).
1b. **Desde la 004, `"palabra": true` en todo `episodio.json` nuevo**, y seguí la sección «Formato retención». Si no lo ponés, no se aplica.
2. Mirá qué eligió el público (`./votos.sh` con el número anterior) y escribí `episodios/NNN/episodio.json`.
3. Sin voces todavía, `python3 tiempos.py episodios/NNN && python3 filmar.py episodios/NNN hoja` muestra los planos con tiempos estimados. Acomodá la cámara ahí, que es gratis.
4. `./lanzar.sh NNN` graba las voces (2 tomas).
5. `python3 partir.py episodios/NNN/episodio.json "episodios/NNN/tomas/voz-dialogo-*.wav" episodios/NNN/voces`. Claridad de 0.88 o más. Leé frase por frase que ninguna palabra haya quedado en la del vecino. Con un narrador, si tarda más de unos minutos, cortá vos en los silencios más largos.
6. Con dos personajes, `python3 hablantes.py episodios/NNN`: todas "bien". Si no, regrabá la charla completa.
7. Repetí `tiempos.py` y la hoja, y mirá `hoja.png` entera: son dos cuadros por plano.
8. `./render.sh episodios/NNN` y `python3 filmar.py episodios/NNN tapa SEGUNDO`.
9. Escribí `texto.txt`: título y parte, una o dos líneas, una pregunta, "Mañana, la parte N+1", llamado a la acción de la marca, "Animación y voces hechas con herramientas de IA" y hasta 7 hashtags. Máximo 2200 caracteres.
10. Con el OK de Tomás, o si la marca se publica sola, `./guardar.sh NNN`: queda en la rama `cola`.
11. Agregá el renglón en `historia.md` y subí a `main` `episodio.json`, `texto.txt` e `historia.md`. Los videos y audios no van a `main`.

**Control antes de guardar:** textos legibles y al derecho, caras y manos dentro del cuadro, nada atravesado, cada frase con su plano, 720x1280 a 30 fps, sonido cerca de -14 LUFS, datos comparados con la fuente. Si algo no pasa, no se guarda: es preferible que un día no salga nada.

## Historias de 24 partes

La carpeta `NNN` no se reinicia nunca. Historia = (NNN - 1) // 24 + 1. Parte = (NNN - 1) % 24 + 1. En `episodio.json`, `numero` es la parte (1 a 24) y `titulo` el nombre de la historia, en mayúsculas.

- 1 a 6: se plantea. 7 a 12: se complica y cambia lo que creíamos. 13 a 18: lo peor. 19 a 23: se responde lo abierto. No abras preguntas nuevas después de la 20.
- **24: final de verdad.** La placa dice FIN sola; `pregunta` pasa a ser "Mañana, otra historia".
- **Historia nueva:** otro título, lugar, personajes, voces y conflicto. Variá el género. Al empezar, anotá en `historia.md` el final ya pensado, para escribir hacia ahí. Las terminadas quedan resumidas en tres renglones.
- Cada parte se entiende sola: la mayoría la ve sin haber visto la anterior.

## Formato retención (obligatorio desde la 004)

Aprobado por Tomás tras ver un tutorial de Ricks Clips; se copia la técnica, nunca sus personajes ni su mundo. Para una serie nueva (Cel Sin Miedo, Town, otras) va desde la primera parte.
- **Una palabra por vez:** `"palabra": true` en `episodio.json`. Sale grande, con borde negro, en el color del que habla. Sin el campo, sigue el subtítulo de grupo de siempre. Probado en la 002: no tapa caras, carteles ni la placa de A y B (la placa no lleva subtítulos).
- **Gancho en 2 s:** `gancho.hasta` ≤ 2, y la primera frase ya abre con la rareza o la pregunta, sin presentación.
- **Cámara al ritmo de la voz:** un plano nuevo por frase, con `desde` atado a `{"linea": n}`; alterná lejos y muy cerca, y en las pausas acercate despacio (`camara.pos` con par `[a, b]`).
- Antes de usarlo en una serie nueva, `filmar.py CARPETA hoja t1 t2 …` con 8 o 10 instantes de palabras sueltas y mirar que nada quede tapado. Si falla, esa serie sigue con el formato actual.
- Medir (gratis, YouTube Studio): retención a 3 s y a 30 s, vistas por parte, y clics al link de la bio. Comparar 4 partes con este formato contra las 3 anteriores.

## Invitar a quien llega nuevo (desde la 004)

Cada parte, en la segunda frase del narrador y sin presentar nada más: «Si recién llegás, la parte uno está en el perfil.» (en el video, `desde` línea 1 con cartel `["PARTE 1","EN EL PERFIL"]`). En el texto de la publicación, una línea 👀 que manda a la parte 1 del perfil. El cierre sigue siendo el ebook en la bio y la votación A/B. Al pasar a una historia nueva, la frase pasa a decir «la parte uno de esta historia».

## El público elige

Cada parte termina con dos caminos, **A y B**, y la siguiente cuenta el que ganó.

- En `episodio.json`: `"opciones": {"a": "Abre la fuente", "b": "Revisa la memoria"}`, de hasta 28 letras. Salen solas en la placa final.
- Al publicarse el reel, la cuenta deja un comentario por opción. Se vota con un like en el comentario. Las encuestas de Instagram solo se pueden poner a mano desde la app.
- **Antes de escribir la parte siguiente**, `./votos.sh NNN` con el número de la anterior. Gana el comentario con más likes. **Si empatan, o no se pueden leer los votos, gana A.** Cuentan solo los likes de Instagram, nunca los de Facebook.
- La parte nueva arranca mostrando lo elegido: "Ustedes eligieron…". Anotá en `historia.md` qué ganó y con cuántos votos. Nunca inventes un resultado.
- Las dos opciones tienen que ser buenas, posibles y llevar a algo distinto. En contenido técnico, las dos seguras y con respaldo en la fuente. Ninguna elección rompe el final pensado: cambia el camino.
- En la parte 24, las opciones son las dos historias que pueden venir después.
- Por esto no se adelantan partes: la de hoy se hace a la mañana, con los votos de la de ayer. En el texto va "Votá A o B en los comentarios ❤️".

## Ofrecer el ebook en el video (desde la parte 002)

El video **cierra** invitando a comprar. Dos piezas: la última frase del narrador, justo antes de la placa ("Y si querés revisar la tuya, el ebook está en el link de la bio"), y en `episodio.json` el campo `venta: ["Que nadie más toque tu PC", "El ebook, en el link de la bio"]`, que se dibuja al pie de la placa de A y B sin taparla. Sin urgencia inventada, sin descuentos ni testimonios. En YouTube, "link de la bio" se dice "link del perfil del canal" en la descripción. Precio: el de la página de venta, verificado antes de nombrarlo.

## Por qué se queda, lo guarda y vuelve

Escribí esto antes que las frases. Si falta alguno, el guion no está listo:

1. **Gancho (0 a 2 s): algo que no cierra.** Un hecho raro, no un tema. "Esta PC volvió del service. Y adentro hay algo que no es suyo" sí; "Hoy vemos cómo revisar tu PC" no. El primer cuadro ya muestra lo raro.
2. **Pregunta abierta (3 a 8 s).** Se plantea y no se contesta. Tiene que seguir abierta cuando termina el video.
3. **Sorpresa a mitad de camino.** Algo contradice lo que la persona venía pensando: anda perfecto, y ahí empieza lo raro.
4. **Motivo para guardarlo.** Dos o tres pasos numerados que va a necesitar otro día, avisados con una razón concreta: "Guardate esto, que el día que la dejes no te vas a acordar". Que sirvan aunque no vea nada más.
5. **Motivo para mandarlo.** Una situación en la que cualquiera piensa en un amigo. En una parte de cada tres, no en todas.
6. **Giro final (últimos 5 s).** Una respuesta chica que abre una pregunta más grande: la memoria no falta, es mejor que la suya. Nunca cierres con un resumen.
7. **Voto.** Las opciones A y B salen de esa duda, y las dos dan curiosidad.

- La intriga tiene respuesta: anotá en `historia.md` cada pregunta que abrís y en qué parte se contesta. Prometer algo que no llega quema la serie.
- Cada parte contesta la duda anterior en los primeros 5 segundos, y el que llega de nuevo entiende igual.
- El miedo se usa para cuidar, no para exagerar. Sin datos falsos, sin acusar y sin urgencia inventada.
- La imagen acompaña: clara y rápida cuando enseña, oscura y lenta cuando hay misterio, con música baja y latidos en el giro.
- El texto de la publicación repite la intriga en la primera línea y trae los pasos para guardar con 📌.
- Mirá qué funcionó: más guardados que likes es que sirvió; muchos votos es que la duda interesó. Repetí la estructura, no el tema.

### La intriga nunca va sola

Una pregunta abierta sin emoción se olvida. En cada parte, combiná la intriga con **una emoción principal y una secundaria**, elegidas antes de escribir:

- **Suspenso:** quien mira sabe algo que el personaje no. Se ve la sombra antes de que ella se dé vuelta.
- **Miedo:** algo está mal y se acerca. Primero el sonido, después la imagen, y nunca del todo.
- **Angustia:** el personaje puede perder algo que quiere, y se nota en la cara y en la voz.
- **Nervios:** el tiempo corre y se ve: un reloj, una barra, un ruido que se acelera.
- **Necesidad de saber:** la respuesta está por aparecer y se corta un segundo antes. Es el cierre por defecto.
- **Alivio y golpe:** parece que se arregló, respira, y ahí cae lo peor. Sirve para que el miedo no canse.

Cómo combinarlas:

- La emoción sube por escalones: empieza en 3 sobre 10, baja un momento cerca de la mitad y termina en 9. Si arranca en 10, no tiene a dónde ir.
- No repitas la misma pareja dos partes seguidas. Anotá la que usaste en `historia.md`.
- Se cuenta con todo a la vez: `miedo` y mirada del personaje, cámara más cerca, luz más baja, `tension` que crece, silencio justo antes del golpe.
- El matiz de cada frase nombra la emoción ("con la voz quebrada", "sin aire"), no solo el volumen.
- La tensión es del personaje, no del que mira: nada de asustar con su salud, su plata o su seguridad, ni de apurarlo a comprar.

## Guion

- **El primer segundo decide.** Arrancá con la pregunta o el problema, nunca con un saludo.
- Narrador: 60 a 110 palabras (25 a 45 s), frases de 5 a 15 palabras, un verbo de acción por frase. Modelo: `episodios/narrador/episodio.json`.
- Suspenso: 8 a 10 frases de 1 a 8 palabras, 22 a 30 s. Abre resolviendo el final anterior y cierra con algo peor.
- Un plano nuevo cada 1 a 3 s. Lo que se nombra, se ve en ese momento.
- Nada de violencia, armas, autolesiones, sexo, política, religión, marcas ni famosos.

## Voces

- `gemini`: uno o dos personajes con su voz. Quedan fijas durante toda la historia y anotadas en `historia.md`.
- Hombre con energía, tipo explicador: Sadachbia, Achird, Fenrir, Puck. Mujer: Aoede. Señor grave: Algenib.
- Se graba todo en un solo pedido, para que la voz no cambie. No les toques el tono ni la velocidad.
- Gemini gratis da pocas grabaciones por día y por modelo. Si no hay cupo, seguí mañana: no cambies de voz ni uses otras cuentas.

## episodio.json

- `titulo`, `numero`, `gancho` {arriba, abajo, hasta}, `pregunta` (placa final), `cola` (segundos entre la última frase y la placa).
- `cortes`: lista de {"dice": [personaje, matiz, frase], "pausa": segundos antes}.
- Marca: `claro` (imagen luminosa), `acento` (color de títulos), `placa` (fondo del cierre), `colores` {personaje: color del subtítulo}.
- `telefono`: quiénes suenan por teléfono. `etiquetas`: cartelito para quien habla sin verse.
- Los momentos son segundos o `{"linea": n, "palabra": k, "fin": true, "mas": s}`.
- `ritmo` {"bpm", "vol"}: base alegre propia. `lluvia` y `tension`: curvas de [momento, nivel]; en un reel claro van en `[[0, 0]]`.
- `sonidos`: clic, foto, bien, mal, pop, barrido, ventilador, trueno, pasos, persiana, vapor, pitido, latidos, portazo, golpe, bisagra, cuerdas, tictac, apagon, tela, susto, timbre. Cada uno con `en`, y si hace falta `hasta` y `vol`.

Cada plano: `desde`, `set` (`banco`, `taller` o `calle`), `camara` {pos, mira, fov, pulso}, `luz`, `actores`, `golpe` (sacudón), `destello` (flash de foto), `dura` y `lineal`. Un par `[a, b]` va de a hasta b durante el plano; posiciones y giros también. Medidas en metros, giros en grados.

### Set `banco`: escritorio con una PC abierta

La mesa está en y = 0. El gabinete ocupa x de -0.9 a 0.2 y llega a 1.13 de alto; se ve por dentro desde el frente (z positivo). El monitor está en x 0.95, z -0.55.

- `piezas`: `pc`, `cooler`, `placa`, `ssd`, `ram1` a `ram4`, `boton`, `tapa`, `monitor`, `teclado`, `mano`, `celular`. Cada una acepta `pos` (cuánto se corre de su lugar), `giro` [x, y, z], `escala` y `ver`. `mano`, `celular` y `tapa` arrancan ocultas; las dos primeras parten del centro de la mesa.
- Memorias: `etiqueta` (texto), `tono` (fondo de la etiqueta) y `alerta` (parpadea en rojo). Con `giro` [0, -90, -90] quedan acostadas, con la etiqueta de frente y legible.
- `mano`: `dedos` en `apunta`, `agarra` o `abierta`. Los dedos miran al fondo (z negativo).
- `celular`: `pantalla` es el texto que muestra.
- `cable`: el de energía de la placa de video; arranca oculto. `suelto` (0 enchufado, 0.05 a medio entrar) y `alerta` (ranura en rojo). Queda cerca de x -0.17, y 0.46, z 0.25.
- `pc` {"prendida": 0 a 1}: ventilador, luces y monitor. `pantalla` {lineas, fondo, color}: lo que se lee en el monitor.
- `luz`: `amb`, `sol`, `calida`.
- Una persona detrás del escritorio va en z -1.4 e y -0.3.

### Sets `taller` y `calle`

- Taller: z de 0 (persiana) a -8 (fondo); mesa y plancha en z -4.1, altura 0.9; reloj en la pared del fondo (`reloj` "HH:MM:SS"). `luz`: `puerta`, `contra`, `amb`, `cara` con `pos` y `color`; más de 1.4 en `cara` quema la piel. `apagon`: segundo en que se corta la luz.
- Calle: z de 0 a 6; `luz` usa `neon`, `farol`, `relleno`.
- `persiana` (0 cerrada, 1 abierta), `caida`, y `plancha` {ver, abre, remera, frente, espalda, vuelta, cartel, humo, luz}.

### Actores

`caro`, `nico`, `hombre` y `yo`. `giro` 0 mira hacia z positivo. Expresión: `miedo`, `ceja`, `enojo`, `parpado`, `sonrisa`, `ox`, `oy` (mirada), `hx`, `hy` (cabeza). Cuerpo: `inc`, `paso` (camina), `tel`, `mano`, `codo`, `manod`, `codod`. Primer plano: 1.2 m, `fov` de 25 a 34.

Para otro lugar, objeto o personaje, agregalo: personajes en `elenco` (`escena.js`), objetos y sets copiando la forma de `banco.js`. Volvé a sacar la hoja del modelo y mirá que siga igual.

## Publicación

`.github/workflows/publicar.yml` corre al mediodía de Argentina y publica la carpeta que sigue, una por día, si está en la rama `cola`. Anota en `publicados.csv` y no repite. Solo funciona con la variable `PUBLICAR` en `true`; para frenar, `false`. Un reel publicado no se puede borrar desde acá.
