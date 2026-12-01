---
name: ebook-de-cero
description: Crea una guía, un ebook o un material descargable de punta a punta, con paradas para aprobar: brief, investigación, oferta, índice, texto completo escrito por el asistente, estética y tapa, PDF, bonos, página de venta y entrega. Usala cuando digan «armá una guía de X», «quiero vender un ebook», «hacé el PDF de X», «seguimos con [guía]». Sirve para vender (un producto digital) o para regalar (el imán de clientes de tu página).
---

# Un ebook de cero, con paradas

El asistente escribe todo el texto; una herramienta de imágenes dibuja la tapa y las ilustraciones; un script arma el PDF. Vos aprobás en cada parada. **De a uno primero:** una muestra, el OK, y recién el resto.

## Lo que no se negocia

- **Ninguna parada se saltea**, ni con «seguí sin parar». Si querés saltear una, lo decís con su código («P4 la salteo»).
- **Una sola parada abierta por libro.** Cada mensaje repite el libro, el código y qué se aprueba.
- **Todo avance queda en `trabajos/<libro>/estado.md`**: tabla de fases con semáforo, decisiones vigentes (máximo 15 líneas) y bitácora. Es lo que permite retomar.
- **Nada inventado:** datos con fuente, sin cifras de compradores, sin testimonios falsos. Lo que promete la tapa (cantidad de páginas, prompts, recetas) se cuenta en el PDF final.
- **Un solo género y un solo registro** por libro.
- Lo rechazado no se borra: va a `trabajos/<libro>/descartados/`.

## El recorrido

| Paso | 🛑 | Qué se manda | Con qué |
|---|---|---|---|
| Brief | P0 | 8 a 10 líneas: tema, para quién, promesa, largo, idioma, marca, para vender o regalar; hasta 3 preguntas | `brief-angulo-oferta` Paso 1 |
| Investigación | P1 | Qué existe del tema (3 competidores, 3 libros reales, qué elogian y qué critican los lectores), 2 o 3 nombres, el ángulo recomendado | `investigacion-y-contenido` Paso 1 y `brief-angulo-oferta` |
| Oferta e índice | P2 | Índice en 10 a 15 líneas, cada bono en una línea, el modo (versión corta de prueba o libro completo), el precio si se vende | `brief-angulo-oferta` Pasos 4 y 5 |
| Contenido | P2B | El «megaprompt»: qué vende el libro y qué no, lo prohibido, lo obligatorio, estructura, cómo se escribe | `investigacion-y-contenido` Paso 3 |
| Texto | PILOTO | Un capítulo completo de muestra en PDF simple. Con el OK, el resto sin frenar | El asistente escribe; subagentes por capítulo si es largo |
| Revisión | sin parada | «Revisé 12 capítulos: 0 palabras prohibidas, 0 cambios de registro, 3 datos verificados con fuente» | Grep sobre los `.md` + el `traductor-nativo` si es otro idioma |
| Paleta y tapa | P3 | Una sola imagen con 3 opciones A, B, C y una línea por opción; después la tapa elegida con su miniatura chica (como se ve en un celular) | Herramienta de imágenes; `tapas-y-mockups` |
| PDF | PDF | El PDF (si pesa menos de 50 MB) y una hoja con todas las páginas en miniatura | `herramientas/armar_pdf.md` (Markdown → HTML → PDF con el navegador) |
| Bonos | BONO | El bono 1 de muestra; con el OK, el resto | Mismo método, más corto |
| Página de venta | L | Si se vende: `landing-de-venta` | |
| Entrega | FINAL | Dónde queda el archivo final, cómo lo recibe el cliente, el link probado sin sesión | `herramientas/entrega.md` |

## Cómo se escribe el texto

- **Un `.md` por capítulo** en `trabajos/<libro>/texto/`, con el megaprompt al lado. Cada página o sección funciona sola; una idea por sección.
- **Registro:** el de la ficha o el del mercado (voseo, tuteo neutro o castellano de España). Nunca mezclados.
- **Lo verificado, con fuente y fecha.** Herramientas, apps, planes y precios de terceros cambian: se miran en el sitio oficial el día que se escribe y se anota la fecha. Lo que vence en meses no se enseña.
- **Sin precios ni montos con moneda** adentro del libro (envejecen), salvo que el libro sea sobre eso.
- **Prohibido** lo que el megaprompt prohíbe (en salud, plata o cuerpo: curas, kilos, plazos garantizados). **Obligatorio** el descargo donde el megaprompt lo pide.
- **Cada capítulo se revisa contra el megaprompt** antes del PDF: Grep de las palabras prohibidas, del otro registro («vos» en un libro neutro), de los números prometidos.

## El PDF (sin diseñador)

1. Markdown → HTML con un CSS del libro (tipografía legible, 11 a 12 puntos, márgenes anchos, títulos con la paleta, recuadros para prompts o consejos).
2. HTML → PDF con el navegador en modo sin ventana (`chrome --headless --print-to-pdf`), con la tapa como primera página a sangre.
3. Índice con número de página y marcadores. Número de página puesto al armar, nunca «quemado» en una imagen.
4. Verificar: que el PDF abra, que cada capítulo esté, que el total de páginas y de prompts coincida con lo que dice la tapa.

`herramientas/armar_pdf.md` tiene el paso a paso y el CSS base para que el asistente escriba el script en tu carpeta (son 60 líneas de Python con lo que trae tu computadora más el navegador).

## Si es para regalar (imán de clientes)

El mismo recorrido, más corto: 10 a 20 páginas, un solo tema, un solo resultado («la lista de 7 cosas que revisar antes de…»). P0, P2, PILOTO, P3, PDF, FINAL. La entrega: el link del PDF detrás de un formulario con el correo (tu herramienta de correo lo hace) o directo por WhatsApp.

## Tiempos para avisar de entrada

- Guía de unas 60 páginas de texto, con tapa y PDF: un día de trabajo del asistente si las respuestas llegan rápido.
- Con ilustración por página: 2 o 3 días y cientos de imágenes (cada una se revisa a tamaño completo).
- El cuello de botella es la espera en las paradas, no la producción: tarjetas cortas, una decisión por mensaje.

## Retomar

«seguimos con [libro]» → leer `estado.md`, poner la tabla al día y mandar la tarjeta: qué está hecho, qué parada está abierta, qué se necesita.
