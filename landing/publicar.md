# Publicar tu página gratis

Tres caminos. Todos gratis para una página como la tuya y todos con candado (https). Verificado el 30/11/2026; si un botón cambió de nombre, buscá el parecido.

## Opción 1 · Netlify Drop (la más fácil, 1 minuto)

1. En la computadora, dejá tu página en una carpeta sola, con el archivo llamado **`index.html`** (así la deja tu asistente en `trabajos/landing/`).
2. Entrá a **app.netlify.com/drop**.
3. **Arrastrá la carpeta** entera a la zona punteada. Listo: te da una dirección tipo `nombre-raro-123.netlify.app`. Probala en el celular.
4. Para que no se borre y poder cambiarle el nombre: **creá una cuenta** (con tu correo o Google) cuando te lo ofrezca. En **Site configuration > Change site name** ponele algo tuyo: `tunegocio.netlify.app`.
5. **Actualizar la página:** en el panel del sitio, pestaña **Deploys**, arrastrá la carpeta otra vez.

Si no tocás el sitio por mucho tiempo, Netlify puede pausarlo: entrás al panel y lo reactivás. Para un negocio activo no pasa.

## Opción 2 · GitHub Pages (si ya usás GitHub para tu cerebro)

Ventaja: tu asistente puede actualizarla solo, con un commit.

1. Creá en GitHub un repositorio **público** nuevo llamado `mi-pagina` (la página es pública de todas formas; tu cerebro sigue privado en otro repositorio).
2. Subí `index.html` (botón **Add file > Upload files**) o pedile a tu asistente que lo haga desde la carpeta `trabajos/landing/`.
3. En el repositorio: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. En uno o dos minutos la página está en `https://tu-usuario.github.io/mi-pagina/`.

Cada cambio en `index.html` se publica solo.

## Opción 3 · Vercel o Cloudflare Pages (si alguien técnico te ayuda)

Funcionan conectando el repositorio de GitHub de la opción 2. Son excelentes, pero piden un par de pasos más y Vercel considera «uso comercial» cualquier página de un negocio (puede pedir un plan pago). Para empezar, las opciones 1 o 2 alcanzan.

## Tu propio dominio (tunegocio.com)

1. Comprá el dominio donde quieras (en tu país suele haber registros locales más baratos para `.com.ar`, `.mx`, `.cl`…). Cuesta poco por año.
2. En Netlify: **Domain management > Add a domain**. Te muestra qué dos registros DNS poner en donde compraste el dominio (casi siempre un registro `A` y un `CNAME` para `www`). En GitHub Pages: **Settings > Pages > Custom domain**, y los registros que indica.
3. Pegá esos registros en el panel del dominio (buscá «DNS» o «Zona DNS»). Tarda entre minutos y un día en andar.
4. Activá el candado (**HTTPS**): en Netlify es automático; en GitHub Pages, tildá **Enforce HTTPS** cuando aparezca.

Pedile a tu asistente «guiame para conectar mi dominio en [Netlify / GitHub Pages]»: te dice qué registro va en cada campo, leyendo tu panel por la pantalla que le describas. Nunca le pases la contraseña del registro.

## Antes de publicar, siempre

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(En Mac, `python3`.) Tiene que decir **PASA**. Si dice NO PASA, la lista te dice qué arreglar (un campo sin llenar, un botón sin destino, un WhatsApp mal escrito). Y el `revisor-de-landing` la mira con ojos antes del primer envío a alguien.

## Medir (opcional, gratis)

- **Clics al WhatsApp:** el botón ya lleva un texto prellenado («Hola, vi tu página…»): cada mensaje que empieza así vino de ahí.
- **Visitas:** Netlify muestra un conteo básico en el panel. Si querés más (de dónde vienen, qué miran), pedile a tu asistente «sumá Google Analytics o Clarity a la landing»: te guía para crear la cuenta y pega el fragmento. Avisá en la página que usás cookies si tu país lo pide.
