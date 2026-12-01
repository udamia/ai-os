# Tu página de venta, armada con IA en una tarde

Una sola página que explica qué hacés, para quién, por qué confiar y cómo contactarte. Sin programar: tu asistente la llena desde tu ficha, vos la mirás en el celular, y la publicás gratis arrastrando una carpeta.

## Qué hay acá

| Archivo | Qué es |
|---|---|
| `plantilla.html` | La página vacía, con la estructura de venta que funciona: promesa, dolor, solución, prueba, oferta, garantía, botón. El asistente reemplaza los `{{campos}}` |
| `publicar.md` | Cómo subirla gratis, paso a paso, con tres opciones |
| `../herramientas/revisar_landing.py` | El control antes de publicar: que no quede ningún campo sin llenar, que los botones lleven a algún lado, que el WhatsApp esté bien escrito |

## Los 4 pasos

### 1 · Pedila (10 minutos)

En tu asistente: **«Armá mi página de venta»** (Skill `landing-de-venta`). Te va a hacer 5 preguntas (a quién le hablás, qué problema le resolvés, el servicio principal que querés vender, qué prueba tenés, qué garantía das) y va a escribir la página en `trabajos/landing/index.html` con tus datos de la ficha.

### 2 · Mirala en el celular (10 minutos)

El asistente te deja capturas por sección. Si querés verla «de verdad»: abrí `trabajos/landing/index.html` con doble clic en la computadora, o publicala en borrador (paso 4 con Netlify Drop lleva 1 minuto) y abrila desde el celular. Casi todos tus clientes la van a ver en un celular: juzgala ahí.

Decile qué cambiar por número de bloque: «B2 más corto», «B5 sacá el segundo testimonio». Repite hasta que te guste.

### 3 · Que la revise alguien que no la escribió (5 minutos)

«Pasale el revisor a la landing» → el subagente `revisor-de-landing` corre `herramientas/revisar_landing.py` y mira con criterio: promesa clara, nada inventado, un solo botón de acción, precios solo los de la ficha. Devuelve PASA o NO PASA con la lista. Se publica solo con PASA.

### 4 · Publicala gratis (10 minutos)

`publicar.md`. La más fácil: **Netlify Drop**, arrastrás la carpeta y tenés una dirección pública con candado (https) en un minuto. Después, si querés, tu propio dominio.

## Lo que la página tiene y lo que no

**Tiene:** un título que promete algo concreto, el problema que resolvés con las palabras de tus clientes, cómo lo resolvés en 3 pasos, prueba (testimonios reales con permiso, trabajos hechos, años, cantidad de clientes si es real), la oferta (qué incluye, desde cuánto o «presupuesto sin cargo»), la garantía o el compromiso, preguntas frecuentes de tu ficha y **un botón a tu WhatsApp** repetido arriba, al medio y al final.

**No tiene:** contadores falsos, «quedan 3 lugares», testimonios inventados, logos de medios donde no saliste, precios que no están en la ficha, promesas de resultado que no podés cumplir. Si no tenés testimonios todavía, la sección dice «Lo que dicen quienes ya trabajaron conmigo» con un lugar para los primeros tres, y mientras tanto se oculta.

## Los videos de cada paso (se graban después)

- 📹 **«Pedile tu página»** (45 s): la conversación con el asistente, las 5 preguntas, el archivo que aparece. *[placeholder]*
- 📹 **«Mirala y corregila por bloques»** (45 s): abrir el HTML, la vista en el celular, «B3 más corto». *[placeholder]*
- 📹 **«Publicala en un minuto»** (60 s): Netlify Drop, arrastrar la carpeta, el link, probarlo en el celular. *[placeholder]*
- 📹 **«Tu propio dominio»** (60 s): comprar el dominio, los dos registros DNS, esperar. *[placeholder]*

## Cuando ya anda

- Cada cambio: «cambiá el precio de X en la landing» → el asistente edita el HTML, corre el revisor y te dice que vuelvas a arrastrar la carpeta (o lo hace solo si usás GitHub Pages con el repositorio).
- Para saber si sirve: cuántos te escribieron por WhatsApp diciendo «vi tu página». Cargalo en `clientes-privado/seguimiento.csv` con la nota «landing». Al mes, «¿cuántos vinieron por la página?».
- Anuncios: una página así es la que necesitás para pagar publicidad. Antes de pautar, pedile al asistente «revisá la landing para anuncios» (Skill `evaluar-landing`): mira lo que las plataformas de anuncios rechazan.
