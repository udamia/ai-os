---
name: traducir-libro
description: Traduce una guía, un ebook o un documento largo que ya está aprobado a otro idioma, adaptado al país (leyes, nombres, apps que no están, sin precios), por tramos con glosario, con control mecánico, revisión de un editor nativo, tapa en el idioma y PDF. Usala cuando digan «traducí [guía] al [idioma]», «pasá el documento a inglés», «hacé la versión para [país]», «tapas en [idioma]». Dos caminos: PDF de texto con tapa (rápido, para probar un mercado) o edición ilustrada página por página.
---

# Traducir un libro o documento

Traducir no es pasar palabras: es que una persona de ese país lo lea como si se hubiera escrito ahí. Por eso hay glosario, adaptación al país, control mecánico y un editor nativo que revisa.

## Paso 0 · 🛑 TL0 · Brief (una pantalla)

1. **Qué se traduce, a qué idioma, para qué país.** El mismo idioma cambia por país (portugués de Brasil o de Portugal; español de México o de España).
2. **El camino:** A, PDF de texto con tapa (para probar si el mercado responde: rápido y barato), o B, edición ilustrada página por página (cuando el mercado ya vendió). Por defecto, A.
3. **La fuente:** la versión más revisada que tengas. Si traducís a varios idiomas, conviene hacer primero una versión en inglés limpia y traducir desde esa («pivote»): lo que quedó viejo se corrige una vez, no en cada idioma.
4. **Tratamiento al lector** (formal o informal; algunos idiomas tienen dos formas) y títulos de cada capítulo.
5. **Qué ya existe** para no rehacer.

## Paso 1 · El glosario del idioma (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md`:

- **Registro** al lector (y a la IA si el libro trae prompts: puede ser distinto), comillas y formato de números del idioma.
- **Etiquetas fijas** del libro (DÍA 1, «Resultado:», «Probá esto:») siempre iguales en todo el libro.
- **Nombres propios y personajes:** una tabla original → local, el mismo nombre en todo el libro, ciudades del país.
- **Lo del país:** ley de datos y autoridad local, emergencias, «la app de tu banco» en lugar de un servicio que no existe allá, documento local. **Sin inventar leyes, artículos ni cifras:** si no hay equivalente seguro, va genérico.
- **Apps y herramientas que no están o cambian** en ese idioma o país (menús en inglés, funciones no disponibles). Lo que no se pudo verificar se anota «a verificar» y el libro usa la frase «o un nombre parecido».
- **Sin precios ni montos con moneda**, tampoco en ejemplos.

Se muestra el glosario y los títulos. Quien aprueba: el dueño (o un nativo de confianza).

## Paso 2 · Traducción por tramos

- Tramos de hasta 30.000 caracteres; un subagente por tramo (o el asistente de a uno), con la consigna: leer el glosario y las reglas antes de empezar; **nada se agrega, resume ni saltea** (mismos títulos, listas, recuadros, prompts y tablas que la fuente); que suene nativo, no traducido; el registro del glosario.
- Lo que no se toca: la estructura del documento (encabezados, marcas de formato), la numeración, los nombres de archivos.

## Paso 3 · Control mecánico

- Misma cantidad de títulos, listas, recuadros y prompts que la fuente, archivo por archivo (un script chico lo cuenta). Diferencias = tramo a rehacer.
- Palabras sueltas en el idioma original (buscar las 50 más comunes).
- Caracteres de reemplazo (�) y restos del país original (monedas, nombres de servicios).

## Paso 4 · Revisión como editor nativo

- Un revisor por libro (dos chicos juntos; uno largo en dos mitades): el subagente `traductor-nativo`, con el país indicado. Corrige en el archivo, no reescribe.
- Qué suele corregir: montos con moneda en ejemplos, declinación de marcas y nombres, personajes que quedaron con el nombre original, género mezclado en primera persona (se unifica a una forma), títulos distintos entre dos mitades del mismo libro (el coordinador los iguala al final).
- Sin fechas de edición, sin números de modelo de chat, sin nombres del equipo.
- Cada revisor contesta en 6 líneas: qué cambió con cantidades y **qué botones o nombres quedaron sin verificar, app por app.** Eso va a la bitácora.

## Paso 5 · Tapa (🛑 TL2)

`tapas-y-mockups` Paso 4: la tapa completa a la herramienta de imágenes, con los textos exactos del idioma; se rehace por errores reales, no por una tilde. Revisión letra por letra, también de los textitos decorativos (sellos, lomo).

## Paso 6 · PDF y cierre (🛑 TL3)

- PDF con índice, números de página y marcadores (`ebook-de-cero`, «El PDF»). Textos fijos del PDF (índice, «página») en el idioma.
- Verificar: marcadores completos, último capítulo presente, sin �, sin restos del país original.
- Una hoja con 6 páginas en miniatura para mirar glifos y cortes.
- Entrega: la carpeta final del idioma, el link probado sin sesión, y la lista «para revisar» (botones sin verificar, nombres locales dudosos).

**Se sale con lo que hay:** los ajustes finos por país se hacen si el mercado responde; si no vende, no se ajusta nada.

## Camino B · Edición ilustrada

Cuando el mercado ya vendió: cada página se rehace en la herramienta de imágenes **con la página final de la fuente como única referencia** (sale idéntica, solo cambia el idioma), piloto de tapa más 2 páginas con OK antes del resto, dos pasadas de revisión (la herramienta mete un 10 a 15 % de páginas con defectos), número de página puesto al armar el PDF, nunca quemado en la imagen.

## Reglas

- [ ] Fuente aprobada. Nada se agrega, resume ni saltea.
- [ ] Sin precios ni montos con moneda.
- [ ] Nada del país original: personajes, leyes, documentos, servicios.
- [ ] Nada inventado: sin dato seguro del país, genérico.
- [ ] Tapa completa, sin parches.
- [ ] Botones sin verificar, anotados.
- [ ] Si el destino es español: voseo, tuteo neutro o castellano de España, uno solo.
