---
name: configurar-meta
description: Crea con la persona su propia aplicación de Meta, la que une WhatsApp e Instagram con este Segundo Cerebro, con permisos, llaves y prueba. Se usa solamente cuando escriben el comando /configurar-meta (en Codex, $configurar-meta). Mencionar Meta en una charla no la activa.
disable-model-invocation: true
---

# Tu aplicación de Meta

Es un pase propio, a nombre de su negocio, para que sus herramientas hablen con WhatsApp y con Instagram. Se arma una vez y sirve para los dos. Es gratis crearla.

**Cómo trabajás:** un paso por mensaje. Le decís a qué dirección entrar, el nombre del botón y qué tiene que ver cuando salió bien. La página está en inglés: traducile cada botón. Si la pantalla muestra algo distinto, que te cuente qué dice o te mande una captura sin llaves a la vista.

Preguntá una sola cosa: «¿La querés para WhatsApp, para Instagram o para los dos?» y hacé solo lo que corresponda. El avance, en `contexto/mi-app-de-meta.md`: nombre de la aplicación, App ID, identificadores y pasos hechos. Las llaves no van ahí.

## Paso 1 · Su cuenta de desarrollador
1. https://developers.facebook.com > **Get Started** (o **My Apps**, si ya la tiene), con su Facebook de siempre.
2. Acepta los términos, confirma su teléfono y elige un rol cualquiera.

## Paso 2 · Su negocio en Meta
https://business.facebook.com > **Crear cuenta**: nombre del negocio, su nombre y su correo. Si ya hace anuncios o maneja una página, seguramente ya existe: se usa esa.

## Paso 3 · La aplicación
1. https://developers.facebook.com/apps > **Create app**. Nombre («Asistente de [negocio]») y correo.
2. Para qué se usa (**Use cases**): **Connect with customers through WhatsApp** y, si quiere Instagram, el de Instagram (publicar contenido y mensajes). Si el segundo aparece gris, se agrega después desde **Use cases > Add use case**; y si no figura, se hace una segunda aplicación con **Other > Business** y ahí se agrega el producto **Instagram**.
3. Elige su negocio (Paso 2) > **Create app**.
4. Anotá el **App ID** en `contexto/mi-app-de-meta.md`.

## Paso 4 · Publicarla
Para recibir mensajes de sus clientes, la aplicación tiene que estar publicada. Meta pide una página con su política de privacidad, sus términos y un ícono.
1. Armá `trabajos/landing/privacidad.html` con `landing/privacidad.html` y los datos de la ficha. Mostrásela y publicala igual que su página de venta (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** y **User data deletion** con esa dirección; **Terms of Service URL**, la misma terminada en `#terminos`; **App icon**, un cuadrado de 1024 × 1024 con su logo; **Category**, la de su rubro. **Save changes**.
3. Menú **Publish > Go live**. Si Meta pide verificar el negocio, el mismo panel dice qué documentos suma; mientras lo revisa, todo se puede ir probando con el número de prueba.

## Paso 5 · WhatsApp
1. En la aplicación: **WhatsApp > API Setup**. Meta crea un número de prueba. Sumá su celular en **To**, tocar **Send message**: le llega un mensaje.
2. Su número: **Add phone number**, con uno que reciba SMS o llamada y que no esté en una app de WhatsApp. Nombre del negocio y código que le llega.
3. Anotá en `contexto/mi-app-de-meta.md` el **Phone number ID** y el **WhatsApp Business Account ID** (puede figurar como **Messaging account ID**).
4. La tarjeta: https://business.facebook.com/latest/billing_hub > la cuenta de WhatsApp > agregar medio de pago. Valores vigentes: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. La llave permanente: https://business.facebook.com/settings > **Usuarios del sistema > Agregar** (rol administrador) > **Asignar activos**: su aplicación, su cuenta de WhatsApp y, si figura aparte, su cuenta de mensajería, con control total > **Generar identificador** con los permisos `business_management`, `whatsapp_business_messaging` y `whatsapp_business_management`, y vencimiento **Nunca**. La copia y la pega directo en n8n (`/configurar-whatsapp`, paso 3d).
6. Corré `python whatsapp/revisar_conexion.py --abrir`: en una ventana aparte activa su número (le pide elegir un PIN de 6 números), revisa que todo esté unido y completa lo que falte.

## Paso 6 · Instagram
1. En la aplicación: **Instagram > API setup with Instagram login**. En la parte 1 tienen que estar los permisos de publicar contenido (`instagram_business_content_publish`).
2. **Add account**: entra con su Instagram profesional y acepta. La cuenta tiene que ser pública.
3. **Generate token**: con esa llave sigue `/configurar-instagram`, paso 3.

## Paso 7 · Mensajes de Instagram y Messenger
Se configuran en **Meta Business Suite > Bandeja de entrada > Automatizaciones**: respuesta al primer mensaje y preguntas frecuentes, con los textos de `whatsapp/mis-respuestas.md`. Guía oficial: https://www.facebook.com/business/help/318238182723007

## Al terminar
Mostrá qué quedó unido, en tres renglones. Sumá `- [x] /configurar-meta` en `contexto/mis-opciones.md` y anotá en `decisiones/registro.md`: «[fecha] · Aplicación de Meta creada».

Guías oficiales: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
