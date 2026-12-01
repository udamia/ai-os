---
name: evaluar-landing
description: Revisa una página de venta como lo haría alguien que no la escribió, con una lista fija, y devuelve PASA o NO PASA con los arreglos. Usala cuando digan «evaluá la landing», «revisá mi página», «¿está lista para publicar?», «revisá la landing para anuncios», «pasale el revisor», antes de publicar cualquier página nueva o cambiada y antes de pagar publicidad hacia ella. La corre el subagente revisor-de-landing o un chat nuevo; nunca el mismo que la escribió.
---

# El evaluador de páginas de venta

**Quien escribe no puede juzgar lo que escribió.** Esta Skill la corre otro: el subagente `revisor-de-landing`, u otra conversación. Recibe solo tres cosas: el HTML (o la dirección publicada), la ficha del negocio y esta lista. No recibe la conversación donde se armó.

El evaluador **no arregla:** mide, mira y devuelve el informe. El que la escribió corrige y se vuelve a evaluar la versión nueva entera.

## Paso 1 · Las compuertas de máquina

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

Si dice NO PASA, el veredicto ya es NO PASA: se listan sus puntos y se sigue igual con el Paso 2 para devolver todo junto.

## Paso 2 · Las compuertas duras (si falla una, NO PASA)

| Código | Qué mira |
|---|---|
| E1 | **Promesa concreta en el título:** dice qué logra el cliente, para quién y (si se puede) en cuánto tiempo. «Soluciones integrales» no pasa |
| E2 | **Nada inventado que se pueda verificar:** testimonios, cifras de clientes, años, logos, premios, «visto en». Si no hay fuente real, afuera |
| E3 | **Precios solo los de la ficha,** y lo que la página promete que incluye es lo que el servicio incluye |
| E4 | **Un solo registro** (vos, tú o usted) de punta a punta, también en el `<title>` y en el texto prellenado del WhatsApp |
| E5 | **Sin urgencia ni escasez inventadas:** contadores, «quedan 3», «solo por hoy» |
| E6 | **Un solo llamado a la acción,** repetido, que lleva a WhatsApp (o a la agenda) y funciona |
| E7 | **La garantía se cumple de verdad** y está escrita igual que en la ficha |
| E8 | **Ninguna promesa que la ley o las plataformas de anuncios rechacen:** resultados garantizados en salud, plata, cuerpo; afirmaciones sobre la situación personal de quien lee («tu deuda», «tu dolor»); comparaciones con nombre contra competidores |
| E9 | **Sin datos de terceros:** nombres completos de clientes sin permiso, fotos de personas sin permiso |
| E10 | **Se lee en un celular:** títulos que no se cortan raro, botones que entran, texto de 16 px o más (mirá a 390 px de ancho si podés capturarla) |

## Paso 3 · Los criterios blandos (se informan, no frenan)

- B1 La primera pantalla se entiende en 3 segundos sin scrollear.
- B2 El problema está contado con las palabras del cliente, no las del profesional.
- B3 Los 3 pasos son acciones, no adjetivos.
- B4 Hay prueba social o un compromiso que la reemplaza con honestidad.
- B5 Las preguntas frecuentes responden las objeciones reales (precio, tiempo, qué pasa si no funciona, dónde).
- B6 Hay una sola idea por bloque y ningún bloque de más de 120 palabras.
- B7 El pie tiene nombre, ciudad y contacto.

## Paso 4 · El veredicto

```
Landing · [nombre] · [fecha]
VEREDICTO: PASA / NO PASA
Máquina: PASA / NO PASA (N puntos)
Duras: 10/10 (o cuáles fallaron, con su código y una línea)
Blandas: B1 a B7 en verde (o cuál y por qué)
Arreglar antes de publicar:
1. E3: el «desde $18.000» de B5 no está en la ficha
2. ...
Sugerencias (no frenan):
1. B2: ...
```

Solo se publica (o se pauta) con PASA. Si lo que falla es una decisión del dueño declarada («quiero el precio igual»), se anota como decisión suya en `decisiones/registro.md` y se publica.

## Para anuncios (cuando pidan «revisá para anuncios»)

Sumá: E8 se mira con lupa (las plataformas rechazan promesas de salud, plata y atributos personales); que la página cargue rápido (sin imágenes de más de 300 KB); que lo que dice el anuncio lo diga también la página en la primera pantalla; y que el botón a WhatsApp tenga el texto prellenado para saber que vinieron del anuncio.
