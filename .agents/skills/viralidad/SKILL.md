---
name: viralidad
description: Encuentra videos virales de un tema, los desarma (gancho de 0 a 2 segundos, estructura, ritmo, texto en pantalla, sonido, cierre y por qué pegó) y arma la réplica plano por plano con tu material, para publicar sin pagar. Usala cuando digan «hacelo viral», «buscá virales de X», «qué formato está pegando», «por qué pegó esto», «desarmá este video», «replicá este viral», y antes de cualquier video para redes. Después mide lo publicado y lo aprendido vuelve a la lista de patrones.
---

# Viralidad: radar, desarme y réplica

**Un video no se viraliza por el tema: se viraliza porque hace que la gente haga algo** (verlo hasta el final, verlo de nuevo, guardarlo, mandárselo a alguien, comentar). Esta Skill busca los que lo lograron en tu tema, los desarma para entender por qué, y arma el tuyo con el mismo molde y tu material. Nunca se copia el video ajeno: se copia la estructura.

## 1 · El pedido

| Te piden | Hacés |
|---|---|
| «buscá virales de X», «qué formato está pegando» | Radar (§2), fichas (§3) y patrones (§4) |
| un link y «por qué pegó», «desarmalo» | Desarme de ese video (§3) |
| «hacelo viral», «replicá este» | Réplica plano por plano (§5) |
| «cómo le fue a lo que subimos» | Medición (§6) |
| cualquier video nuevo para redes | Primero el molde: un viral con ficha. Sin molde no se produce |

Antes de arrancar, en `trabajos/virales/<fecha>-<tema>/00-pedido.md`: cuenta donde va a salir, tema e idiomas (el tuyo más inglés; los formatos sin voz viajan), para qué (orgánico, anuncios), período (últimos 12 meses; lo anterior es «clásico»: molde, no tendencia).

## 2 · Radar: encontrar los virales

**La regla de oro: se ordena por veces la mediana de su cuenta, no por vistas.** Un video de 400.000 vistas en una cuenta que suele hacer 20.000 (20 veces) dice más que uno de 2 millones en una cuenta que siempre hace 2 millones. Así aparecen los virales de gente que enseña a cámara, que en el ranking general quedan tapados.

**Qué es viral:** 10 veces la mediana de su cuenta o más, en los últimos 12 meses (de 5 a 10, «en alza»). En nichos enormes el piso sube a 1 millón; en nichos chicos manda el 10x.

**Cómo buscar sin programar:**
- **YouTube Shorts:** en el buscador, el tema + «para principiantes», «errores», «por qué», «antes y después», «pov»; filtrá por «más vistas» este año. Después entrá a cada canal que aparezca dos veces y mirá su pestaña Shorts: ahí ves la mediana a ojo y los que la pasan por mucho.
- **Instagram Reels:** las cuentas del tema que ya aparecieron en YouTube o TikTok (casi todos publican en las tres). En el perfil, los reels con el ícono de más vistas.
- **TikTok:** buscá el tema y filtrá por «más gustados» del último mes; mirá los perfiles.
- **Hashtags de técnica** rinden más que los de país («#poda» más que «#jardineriaargentina»). Probá en otros idiomas: los formatos sin voz viajan.
- **Si tenés herramientas:** `yt-dlp` baja metadatos y videos públicos (pedile a tu asistente que lo instale y lo use); nunca con tu sesión personal ni con un login.

Nunca se comenta, publica ni descarga desde una cuenta propia durante el radar. Lo bajado va a `ref/` y **solo sirve para analizar: jamás se resube**.

## 3 · Desarme: la ficha de cada viral

1. Miralo tres veces: una de corrido, una con el sonido apagado, una cuadro por cuadro en los primeros 3 segundos.
2. Transcribilo (`transcribir-video`) si tiene voz; si no, el texto se lee de los cuadros.
3. La ficha, en `informe.md`, agrupada por formato:

```
### <n> · <cuenta> · «<título>»
- Link · plataforma · fecha · idioma · seguidores
- Vistas · veces la mediana · likes · comentarios (guardados y compartidos si se ven)
- Duración · cantidad de planos (uno cada X s)
- Formato: <de la lista de abajo>
- Gancho 0-2 s: qué se ve · texto en pantalla «…» · dicho «…»
- Estructura: 1 … (0-2 s) · 2 … · 3 … (con segundos)
- Texto en pantalla: titular fijo, subtítulos (palabras por vez, color, posición)
- Sonido: voz (quién, tono), música, sonido real
- Cierre: la recompensa y el llamado (pregunta, «escribí X», seguir)
- Por qué pegó: una línea
- Ejes: qué sesgo toca · qué emoción · qué dice y cómo · qué transmite · qué conducta dispara (retención, repetición, guardado, envío, comentario)
- Se replica: estructura, ritmo, tipo de gancho, sonido
- No se replica: su material, su música, su texto, lo que miente
```

**Formatos para clasificar:** persona enseñando a cámara · maestro con historia y moraleja · selfie que opina · respuesta a un comentario · narrador de curiosidades · detective o rescate · antes y después · proceso con revelación · paso a paso con rótulos · manos sin voz (ASMR) · loop corto · POV · timelapse · rondas («novato vs veterano») · lista o top N · carrusel de trucos · placa única con dato · micro-drama · pantalla dividida · tutorial de pantalla · noticia curiosa.

**Se descarta (y se dice por qué):** lo hecho con IA que muestra algo imposible como real, lo que enseña algo que tu rubro desaconseja, lo que no es del tema, los memes.

## 4 · Patrones (lista viva)

Los que se repiten en los virales de casi cualquier tema. Cada uno se marca «visto afuera» hasta que uno tuyo lo confirme.

- **El resultado en el cuadro 0:** se ve lo terminado antes de explicar nada; el video es «cómo llegó ahí».
- **La razón real de algo que todos ven:** «¿por qué los jardineros japoneses hacen esto?».
- **El 90 % lo hace mal:** con el error a la vista, sin burlarse de nadie.
- **Rondas:** principiante vs experto, 3 niveles, antes y después en 3 tiempos.
- **La flecha roja del primer segundo:** señalar el detalle que hay que mirar.
- **El oficio bien hecho aunque nadie mire:** manos, herramienta, silencio, satisfacción.
- **Detective con arreglo:** algo anda mal, se encuentra la causa, se arregla en cámara.
- **Pregunta que el video responde temprano** (no al final: la gente se va).
- **Una frase para mandar:** termina con algo que alguien le mandaría a otro («mandáselo al que riega de más»).
- **El emotivo con historia u oficio real anda; el concepto suelto, no.**
- **Lo hecho con IA:** si es un personaje, se dice (la etiqueta de IA de la plataforma); realismo con detalles imperfectos; voz natural, nunca robótica.

Lo que no funciona casi nunca: arrancar con logo o presentación, «dejá de scrollear», hablar 10 segundos antes de mostrar algo, música a todo volumen sobre texto largo.

## 5 · Réplica plano por plano

1. **Elegí el molde** con ficha, del mismo formato y preferentemente del mismo tema. Decí cuál y por qué.
2. **Tabla plano por plano:** segundo · lo que se ve en el molde · lo que se ve en el tuyo (con tu material) · texto en pantalla · lo que se dice · sonido. Misma duración de cada plano, mismo ritmo de cortes.
3. **Tu material:** fotos y videos propios, de tus trabajos, de tu lugar; capturas reales si enseñás algo de pantalla; imágenes generadas solo si son claramente ilustrativas y lo decís. Nada de bancos de imágenes genéricos: se nota.
4. **Guion con `guiones-y-copys`** (registro único, sin precio, nada inventado).
5. **Subtítulos** siempre (la mayoría mira sin sonido), arriba del tercio inferior, 3 a 5 palabras por vez.
6. **Antes de publicar:** el `auditor-de-contenido` lo puntúa con la vara de `contenido-organico`. Sale solo si llega.
7. Publica el dueño (o la herramienta de programación que use), nunca esta Skill.

## 6 · Medir

- A las 24 h y a las 72 h: vistas, veces la mediana de **tu** cuenta, % que lo vio completo, guardados, compartidos, comentarios. Decide la de 72 h.
- **La vara es tu propia mediana** del mes anterior, no los números del molde.
- Lo que pasó 3 veces la mediana se vuelve molde propio; lo que quedó debajo de 0,5 se anota con el motivo probable y no se repite igual.
- Cada medición vuelve a §4: un patrón confirmado se marca ✅ con el dato.

## Reglas

- Nunca resubir ni recortar un video ajeno. Se copia el formato, nunca el material, la música con derechos ni el texto.
- Nada que enseñe algo que tu profesión desaconseja, ni promesas de salud o plata.
- Sin nombres ni caras de clientes sin permiso.
- Lo generado con IA, dicho.
