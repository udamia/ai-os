---
name: landing-de-venta
description: Arma, corrige o traduce la página de venta del negocio en una tarde, desde la ficha y la plantilla de landing/. Usala cuando digan «armá mi página de venta», «armá mi landing», «quiero una página para vender X», «cambiá [algo] en la landing», «pasá la landing a [idioma]», «rehacé la página». Escribe trabajos/landing/index.html, la revisa con herramientas/revisar_landing.py y el revisor-de-landing, y explica cómo publicarla (landing/publicar.md). No publica sola.
---

# La página de venta

Leé `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` y `contexto/negocio.md`. Si la ficha tiene [corchetes] en precios u horarios, pedí esos datos antes de escribir.

## Las 3 reglas que no se negocian

1. **Nada inventado:** ni testimonios, ni cifras («+500 clientes»), ni logos, ni urgencias. Si no hay un dato real, la sección se adapta u oculta (`clase_testimonios` = `oculto`).
2. **Precios solo de la ficha.** Lo «orientativo» va como «desde» o «presupuesto sin cargo».
3. **Un solo llamado a la acción,** repetido: el botón a WhatsApp (`https://wa.me/<número>?text=<mensaje prellenado>`), arriba, al medio, en la oferta, al cierre y flotante. El texto del botón nombra lo que pasa al tocarlo: «Pedir presupuesto por WhatsApp», no «Enviar».

## Paso 1 · Las 5 preguntas (de a una)

1. ¿A quién le hablás? (una persona concreta: «dueños de comercios chicos que se atrasan con los papeles»)
2. ¿Qué problema le resolvés, con las palabras que usa esa persona cuando te llama?
3. ¿Cuál es el servicio principal que querés vender con esta página? (uno; los demás van en las preguntas frecuentes)
4. ¿Qué prueba tenés? (años, cantidad real de clientes o trabajos, testimonios con permiso, fotos de trabajos)
5. ¿Qué garantía o compromiso das? (de la ficha: devolución, revisión sin cargo, «si no quedás conforme…»)

Lo demás sale de la ficha: nombre, ciudad, horarios, precios, formas de pago, preguntas frecuentes, WhatsApp, correo, tono.

## Paso 2 · Escribir la página

Copiá `landing/plantilla.html` a `trabajos/landing/index.html` y reemplazá **todos** los `{{campos}}`. Guía por bloque:

| Bloque | Qué va | Regla |
|---|---|---|
| B1 Promesa | `titulo_promesa`: resultado concreto + para quién + cómo o en cuánto («Tu contabilidad al día, sin que tengas que pensar en ella»). `subtitulo`: una frase que aclara. `etiqueta_arriba`: profesión y zona | Sin adjetivos huecos («el mejor»). Que se entienda en 3 segundos |
| B2 Problema | 2 párrafos cortos con las palabras de la pregunta 2. Contalo en general, nunca afirmando algo de quien lee | Sin asustar: describir, no amenazar |
| B3 Solución | 3 pasos: qué hace el cliente, qué hacés vos, qué recibe | Verbos simples |
| B4 Prueba | 3 números **reales** (años, trabajos, zona) y hasta 3 testimonios con nombre de pila y rubro, **con permiso**. Si no hay, `clase_testimonios` = `oculto` y `nota_prueba` = «Los primeros testimonios, pronto acá» | Nunca inventados |
| B5 Oferta | El servicio principal con 4 cosas que incluye; `precio_texto` de la ficha («Desde $X», «Presupuesto sin cargo»); `condiciones_precio` (seña, validez) | Lo que no incluye va en preguntas frecuentes |
| B6 Garantía | La de la pregunta 5, en 2 líneas | Solo si se cumple de verdad |
| B7 Quién | Quién sos, años, por qué hacés esto, en primera persona, 4 líneas | Sin diploma inventado |
| B8 Preguntas | Las 5 de la ficha | Tal cual las contestás vos |
| B9 Cierre | Repite la promesa en otras palabras + botón + horarios y zona | |
| Colores | `color_marca` y `color_marca_oscuro`: si no tiene marca, un azul o verde sobrio (`#1f5fbf` / `#174a94`) | Nunca rojo chillón para un servicio profesional |
| `link_whatsapp` | `https://wa.me/549XXXXXXXXXX?text=Hola%2C%20vi%20tu%20p%C3%A1gina%20y%20quiero%20consultar%20por%20[servicio]` (el número de la ficha, solo dígitos con código de país; el texto codificado) | El texto prellenado te dice que vino de la página |
| `pie_legal` | Nombre, ciudad y, si el país lo pide, matrícula o datos fiscales | Sin cookies no hace falta aviso |

Registro: el de la ficha (vos, tú o usted), **uno solo en toda la página.** Español de España es tuteo con «pulsa», «ordenador»; neutro latino, tuteo sin modismos; Argentina, voseo.

## Paso 3 · Mirar y corregir

1. Corré `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Arreglá hasta que diga PASA.
2. Mostrale al dueño el texto de cada bloque, numerado B1 a B9 (no el HTML). Si podés capturar la página a ancho de celular (390 px), mejor: una imagen por bloque.
3. La devolución viene por número («B2 más corto»). Aplicá, volvé a correr el revisor y mostrá solo lo que cambió.

## Paso 4 · El revisor que no la escribió

Antes de publicar, lanzá el subagente `revisor-de-landing` con el HTML, la ficha y la lista de criterios de `evaluar-landing`. Solo con **PASA** se publica. Si dice NO PASA, arreglás y lo volvés a correr entero.

## Paso 5 · Publicar

Explicá `landing/publicar.md` opción 1 (Netlify Drop) en 4 líneas, o la 2 si ya usa GitHub. **Publicar es del dueño** (arrastra la carpeta) salvo que te pida hacer el commit en su repositorio de GitHub Pages, con su OK explícito.

## Cambios y traducciones

- «Cambiá X» → editá solo eso, corré el revisor y decí que vuelva a arrastrar la carpeta. Guardá la versión anterior en `archivo/landing-AAAA-MM-DD.html`.
- «Pasala a [idioma]» → copia a `trabajos/landing/<idioma>/index.html`, traducí **todo** (también `<title>`, el texto prellenado del WhatsApp y las preguntas), adaptá moneda y modismos, y pasá el resultado por el `traductor-nativo`. Ninguna palabra del idioma original a la vista.
- «¿Por qué no me escriben?» → antes de rehacer la página, mirá si el cuello es otro: ¿llega gente (visitas)? ¿La oferta es clara? ¿El precio es de mercado? Cambiar la página sin datos es tiempo perdido. Proponé una sola cosa a probar por vez.

## Lo que no hace

- No inventa prueba social ni urgencia. No pone precios fuera de la ficha. No publica sola. No agrega píxeles ni analítica sin que lo pidan.
