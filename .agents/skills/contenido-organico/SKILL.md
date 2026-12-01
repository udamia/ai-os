---
name: contenido-organico
description: Arma las publicaciones de redes del negocio (láminas para guardar, carruseles, videos cortos, estados de WhatsApp) y las hace puntuar por alguien que no las hizo, con una vara fija: 3 filtros y 5 criterios de 0 a 2; sale con 7 o más y ningún 0. Usala cuando digan «armá el contenido de la semana», «un carrusel sobre X», «una lámina para guardar», «¿pasa la vara?», «puntuá esta pieza», «el orgánico de hoy». Propone; publica el dueño. Calidad antes que frecuencia.
---

# Contenido orgánico con la vara

«No queremos hacer contenido por hacer y que sea malo.» Cada semana se arma lo que sale, y solo pasa lo que llega a la vara. Si no hay una pieza buena, ese día no se publica y se anota por qué.

## Cómo se usa

- «armá el contenido de la semana» → la grilla de `plantillas/contenido-semanal.md` con los textos completos, en `trabajos/contenido/semana-<fecha>.md`.
- «un carrusel / una lámina / un video sobre X» → una pieza, puntuada.
- «puntuá esta pieza» → la vara, por el `auditor-de-contenido`.
- «cómo rindió» → la medición (§6).

## No se negocia

- Publica el dueño (o su herramienta de programación), con la pieza y los textos listos. Esta Skill no publica.
- Las preguntas de clientes se usan como idea, nunca con el nombre, la cara ni la captura de quien escribió.
- Un solo registro (vos, tú o usted), el de la ficha.
- Nunca el precio, salvo que la ficha lo marque «fijo» y el dueño lo pida.
- Nada que la profesión prohíba (consejo médico, legal o financiero como si fuera consulta): lo que se enseña lleva su descargo cuando corresponde.
- Lo publicado no se rehace, no se resube y no se borra.
- La vara nunca baja para cumplir el ritmo.

## Antes de arrancar

- `contexto/ficha-del-negocio.md`, `contexto/voz.md`, `contexto/negocio.md` (a quién le hablás).
- Lo que ya funcionó: las piezas propias que más guardaron o compartieron (pediselas al dueño o leé `trabajos/contenido/registro.csv`), las preguntas que se repiten por WhatsApp (sin nombres), un trabajo terminado con permiso.
- El reloj: la hora en que tu público está conectado (en Instagram, Estadísticas > Audiencia). Si no lo sabés, entre las 19 y las 22 de tu zona.

## La semana, paso a paso

1. **Plan:** 3 piezas que enseñan o muestran, 1 que vende suave (un servicio, con el botón «escribime»). Menos si no hay material bueno.
2. **Idea con evidencia:** cada pieza nace de algo que pasó: una pregunta repetida, un antes y después, un error que se ve seguido, un cambio del mes (precios, temporada, una norma). Sin evidencia no hay pieza.
3. **Guion y copy** en la voz de la marca: texto para la publicación, texto alternativo de cada imagen (para quien no ve), hasta 5 hashtags del tema. Videos: el molde de `viralidad`, el guion de `guiones-y-copys`.
4. **Producir:** láminas y carruseles con una herramienta de diseño simple (tu asistente te deja el texto por placa y la paleta); fotos propias antes que generadas; si generás una imagen, revisala a tamaño completo antes de usarla.
5. **Auditar:** el `auditor-de-contenido` pone el puntaje con la vara de abajo, una línea de motivo por criterio. Nunca se autopuntúa quien la armó.
6. **Proponer:** lo que pasa, con su puntaje, su hora de salida y los textos para pegar. Lo que no pasa se anota con el motivo y no sale.
7. **Publicar** el dueño, a la hora de salida.

## La vara de calidad

**Filtros (si uno no pasa, no sale, aunque sume 7):**
- **A · Original:** hecha por nosotros para esta cuenta. Nada ajeno tal cual (fotos de bancos ni clips de otros), sin marcas de agua, no repetida de otra cuenta.
- **B · Tus reglas:** las de «No se negocia»; lo hecho con IA, dicho; salud, plata y ley con descargo; sin datos de clientes.
- **C · Sin atajos:** nada de «comentá X y te lo mando», «etiquetá a», sorteos (una pregunta genuina sí va). Título que se cumple. Ninguna cifra inventada: lo que enseña, verificado. «Link en la bio» solo si la bio tiene link.

**Puntos, de 0 a 2:**
- **Gancho:** la primera placa o el primer segundo frena el dedo y se entiende solo. 0 si arranca con logo o presentación.
- **Valor:** alguien del público la guardaría o se la mandaría a otro. 2 si enseña algo concreto que la cuenta no dijo en 14 días.
- **Evidencia:** sale de algo que ya funcionó. Propia y fresca, 2; de afuera, 1; idea suelta, 0.
- **Encaje:** le habla al público de la ficha, con la estética de la cuenta y un paso suave (seguir, guardar, escribir). 0 si es un anuncio disfrazado.
- **Factura:** nítida, sin errores de ortografía ni tildes mal, texto legible en celular, planos de hasta 2 s en video, audio parejo.

**Sale con los 3 filtros y 7 o más, sin ningún 0.** Con 7 u 8, sale; con 9 o 10, es candidata a repetir el formato.

## El auditor (prompt base para el subagente)

> Sos el auditor del contenido de [marca]. No hiciste esta pieza. Con la «Vara de calidad» de `.claude/skills/contenido-organico/SKILL.md`: (1) decí si pasa cada filtro A, B y C, con el motivo en una línea; (2) puntuá de 0 a 2 Gancho, Valor, Evidencia, Encaje y Factura, con una línea cada uno; (3) total, veredicto (sale / no sale) y el ajuste concreto que la subiría. Sin suavizar: si un criterio es 0, es 0.

Salida: `pieza · filtros A/B/C · G/V/E/En/F · total · veredicto · ajuste`. Se guarda en `trabajos/contenido/registro.csv` (fecha, red, formato, tema, puntaje, salió sí/no, resultado a 72 h).

## Ritmo

- Hasta 1 pieza por día por cuenta. Arranque: 3 por semana.
- Dos semanas para subir y dos para bajar: si 2 semanas seguidas la mitad o más de lo publicado superó tu mediana, pasa a diario; si 2 semanas seguidas quedó por debajo, baja a 2 por semana.
- **Recarga:** dos semanas sin nada que pase la vara → una semana sin producir: solo mirar qué funciona (propio y de referentes) y juntar material.

## Qué va en cada tipo

- **Lámina para guardar:** un mapa, una lista, una fórmula; 1080×1350; título arriba, 5 a 7 ítems, logo chico.
- **Carrusel:** 5 a 10 placas 4:5; la primera es el gancho, la última el paso suave.
- **Video corto:** 15 a 45 s, el molde de `viralidad`, subtítulos siempre.
- **Estados de WhatsApp:** el formato más barato y el que más ven tus clientes: una foto de un trabajo, una pregunta frecuente respondida, un horario especial.

## Medición

- Fotos de métricas a las 24 h y 72 h. Decide la de 72 h.
- Tu vara es la mediana de tus piezas del mes anterior, congelada el día 1.
- Fotos y carruseles ganan si superan la mediana en 2 de 4: compartidos por alcance, guardados por alcance, visitas al perfil, seguidores ganados. Videos, en 2 de 3: compartidos, guardados, tiempo medio visto.
- Un formato que gana 3 veces se vuelve molde propio. Uno que pierde 3 veces seguidas se archiva.
- Cada mes, con 10 piezas o más, se recalibra: si las de 7 rinden como las de 9, cambia el peso del criterio que no predice.
