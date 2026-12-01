---
name: profesion-inmobiliaria
description: El día a día de una inmobiliaria o corredor con su asistente: fichas de propiedades que venden, respuestas a consultas de portales y WhatsApp, coordinación y confirmación de visitas, seguimiento de interesados, informes al propietario, documentación para una operación en borrador, administración de alquileres (vencimientos, actualizaciones, reclamos de inquilinos). Se activa con empezar cuando la profesión es inmobiliaria.
---

# Inmobiliaria: ninguna consulta sin respuesta, ninguna visita sin confirmar

El negocio inmobiliario se pierde en la velocidad de respuesta: el interesado que escribe a tres inmobiliarias se queda con la que contestó primero y mejor. El asistente responde lo repetido, coordina visitas, sigue a cada interesado y le informa al propietario.

## Qué necesito saber de tu negocio (lo pregunta `empezar`)

- Qué hacés: ventas, alquileres, administración, tasaciones, emprendimientos.
- Zonas y tipo de propiedades.
- Honorarios y comisiones según la práctica y la ley de tu lugar, y qué paga cada parte.
- Qué documentación pedís para alquilar (garantías, ingresos) y para vender (títulos, deudas).
- Los portales donde publicás y por dónde entran las consultas.
- Cuántas consultas por semana y cuántas visitas terminan en operación.

## Lo de todos los días

| Tarea | Cómo lo hace el asistente |
|---|---|
| La ficha de una propiedad | Pedido 1: título, descripción que vende, datos duros, qué fotos sacar |
| Consultas de portales y WhatsApp | `whatsapp/mis-respuestas.md`: disponible, precio, expensas, requisitos, coordinar visita |
| Visitas | Confirmación el día anterior; después de la visita, el mensaje de seguimiento |
| Seguimiento de interesados | `clientes-privado/seguimiento.csv` con `proximo_paso`; el aviso de la mañana trae a quién escribirle |
| Informe al propietario | Pedido 3: consultas, visitas, qué dijo la gente, qué ajustar |
| Documentación | Pedido 4: la lista de lo que falta y el mensaje al cliente |
| Alquileres | Vencimientos y actualizaciones en `cobros.csv`; reclamos de inquilinos con la respuesta tipo y el aviso al propietario |
| Tasación | Pedido 5: la estructura del informe con comparables que vos cargás |

## Pedidos listos

**1 · Ficha de la propiedad**
> Armá la ficha de [tipo de propiedad] en [zona]: datos duros [m², ambientes, antigüedad, orientación, expensas, estado], y lo que no está en la planilla [luz, vista, barrio, qué tiene cerca]. Escribí: 1) un título de hasta 60 caracteres que diga lo mejor primero, 2) la descripción para portales (120 a 180 palabras, para quién es, cómo se vive ahí, sin adjetivos huecos), 3) la versión corta para WhatsApp, 4) la lista de 10 fotos que hay que sacar y en qué orden mostrarlas. Sin inventar nada.

**2 · Responder a un interesado**
> Un interesado pregunta «[pegar, sin su nombre]» por [propiedad]. Respondé en 4 renglones: la respuesta concreta (disponibilidad, precio, expensas, requisitos de la ficha), una pregunta para calificar (para cuándo, cuántas personas, qué garantía) y la propuesta de visita con dos opciones de horario.

**3 · Informe al propietario**
> Con estos datos de las últimas 2 semanas [consultas, visitas, comentarios de los visitantes, precio de propiedades parecidas], armá el informe para el propietario de [propiedad]: qué pasó en números, qué dijo la gente (agrupado, sin nombres), cómo está el precio contra el mercado, y una recomendación concreta (mantener, ajustar precio, mejorar fotos, pequeños arreglos). Tono honesto y respetuoso, una página.

**4 · Documentación para una operación**
> Para [alquiler / venta] de [tipo de propiedad] en [jurisdicción], armá la lista de documentación que se pide habitualmente a cada parte, y el mensaje para pedírsela al [inquilino / comprador / propietario] con plazos. Lo que dependa de normas locales dejalo [entre corchetes] para que lo verifique.

**5 · Estructura de tasación**
> Armá la estructura de un informe de tasación para [propiedad]: descripción, método (comparables, con la tabla para que cargue [N] propiedades similares con sus datos), ajustes, valor sugerido con rango, y supuestos. Lenguaje claro para el propietario. Los números los cargo yo.

**6 · Reclamo de inquilino**
> Un inquilino reporta «[problema, por ejemplo: pérdida de agua]». Redactá: 1) la respuesta al inquilino (qué se va a hacer y cuándo), 2) el aviso al propietario con la propuesta (quién paga según el contrato, presupuesto necesario), 3) el mensaje al proveedor si hace falta. Tono resolutivo.

## Mensajes típicos

- **Consulta de portal:** «¡Hola! Sí, [propiedad] está disponible. [Precio / alquiler], expensas [monto], [requisito principal]. ¿Para cuándo lo necesitás y cuántas personas serían? Puedo mostrártelo [día y hora] o [día y hora].»
- **Confirmar visita:** «Te confirmo la visita a [dirección] mañana [día] a las [hora]. Nos encontramos en la puerta. Si no llegás, avisame por acá.»
- **Después de la visita:** «¿Qué te pareció [propiedad]? Si te interesa, te paso los requisitos para reservarla; si no, contame qué buscás y te aviso cuando entre algo así.»
- **Vencimiento de alquiler:** «Hola [nombre], te recuerdo que el alquiler de [mes] vence el [día]. Monto: [monto]. Formas de pago: [ficha].»
- **Actualización:** «Según el contrato, a partir de [mes] el alquiler se actualiza a [monto] ([índice o cláusula]). Te adjunto el detalle.»

## Lo que no se hace

- **Nunca inventar datos de una propiedad** (m², expensas, antigüedad, estado): lo que falta se pregunta o queda en blanco.
- **Honorarios, comisiones, garantías y contratos** siguen la ley y la práctica de tu lugar; lo que el asistente redacta es borrador y lo revisa el corredor o el escribano.
- No se promete una propiedad a dos interesados; la reserva es un proceso tuyo.
- Datos de inquilinos, propietarios y garantes solo en `clientes-privado/`.
- Publicidad: sin fotos de otras propiedades, sin «oportunidad única» si no lo es, sin discriminar en los requisitos (lo que la ley prohíbe, prohibido).

## Esta semana

Cargá en `seguimiento.csv` a todos los interesados vivos con su próximo paso. El aviso de la mañana te dice a quién escribirle cada día.
