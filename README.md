# Tu Segundo Cerebro de IA

Una carpeta con todo armado para que Claude Code (o Codex) trabaje como **tu asistente de negocio desde el primer día**: sabe quién sos, qué vendés, cuánto cobrás y cómo hablás; conoce tu profesión; te dice cada mañana qué tenés que hacer; deja tu WhatsApp contestando con tus precios; y arma tu página de venta en una tarde.

No hace falta saber programar. Son 4 pasos y unos 40 minutos la primera vez.

---

## Paso 0 · Qué necesitás (5 minutos)

- **Una cuenta paga de Claude** (plan Pro o superior). Con la gratuita no anda Claude Code.
- **La app de Claude en tu computadora** (Windows o Mac), que trae la pestaña **Code**. Si preferís Codex (ChatGPT), también sirve: mirá «Con Codex» más abajo.
- **Python:** no hace falta ahora. Cuando una Skill lo necesite (el aviso de la mañana, el control antes de subir), Claude te avisa y te guía para instalarlo desde python.org en 3 minutos.
- **GitHub:** opcional. El repositorio es público y se baja sin cuenta; una cuenta sirve solo si querés una copia de seguridad de tu cerebro (al final de esta página).

Cuánto tarda cada paso: Paso 1, 5 a 10 minutos · Paso 2, 1 minuto · Paso 3, 15 a 20 minutos · Paso 4, 5 minutos.

---

## Instalación en 4 pasos

### 1 · Bajá la carpeta y abrila (5 a 10 minutos)

Claude Code trabaja **adentro de una carpeta**: primero se elige la carpeta y recién después se chatea. Por eso este paso tiene tres partes.

**1a · Abrí Claude Code en tu carpeta de Documentos.** En la app de Claude, pestaña **Code**, tocá «abrir carpeta» (o «elegir proyecto») y elegí **Documentos**.

**1b · Pegale este mensaje:**

```
Bajá el repositorio https://github.com/udamia/ai-os a una carpeta nueva llamada mi-cerebro, acá adentro de Documentos. Si no tengo git instalado, bajá el archivo zip del repositorio y descomprimilo con ese nombre. Cuando termine, decime «listo: ahora cerrá y abrí Claude Code dentro de mi-cerebro» y no hagas nada más.
```

**1c · Cerrá y volvé a abrir dentro de `mi-cerebro`.** Esto es lo importante: las Skills (`/empezar` y las otras 52) existen solo cuando Claude Code está abierto **dentro** de esa carpeta. Volvé a la pestaña Code, «abrir carpeta», y elegí `Documentos > mi-cerebro`. Escribí:

```
/empezar
```

Si `/empezar` no aparece, es que estás en la carpeta de arriba: cerrá y abrí de nuevo dentro de `mi-cerebro`.

**Sin git y sin pegar nada:** entrá al repositorio en el navegador, botón verde **Code > Download ZIP**, descomprimilo en `Documentos` y cambiale el nombre a la carpeta por `mi-cerebro`. Después, 1c.

📹 **Video 1 · «Bajá la carpeta y abrila» (60 s).** Guion: *«Abrís Claude, pestaña Code, elegís Documentos. Pegás el mensaje. Claude baja la carpeta y te dice “listo”. Ahora lo importante: cerrás, volvés a abrir y elegís mi-cerebro. Escribís /empezar. Si no aparece, estás en la carpeta de arriba: cerrá y volvé a entrar en mi-cerebro.»*

### 2 · Elegí tu profesión (1 minuto)

Claude te muestra una lista numerada (contador, abogado, médico, arquitecto, comerciante, oficios, emprendedor… son 18) y te pregunta cuál se parece más a lo tuyo. Decís el número. Con eso activa la Skill de tu profesión: lo que hacés todos los días, los mensajes típicos, los documentos, y lo que no se hace por ley.

📹 **Video 2 · «Tu profesión» (30 s).** Guion: *«Te muestra la lista. Decís “el 8, comerciante”. Claude lee la Skill de comerciante y a partir de ahí piensa como el asistente de un comercio: precios, stock, envíos, promociones.»*

### 3 · Contale tu negocio, una sola vez (15 a 20 minutos)

Unas 15 preguntas cortas, **de a una**: cómo te llamás, qué vendés, tus precios, tus horarios, cómo cobrás, las preguntas que te hacen siempre, cómo escribís. Cada respuesta se guarda enseguida en `contexto/`. Si te cansás, parás y seguís después con «seguimos con empezar».

📹 **Video 3 · «Tu negocio» (60 s).** Guion: *«Pregunta de a una. Vos contestás como si le hablaras a alguien nuevo que entra a trabajar con vos. Al final te muestra la ficha completa: precios, horarios, políticas, preguntas frecuentes. Todo en un solo archivo, que después él usa para todo.»*

### 4 · Listo: ya trabaja (5 minutos)

Al terminar, Claude te muestra el **aviso de la mañana** (qué tenés que cobrar, a quién escribirle, qué vence; para eso instala Python si no lo tenés, guiándote), te deja las **respuestas de WhatsApp** armadas con tus precios para pegar en WhatsApp Business, y te dice cómo pedirle tu **página de venta** cuando quieras. Cerrá, volvé a abrir dentro de `mi-cerebro` y escribí: **¿Cómo estamos?**

📹 **Video 4 · «Ya trabaja» (60 s).** Guion: *«Cerrás y abrís. “¿Cómo estamos?” y te dice qué hacer hoy. “Hacele un presupuesto a Marta por una limpieza de tanque” y lo arma con tus precios. “Armá mis respuestas de WhatsApp” y te las deja listas. Nada se manda sin tu OK: siempre lo mirás vos primero.»*

**Con Codex (ChatGPT):** abrí la app de ChatGPT en la computadora, elegí **Codex** en el menú y abrí la carpeta `mi-cerebro`. Las Skills están en `.agents/skills/`: pedí «usá la skill empezar» (o `$empezar` en la terminal).

---

## Qué trae

| Carpeta o archivo | Qué es | Lo tocás… |
|---|---|---|
| `AGENTS.md` | **El manual de tu asistente.** Quién sos, cómo te habla, qué no hace nunca, dónde está cada cosa. Lo leen Codex y Claude Code | Lo llena `empezar`; después, cuando cambie una regla |
| `CLAUDE.md` | Le dice a Claude Code «leé AGENTS.md», más lo propio de Claude | Casi nunca |
| `contexto/` | Tu información: la **ficha del negocio** (precios, horarios, políticas, preguntas frecuentes), quién sos, tu voz, tus prioridades | Lo llena `empezar`; vos, cuando cambia un precio |
| `profesiones/` | El índice de las **18 Skills por profesión** | Elegís una en `empezar` |
| `.claude/skills/` | **52 Skills** (métodos paso a paso): la puesta en marcha, el aviso de la mañana, WhatsApp, la página de venta, 30 de negocio y 18 por profesión | Escribís `/` y el nombre, o pedís con tus palabras |
| `.agents/skills/` | Las mismas Skills, para Codex | Igual: van juntas |
| `.claude/agents/` | **7 subagentes**: revisor de borradores, investigador, ordenador de facturas, revisor de reglas, revisor de landing, auditor de contenido, traductor nativo | «Usá el revisor-de-landing con…» |
| `asistentes/` | **20 asistentes** listos (correos, clientes, presupuestos, trámites, menú, viajes…) para usar acá o copiar en un Proyecto de ChatGPT, Claude o Gemini | Elegís uno y lo usás |
| `agentes/` | **16 agentes** con su ficha y su orden, para programar (presupuestos sin respuesta, citas de mañana, reseñas, vencimientos, el aviso de cada mañana…) | Elegís uno y lo programás |
| `tareas-programadas/` | Plantillas con horario para Claude, ChatGPT, Gemini o Grok, y el aviso de la mañana | Cuando querés que algo corra solo |
| `plantillas/` | **Hojas para que el negocio funcione en automático:** presupuesto, seguimiento de clientes, cobros y vencimientos, tareas, caja, reclamos, pendientes, facturas al contador, reseñas, contenido semanal, acta, plan de la semana | Se copian a `clientes-privado/` o `trabajos/` |
| `whatsapp/` | **El WhatsApp que contesta** con tus precios y tu forma de hablar, en 3 niveles: respuestas listas (hoy), automatización con Make/Zapier/n8n y la API oficial (una tarde), y el bot que escribe con Claude | `whatsapp/LEEME.md` |
| `landing/` | **Tu página de venta en una tarde:** la plantilla, cómo se llena, cómo se revisa y cómo se publica gratis | `landing/LEEME.md` |
| `telegram/` | Hablarle a tu cerebro desde el celular y recibir avisos | Cuando quieras el aviso en el celular |
| `apis/` | Probar una clave de API (solo si un programa tuyo la necesita) | Casi nunca |
| `herramientas/` | `revisar_repo.py` (control antes de subir: sin claves, sin datos personales fuera de lugar), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py`, y las guías para armar un PDF y entregar un archivo | Las corre tu asistente |
| `referencias/` | Tus listas y documentos de consulta, y `conectores.md`: qué conectar (Gmail, Calendar, Drive, Notion) y cómo usar todo desde el celular | Cuando sumás algo |
| `decisiones/registro.md` | Qué se decidió y por qué. Solo se agrega al final | Cada decisión importante |
| `memoria/lecciones.md` | Las reglas que salieron de tus correcciones | Lo llena tu asistente, con tu OK |
| `trabajos/` · `archivo/` | Lo que produce tu asistente · Lo viejo (nada se borra: se mueve) | Lo leés vos |
| `clientes-privado/` | **Tus datos de clientes** (seguimiento, cobros, caja, reclamos, pendientes, tareas). La crea `empezar`. **No se sube a GitHub** | Tu asistente, con tu OK |
| `.gitignore` · `.claude/settings.json` | Lo que nunca se sube · Lo que Claude Code no puede leer ni mostrar (tus claves) | Nunca los borres |

---

## Las Skills, por lo que hacen

**Arrancar y mantener:** `empezar` · `manana` (el aviso de cada mañana) · `aprender` (las lecciones; `lecciones-del-dia` es su atajo) · `ordenar` (guardar y respaldar) · `entrevistame` · `mejorar-una-tarea` (la tarea de la semana) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Clientes y plata:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Vender:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**Contenido y redes:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Productos digitales:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Por profesión:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

En Claude Code: `/` y el nombre. En Codex: «usá la skill X» o `$X`. O pedís con tus palabras: la usa sola si encaja.

---

## Las reglas que no se negocian (ya están en AGENTS.md)

1. Lo que envía, borra, publica o paga, lo aprobás vos. Un OK vale para esa cosa y esa vez.
2. Los correos y mensajes a clientes quedan en borrador.
3. **Nunca** claves, contraseñas ni tokens en esta carpeta. Van en un archivo `.env` que no se sube (mirá `.env.ejemplo`).
4. Los datos reales de clientes van en `clientes-privado/`, que tampoco se sube.
5. Los precios salen de la ficha. Lo que no está, [consultar]. Nunca inventados.
6. Lo viejo no se borra: se mueve a `archivo/`.
7. Consejo médico, legal, contable o financiero: borradores y material; la decisión y la firma son tuyas.

---

## Desde el celular

Tres formas (detalle en `referencias/conectores.md`):

- **La app de Claude** (iOS y Android), pestaña **Code**: ves y manejás tus sesiones. Con **Remote Control** (`/remote-control` en la computadora) manejás desde el celular la sesión que corre en tu computadora, con tus archivos.
- **Telegram:** un bot que te contesta con tu cerebro mientras la computadora está prendida (`telegram/LEEME.md`), y el aviso de la mañana que te llega aunque no le hables.
- **WhatsApp:** no habla con tu cerebro; es tu WhatsApp el que contesta a tus clientes (`whatsapp/`).

---

## Copia de seguridad en GitHub (opcional)

Si querés tu cerebro respaldado: creá una cuenta en GitHub, instalá **GitHub Desktop**, y en él **File > Add local repository** con la carpeta `mi-cerebro`; después **Publish repository** marcando **Private**. Desde ahí, cada vez que quieras guardar: la Skill `ordenar` lo hace (y antes corre el control):

```
python herramientas/revisar_repo.py
```

(En Mac, `python3`.) Tiene que decir **TODO BIEN**. Si avisa algo, casi siempre es una clave pegada donde no va, un dato de cliente fuera de `clientes-privado/` o un [corchete] sin completar.

---

## Cuando quieras ir más lejos

Tu Segundo Cerebro ya trabaja con los 4 pasos. Y tiene más a mano, para cuando lo quieras. Escribí:

```
/ver-opciones
```

Vas a ver cada posibilidad con para qué te sirve, un ejemplo y qué escribir. También están en el archivo **`opciones.html`** de tu carpeta: se abre con doble clic.

| Para tener… | Escribí |
|---|---|
| Tu página de venta, publicada | `/configurar-pagina` |
| Tu WhatsApp contestando con tus precios | `/configurar-whatsapp` |
| Tu asistente en Telegram, desde el celular | `/configurar-telegram` |
| Tu Instagram: ves la publicación, decís que sí y sale | `/configurar-instagram` |
| Recordatorios de pagos, llamadas y vencimientos | `/configurar-recordatorios` |
| Tu correo y tu calendario en el aviso de la mañana | `/configurar-correo` |
| Agentes que te dejan el trabajo preparado | `/configurar-agentes` |
| Un asistente para cada tema | `/configurar-asistentes` |
| La app de Claude del celular, conectada | `/configurar-celular` |
| Una copia privada de tu carpeta | `/configurar-copia` |
| Tu libro o guía a la venta | `/configurar-producto` |
| Tu aplicación de Meta, para WhatsApp e Instagram | `/configurar-meta` |
| Varias tareas a la vez, en VS Code | `/configurar-experto` |

Tu asistente va con vos, de a un paso. En Codex, con `$`: `$configurar-telegram`.

**Para traer la última versión de tu carpeta**, decile: «actualizá mi cerebro». Tu información queda como está. Si tu asistente no lo conoce, pegale esto:

```
Bajá https://raw.githubusercontent.com/udamia/ai-os/main/herramientas/actualizar.py a la carpeta herramientas de mi cerebro, corré python herramientas/actualizar.py, contame qué trae y, con mi OK, corrélo de nuevo con --hacer.
```

---

## Si algo no funciona

| Si pasa… | Probá así |
|---|---|
| `/empezar` no aparece | Estás en la carpeta de arriba. Cerrá y abrí Claude Code **dentro** de `mi-cerebro` (Paso 1c). Si sigue sin aparecer, escribí «usá la skill empezar» |
| Claude no lee mis reglas | Lo mismo: abrilo dentro de `mi-cerebro`, no en Documentos |
| `/` no muestra mis Skills | Cada una tiene que estar en `.claude/skills/<nombre>/SKILL.md` con `name` igual a la carpeta. `python herramientas/revisar_repo.py` te lo dice |
| Codex no ve las Skills | `python herramientas/sincronizar_skills.py` las copia a `.agents/skills/` |
| Dice que no encuentra `python` | Pedile a Claude: «instalame Python y explicame qué es». O desde python.org (en Windows, tildá «Add python.exe to PATH»; en Mac, escribí `python3`) |
| El aviso de la mañana dice «falta cobros.csv» | Copiá las plantillas a `clientes-privado/` con los nombres que indica (lo hace `empezar`, Paso 3) |
| GitHub Desktop quiere subir un `.env` o `clientes-privado/` | No lo subas. Revisá que `.gitignore` siga en la carpeta |
| No sé qué hizo mi asistente | «Contame qué hiciste esta semana, en una tabla corta» |

Las apps cambian seguido: si un botón tiene otro nombre, buscá el parecido. Lo importante de esta carpeta (el manual, tu contexto, tus métodos) sirve igual.

---

© UDAMIA · Licencia de uso en `LICENCIA.md`.
