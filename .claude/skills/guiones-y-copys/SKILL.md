---
name: guiones-y-copys
description: Escribe guiones de video corto (anuncios, reels) por tramos de hasta 10 segundos y los textos de anuncio (texto principal, título, descripción), a partir de un ángulo validado y con la voz del cliente. Usala cuando digan «escribí el guion», «hacé los copys», «el texto del anuncio», «5 copys de X», «ganchos nuevos», «pasá este guion a [registro o idioma]», «revisá este guion». Deja todo en trabajos/ y nunca pone el precio en el video.
---

# Guiones y copys

Un video que vende es corto, habla como la gente y cuenta la transformación. Esta Skill escribe el guion por tramos, los carteles y el texto del anuncio. El ángulo no se inventa acá: viene de `brief-angulo-oferta` (o del anuncio que ya te vende).

## Qué entra

| Código | Pedido | Sale |
|---|---|---|
| G1 | Los guiones de una tanda (3 a 5 videos) | `trabajos/<producto>/guiones.md`, una tabla por video |
| G2 | El texto del anuncio de piezas nuevas | texto, título y descripción, listos para pegar |
| G3 | Pasar un guion o copy a otro registro o idioma | la versión nueva, revisada por el `traductor-nativo` |
| G4 | Revisar un guion escrito por otro | el checklist con lo que falla |

## Lo que no se negocia

1. **Cada producto copia su propio ganador.** Si ya tenés un video que vendió, su estructura es el molde; no una plantilla genérica. «No me hagas caso a mí: hacele caso a lo que vende.»
2. **Ángulo y formato validados**, sin repetir entre los videos de una tanda. Cambiar solo el gancho no es un video nuevo.
3. **Sin precio** en la voz, los carteles ni el texto del anuncio. El precio vive en la página.
4. **CTA exacto al final y nada después:** «Tocá el botón de abajo para [lo que pasa]» (en tuteo: «Toca»). Si sobra tiempo, la IA de video rellena con frases propias: el guion termina ahí.
5. **Un solo registro por pieza:** voseo, tuteo neutro o castellano de España. Nunca mezclados.
6. **Nada inventado:** sin cifras de ganancia, sin contadores, sin «miles de personas» si no es real. Lo que el guion cita (una función, una página, un resultado) tiene que existir en el producto.
7. **No afirmes la situación de quien mira** («vos que estás endeudado»): las plataformas lo rechazan. El dolor se cuenta en general, en tercera persona o en primera del personaje.
8. **Vibración alta:** «cuidando cada peso», nunca insultos ni humillación.

## G1 · El guion por tramos

### Paso 1 · Leé el molde

- El video ganador del producto (transcripción con `transcribir-video`, cuadros clave) o, si no hay, los 3 ganadores de la competencia que más tiempo llevan pautando.
- El brief y la voz del cliente (`brief-angulo-oferta`): el gancho y la objeción salen de una frase [V] casi textual.
- El producto: cada cosa que se nombre se verifica.

### Paso 2 · Las medidas

- **Tramos de hasta 10 segundos** (lo que generan las IA de video por toma): **28 a 31 palabras por tramo** en español hablado natural; en portugués, hasta 23. Con menos, la IA rellena; con más, habla cortado.
- Total: 90 a 120 palabras en 25 a 35 segundos. Un video de 10 segundos también vende.
- **Números en letras en lo que se dice** («sesenta y dos años») y en cifras en el cartel.
- **Frases enteras por tramo:** cortá donde una persona haría una pausa, no cada 5 palabras.

### Paso 3 · La estructura (si no hay molde propio)

Las cinco que más se repiten en los videos que venden, para nombrar la fila de la tanda:

| Molde | Estructura |
|---|---|
| **Testimonio con profesión** | «Soy X, [profesión]» → recomendación → 2 o 3 tareas concretas que resolvió → objeción («gente como yo, que no es de la computadora») → facilidad → CTA |
| **Contraste injusto** | Dos personas, mismo problema, una tarda una tarde y otra 10 minutos → qué usa la segunda → CTA |
| **Creencia que frena** | «Yo pensaba que esto no era para mí» → el día que probó → resultado → CTA |
| **Error que sale caro** | Lo que pasa cuando se hace mal (en general) → no fue tu culpa → cómo se evita → CTA |
| **Valor primero** | Un consejo útil completo en 15 s → «esto es una de las 40 cosas que trae…» → CTA |

En los videos que venden suelen aparecer tres cosas: la objeción de habilidad muerta («sin saber nada, siguiendo los pasos»), la transformación y el método (no la lista de características), y la voz en primera persona o segunda directa, nunca corporativa («en nuestra empresa ofrecemos…» no va).

### Paso 4 · Escribir

La tabla de cada video:

```
## <PRODUCTO · ángulo · formato · registro>
Ángulo: <una línea> · Sale de: <ganador propio / competidor / voz del cliente> · Voz: <edad, sexo, tono, acento>

| Tramo | Dura | Dice (texto exacto) | Palabras | Cartel arriba | Se ve |
|---|---|---|---|---|---|
| T1 gancho | 10 s | ... | 29 | ... | persona selfie |
| T2 | 10 s | ... | 30 | ... | producto + persona chica |
| T3 cierre | 10 s | ... Tocá el botón de abajo para descargarla. | 28 | TOCÁ EL BOTÓN DE ABAJO 👇 | persona |

Citado del producto: <qué> → <dónde está>
```

- **El gancho (0 a 3 s)** frena el dedo: una frase [V] de la voz del cliente, una afirmación concreta, un contraste a la vista. Nada de logo ni presentación en los primeros 3 segundos.
- **La columna «Cartel arriba» lleva solo el texto literal que se va a ver.** Tamaño o énfasis van en «Se ve» (si escribís «GIGANTE» para indicar tamaño, la IA lo dibuja).
- **Te fuiste de mercado** si aparecen «emprendedor», «escalar», «libertad financiera» en un producto cuyo público no habla así.
- La misma descripción de voz y de persona en todos los tramos del mismo video.

### Paso 5 · Control antes de entregar

Checklist de la sección final, una por video. Lo que no se pudo escribir se declara con el motivo; no se pierde en silencio.

## G2 · El texto del anuncio

- **Primero mirá qué copy vende hoy** en ese producto. Si hay uno, se parte de ese (releído contra la oferta de hoy). Si no, la fórmula:
  - Primera línea: el nombre del producto como orden + un beneficio, antes del «ver más». Nada tibio ni preguntas tipo «¿querés…?».
  - El problema contado en general (la tarde que se va, la plata que se la lleva otro), nunca afirmando algo de la persona.
  - La solución con lo que trae de verdad: lista ✅, los regalos, el total.
  - La línea de confianza: «💳 Pago único · ⚡ Lo recibís al instante · 🛡️ Garantía de 7 días» (adaptada a tu oferta real).
  - Cierre: «👉 Tocá el botón de abajo para…».
- Título: hasta 40 caracteres. Texto principal: el gancho dentro de los primeros 125.
- **Cuidados:** sin precio; sin `**` (las plataformas no los formatean); urgencia solo real; prueba social solo con número real; sin tics de IA («No es X, es Y», «¿El resultado?», «al siguiente nivel»); las variantes de una tanda no arrancan igual.
- **El link del anuncio** es la página de venta, no la descarga.

## G3 · A otro registro o idioma

- Voseo → tuteo: tenés → tienes, tocá → toca, tené → ten, vení → ven. «Cada peso» → «hasta el último centavo».
- Si existe una versión ya hecha en ese registro, se usa literal.
- «Gallego» es castellano de España (tuteo, «pulsa», «ordenador»); neutro es latino sin modismos.
- Se adapta lo que no es texto: monedas, nombres, ciudades, herramientas que se usan allá.
- Lo revisa el `traductor-nativo`; el género de «guía», «curso» coherente en todo el video.

| Idioma | Trato | CTA hablado |
|---|---|---|
| Argentina | vos | Tocá el botón de abajo para descargarla. |
| Neutro | tú sin modismos | Toca el botón de abajo para descargarla. |
| España | tú | Pulsa el botón de abajo para descargarla. |
| Inglés | you | Tap the button below to download it. |
| Portugués (BR) | você | Toque no botão abaixo para baixar. |

## Checklist (se tilda por video)

- [ ] Ángulo con su fuente; ninguno repite otro de la tanda.
- [ ] Estructura del ganador del producto (o uno de los 5 moldes, dicho cuál).
- [ ] 28 a 31 palabras por tramo de 10 s; números en letras.
- [ ] Gancho en 3 s, de una frase real del cliente; sin logo al principio.
- [ ] Objeción de habilidad muerta; transformación y método; voz nunca corporativa.
- [ ] Cada promesa existe en el producto. Nada inventado.
- [ ] Carteles con el texto literal; CTA exacto al final y nada después.
- [ ] Sin precio, sin «pago único» ni «al instante» en el video (sí en el texto del anuncio).
- [ ] Un solo registro. Nada que afirme la situación de quien mira.
- [ ] Copy: nombre + beneficio en la primera línea, sin precio, sin `**`, link a la página.
