---
name: lanzar-producto
description: La Skill madre para lanzar un producto o servicio nuevo, del brief a la primera venta repetible: arma el checklist de 14 piezas en un estado.md y llama a cada Skill hija en su orden, con tres paradas propias (arranque, salida a vender, primera venta que se repite). Usala cuando digan «lanzá X», «arrancamos un producto nuevo», «¿qué le falta a X para salir?», «el checklist de X», «¿cómo viene el lanzamiento?».
---

# Lanzar un producto o servicio

Es una Skill madre: **no hace las piezas, las ordena.** Cada pieza la hace su Skill hija con sus paradas. Esta tiene el checklist, sabe qué sigue y para quién, y tres paradas propias: LP0 (arranque), GO (salida a vender) y W (la primera venta que se repite).

## Paso 0 · Leer lo que ya existe

`trabajos/<producto>/` (puede ser un lanzamiento empezado), `contexto/`, `decisiones/registro.md`, productos parecidos que ya vendiste. Una línea: qué hay y en qué pieza arranca.

## Paso 1 · 🛑 LP0 · Arranque (hasta 3 preguntas con opciones)

- **Qué es:** un servicio, un producto físico, uno digital (guía, curso), una suscripción.
- **Marca:** la de siempre o una nueva.
- **Mercado para arrancar:** uno solo (tu ciudad, tu país, otro idioma). Nunca «todos».
- **Modo:** versión mínima para probar (barata, rápida) o versión completa. Recomendado: probar barato primero.
- **Costo de entrada** en días y plata, dicho de entrada.

## Paso 2 · El checklist en `estado.md`

| # | Pieza | Skill hija | Hecho cuando |
|---|---|---|---|
| LP1 | Brief, potencial y formato | `brief-angulo-oferta` (P0 y chequeo de 10 preguntas) | brief aprobado; veredicto SIGUE |
| LP2 | Investigación y molde | `investigacion-y-contenido` Paso 1, `viralidad` si va a haber video | 3 a 5 referencias de lo que vende, con qué formato y qué ángulo |
| LP3 | Nombre y ángulo | `brief-angulo-oferta` P1 | decisión anotada |
| LP4 | Oferta y precio | `brief-angulo-oferta` P2 y 💲 | oferta con el total; precio en la ficha |
| LP5 | Marca y redes (si es nueva) | `contenido-organico` (bio, 3 publicaciones mínimas) | perfil que no esté vacío cuando llegan |
| LP6 | Contenido o alcance del servicio | `investigacion-y-contenido` (megaprompt) o el alcance escrito | qué incluye y qué no, por escrito |
| LP7 | Estética y tapa o imagen principal | `tapas-y-mockups` | estilo aprobado y pieza principal |
| LP8 | El producto | `ebook-de-cero` si es digital; para un servicio, el procedimiento y los materiales | listo para entregar o prestar |
| LP9 | Bonos, mockups, «todo lo que viene» | `tapas-y-mockups` | imágenes del pack |
| LP10 | Prueba social y formato de venta | página simple por defecto; `quiz-funnel` o `video-de-venta-y-testimonios` si el rubro lo pide | testimonios reales o la sección honesta sin ellos |
| LP11 | Página de venta | `landing-de-venta` + `evaluar-landing` (PASA) | publicada y verificada en el celular |
| LP12 | Cobro y entrega | tu pasarela o tienda, el checkout probado con una compra real | de punta a punta: pagar, recibir, el correo que llega |
| LP13 | Canal de llegada | WhatsApp (`whatsapp`), redes (`contenido-organico`), anuncios (`guiones-y-copys` para las piezas; la carga en la plataforma la hace el dueño) | al menos un canal andando el día del GO |
| LP14 | Lectura y primera venta repetible | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | salida W o «no validó» |

**Orden y paralelo:** LP1 a LP4 en fila (sin ángulo y oferta no hay nada que producir). LP13 arranca cuando hay ángulo e imagen principal: las piezas de llegada se producen mientras se hace el producto y la página. LP5 antes de LP11. LP11 y LP12 juntas, las dos antes de GO.

Cada pieza: 🟢 hecha y verificada · 🟡 espera al dueño · 🔴 trabada · ⚪ sin empezar · ⏸️ parada a propósito.

## Paso 3 · 🛑 GO · Salida a vender (con orden)

Todo esto en 🟢 antes de gastar un peso en traer gente:

- [ ] LP11: página evaluada (PASA) y publicada.
- [ ] LP12: compra o pedido de prueba real hecho de punta a punta; el correo o el mensaje de confirmación llega bien.
- [ ] LP13: el canal listo (respuestas de WhatsApp, 3 publicaciones, o los anuncios escritos y revisados).
- [ ] Lo que promete la página, el anuncio y el checkout está en el producto.
- [ ] `clientes-privado/` con los archivos de seguimiento y cobros listos.

Con el GO, se prende el canal. Una línea en `decisiones/registro.md`.

## Paso 4 · Lectura

Cada día, 10 minutos (Skill `manana` + `profit-y-caja`): cuántos llegaron, cuántos preguntaron, cuántos compraron, cuánto costó traerlos. Por canal y, si hay anuncios, por anuncio (gasto, ventas, costo por venta). **Números de la fuente, nunca de memoria.**

- Si llega gente y no pregunta: la página.
- Si pregunta y no compra: la oferta o el precio.
- Si compra y se queja: el producto o la expectativa que armó la página.
- Si no llega nadie: el canal.

Una sola cosa se cambia por vez.

## Paso 5 · 🛑 W · La primera venta que se repite

Criterio: **4 ventas o más del mismo canal o anuncio, con un costo por venta menor al margen que deja cada venta** (`brief-angulo-oferta`, economía real). Ahí hay algo que funciona.

Con W:
1. Se guarda el molde: qué anuncio o mensaje, qué ángulo, qué público, qué página. Es tu ganador y lo que se itera.
2. Se escala de a poco: más presupuesto al que funciona (un 20 % cada 2 o 3 días que siga ganando), nunca cambiando tres cosas a la vez.
3. Recién después, el segundo mercado o el segundo canal.

## Paso 6 · Si no validó todavía

Cierre con la tabla por canal y lo aprendido. **Siguiente paso, uno de tres, lo decide el dueño:** otro ángulo (`brief-angulo-oferta` Paso 3, ángulos libres) · otro formato de venta · pausar. Lo pausado queda pausado. Cuándo declarar «no validó»: cuando el gasto total pasa 2 veces el margen de una venta sin ninguna venta, o a los 7 días sin señal.

## La tarjeta («¿cómo viene X?»)

```
📦 [producto] · lanzamiento ([fecha])
🟢 LP1 a LP4 · brief, molde, ángulo y oferta
🟡 LP7 tapa · esperando tu OK a la opción B
⚪ LP8 producto · arranca con la tapa
🟡 LP13 canal · respuestas de WhatsApp listas, 2 de 3 publicaciones
Próximo: tu OK a la tapa
```
