---
name: tapas-y-mockups
description: Tapas de guías, bonos y productos digitales, el mockup cuadrado del producto o del pack, la infografía «todo lo que viene adentro» y la tapa en otro idioma, hechas con una herramienta de imágenes por IA a partir de un estilo aprobado, de a una muestra y con hoja numerada para aprobar. Usala cuando digan «hacé la tapa», «el mockup del pack», «rehacé los mockups con la misma estética», «la imagen de todo lo que viene adentro», «pasá la tapa a [idioma]».
---

# Tapas y mockups

Una tapa vende antes de que nadie lea una línea. Esta Skill parte de un estilo aprobado y saca de ahí toda la familia (bonos, pack, infografía, idiomas), con una muestra primero y una hoja numerada para aprobar todo junto.

## Paso 0 · Leer lo que ya existe

- El estilo aprobado: `trabajos/<producto>/marca/estilo.txt` (paleta, tipografía, mockup, logo, qué está prohibido). Si no existe, primero se arma (abajo, «El archivo de estilo»).
- La tapa principal, el logo real y, si es una tienda que ya vende, los mockups en vivo como referencia.
- **Medir antes de pedir** si la imagen va a un lugar ya armado: a qué tamaño se muestra, qué paleta la rodea, dónde cae en el scroll del celular. Sin eso se pide desde una impresión.

## El archivo de estilo (una vez por producto)

`marca/estilo.txt`: formato del mockup (cuadrado 1:1 con el libro vertical, entero y con aire), paleta (3 colores con su código), tipografía (una para títulos, una para texto), tratamiento del logo (la imagen real adjunta y descripta en palabras, porque la IA inventa letras si solo ve la imagen), elemento visual recurrente, y lo prohibido: tarjetitas blancas con íconos («parece hecho con IA»), «best seller», cifras, precios, logos ajenos, caras reconocibles, marcas de agua, billetes y signos de dinero si el tema es plata.

Se arma en la parada P3 de `ebook-de-cero`: una imagen con 3 opciones A, B, C y una línea por opción. Se elige una. **Toda imagen posterior parte de ese archivo**, aunque sea en otro chat o en otro día.

## Paso 1 · El pedido de cada pieza

Cada pedido a la herramienta de imágenes lleva, en este orden:

1. **Formato:** «UNA sola imagen cuadrada 1:1», con el libro rectangular vertical (A4), entero y con aire. Nunca un collage. «No hagas preguntas.»
2. **Familia:** imagen de referencia = la tapa principal. «Haz OTRO libro de la MISMA colección»: mismo mockup, tipografía, jerarquía, logo y lomo; cambia la palabra grande, la bajada, la paleta y el elemento visual, **bien distintos** a la principal.
3. **Textos exactos, letra por letra,** en el idioma y registro del mercado. El tema o el destino es lo más grande y se lee en una miniatura de celular.
4. **El logo real** como imagen y descripto en palabras.
5. **Lo prohibido** del archivo de estilo.

**Cada opción sobre una referencia real** (una tapa que vende en tu rubro): se toma la estructura y la mecánica, nunca su marca, su logo ni sus imágenes.

## Paso 2 · Una muestra primero (🛑)

- Se hace **una** tapa, se revisa y se manda sola. Con el OK, el resto sin frenar.
- Si no gusta, se rehace el diseño **dentro del estilo aprobado**, no se cambia de estilo.
- Si hay dudas de diseño, 3 opciones en una sola hoja. No menos de 3 cuando se pide comparar.

## Paso 3 · Mockups del pack e infografía

- **Pack:** las tapas reales como imágenes de referencia. Si la herramienta deforma o inventa tapas, el camino seguro es pedirle solo la escena vacía (estudio, mesa) y pegar las tapas reales con un script de imágenes (PIL/Pillow). Fondo sobrio; nada de neón.
- **«Todo lo que viene adentro»:** cuadrada, fondo claro; arriba «ESTO ES TODO LO QUE VIENE ADENTRO» (ADENTRO enorme); el producto principal en pedestal; tarjetas numeradas de bonos con una mini vista previa; franja de íconos abajo. **El número que va adelante es el total del pack**, contando bonos. Sin cifras inventadas tipo «+2.500 clientes». Testimonios solo si son reales o rotulados.

## Paso 4 · Tapa en otro idioma

- Primero mirá si ya está hecha.
- **La tapa completa a la herramienta, con los textos exactos del idioma, y que la haga en el otro idioma.** Nada de parches de texto sobre la imagen.
- Se rehace por errores reales (palabra mal escrita, letras duplicadas, logo equivocado), **no por una tilde**. El arreglo: la tapa generada como referencia y el pedido de corregir solo esa palabra.
- Lo local se adapta (una herramienta que no existe allá se cambia por la que sí).

## Paso 5 · Revisión, letra por letra

- Cada pieza a tamaño completo: título, bajada, lomo, logo, reflejos (ahí aparecen textos fantasma).
- **Chequeo de miniatura a 384 px de ancho:** el tema se lee primero; todo texto se juzga ahí, no en el monitor.
- **Resolución:** al menos el doble del ancho al que se va a mostrar (los celulares son retina). Una ficha que se ve a 300 px pide 600 px o más.
- Paleta dentro de las familias del estilo; en rubros serios, acento con saturación baja.
- Errores típicos: dedos de más, texto deformado, letras inventadas en el logo, tapas inventadas en el mockup, caras reconocibles.
- **Las tapas nunca se parchan a mano:** si falla, se pide completa de nuevo. La única excepción: borrar el pie que la herramienta a veces agrega, pintando el rincón con el fondo.
- Nada incompleto se manda.

## Paso 6 · Hoja y aprobación (🛑)

Hoja numerada con todas las piezas (un script de imágenes la arma en un minuto), con la referencia al lado si es la misma familia. El dueño contesta con el número: «OK», «rehacé 3 y 5».

## Paso 7 · Guardar y subir

- Aprobado: a `trabajos/<producto>/productos/` **con nombre descriptivo** («mockup pack.png», «bono 2 - plantillas.png»), nunca el nombre que pone la herramienta (delata con qué se hizo). Lo rechazado, a `descartados/`.
- Subir a una tienda que ya vende: con orden explícita, de a una, solo la imagen (no se toca título, precio ni archivo), y verificar desde afuera que se ve la nueva.

## Checklist

- [ ] Parte del estilo aprobado; misma familia y distinta a la vez.
- [ ] 1:1 con el libro vertical, entero y con aire.
- [ ] Textos exactos, en el idioma y registro del mercado.
- [ ] Tema o destino lo más grande, legible a 384 px.
- [ ] Resolución 2× el ancho de uso.
- [ ] Cada imagen abierta y mirada antes de decir que quedó.
- [ ] Logo real, sin letras inventadas.
- [ ] Sin precio, sin «best seller», sin cifras inventadas, sin tarjetitas con íconos, sin logos ajenos ni caras reconocibles.
- [ ] Ninguna tapa parchada a mano.
- [ ] Infografía con el total del pack.
- [ ] Nombre descriptivo al guardar.
