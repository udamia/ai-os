---
name: quiz-funnel
description: Arma un quiz de venta (15 a 25 pantallas que diagnostican y terminan en tu oferta) o un quiz que califica (8 a 12 preguntas y después la página), con el guion de pantallas, las imágenes, la oferta alineada y la medición por etapa. Usala cuando digan «armá un quiz», «un test para mi página», «pasalo a quiz», «dónde se cae la gente del quiz», «medí el quiz». Primero valida con una página simple; el quiz multiplica, no salva.
---

# Quiz funnel

Un quiz convierte mejor que una página cuando el problema del cliente «se diagnostica» (¿qué tipo de piel tenés?, ¿qué te traba con la computadora?, ¿qué régimen te conviene?), el producto se explica dentro del quiz y el precio es bajo. Si no se cumplen las tres, es una página con preguntas, y conviene `landing-de-venta`.

## Las dos arquitecturas

| Método | Cuándo | Pantallas |
|---|---|---|
| **1 · El quiz vende** | Se explica dentro del quiz y el precio es bajo | 15 a 25, directo a la oferta y al botón de pago o de WhatsApp |
| **2 · El quiz califica** | Servicio a medida, precio alto, hace falta hablar | 8 a 12 preguntas y después una página o el WhatsApp con el resultado |

Default: 1 si vendés algo digital o estándar; 2 si vendés un servicio profesional.

## Paradas

| 🛑 | Qué se aprueba | Qué se manda |
|---|---|---|
| Q0 💲 | Brief de la oferta: qué, a quién, precio, qué NO se promete, la voz | El brief en el mensaje (`brief-angulo-oferta`) |
| Q1 | El ángulo, con la voz del cliente y el desarme de un quiz que ya funciona en tu rubro | 5 líneas y el archivo |
| Q2 | El guion de pantallas, en texto | `trabajos/<quiz>/guion.md` |
| Q3 | Las pantallas vistas a ancho de celular, por movimiento | Capturas o PDF |
| Q4 | Las imágenes de las opciones: una de muestra, después todas | Imagen y hoja |
| Q5 💲 | La oferta alineada con el pago: nombres, bonos, garantía y precio iguales en el quiz y en el checkout | Tabla corta |
| Q6 | La prueba de punta a punta | Acta con 🟢 y 🔴 |
| Q7 | Publicar | Con orden explícita |

## Los siete movimientos del guion (el orden manda, no el número de pantallas)

1. **Entrada:** la promesa del anuncio repetida en la pantalla 1 («Descubrí en 2 minutos qué…»). Un botón «Empezar».
2. **Segmentación:** 1 a 3 preguntas de quién es (edad, situación, profesión). Una pregunta mental por pantalla, máximo 6 opciones, cada opción con una imagen suelta.
3. **Dolores:** 3 a 5 preguntas sobre lo que le pasa. Después de cada 3, una pantalla corta de alivio («Tranquilo: el 70 % de los que responden esto están igual, y tiene solución»). Nunca afirmar nada médico ni personal como diagnóstico real.
4. **Deseo:** 1 o 2 preguntas de a dónde quiere llegar.
5. **Autoridad y prueba:** solo con credenciales verificables y testimonios reales con permiso. Sin eso, se omite.
6. **Carga y diagnóstico:** una pantalla «ordenando tus respuestas» (nunca «analizando»: no es un análisis clínico), y el resultado con nombre propio («Tu perfil: el organizado que se traba con la tecnología»), que se explica como derivado de las respuestas.
7. **Oferta:** qué incluye, para qué perfil, el precio leído de tu checkout (no escrito a mano), garantía, un solo botón.

Copy: una sola cifra de prueba social y real; sin emojis en autoridad, diagnóstico y precio; un solo registro; género según la respuesta si el idioma lo pide.

## Técnica (lo que hace que ande)

- Cada pantalla con un solo botón de avance. Dos mecanismos de avance saltean pantallas.
- Las respuestas se guardan en la sesión del navegador y el resultado se calcula con ellas, no al azar.
- **El precio se lee de la página de pago**, no se escribe en el quiz: así cambia en un solo lugar.
- Los parámetros del anuncio (de dónde vino) se pasan al botón final: sin eso no sabés qué anuncio vendió.
- Imágenes de las opciones: fotos sueltas sin texto ni interfaz, subidas a donde esté alojado el quiz, nunca enlazadas desde otro sitio.
- Si lo armás con una herramienta de quizzes (hay varias sin código), seguí su constructor; si lo arma el asistente en HTML, un archivo por pantalla y una prueba automática que recorre todos los caminos.

## Q6 · La prueba antes de publicar

- Recorrer el quiz entero por 3 caminos distintos en el celular: ningún error, ningún botón muerto, el resultado cambia con las respuestas.
- Pantalla de precio: el número correcto y en la moneda del país; con nombre con tilde y comillas en los campos; volver atrás y recargar no rompe nada.
- Compra o envío de prueba real de punta a punta (con tu propia tarjeta o un cupón del 100 %).

## Medir e iterar (lo que casi nadie hace)

| Etapa | Meta orientativa |
|---|---|
| Entra → empieza | ≥ 60 % |
| Completa el quiz | ≥ 50 % |
| Deja el correo (si se pide) | ≥ 40 % de los que terminan |
| Resultado → botón de pago | ≥ 25 % |
| Pago → compra | ≥ 10 % |

Reglas de decisión, en orden: se optimiza venta por visita, no completación · cae en la pantalla 1 → se reescribe la 1 · cae a la mitad → esa pregunta sobra · completación alta y ventas bajas → diagnóstico y oferta · del correo a la compra menos del 3 % → la oferta, no el tráfico. **Una variable por prueba**, anotada en `trabajos/<quiz>/pruebas.csv` (fecha, qué A, qué B, métrica, resultado, decisión). Esperar 2 o 3 días de tráfico antes de tocar.
