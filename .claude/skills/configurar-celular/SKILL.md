---
name: configurar-celular
description: Összeköti a telefonos Claude alkalmazást ezzel a mappával, hogy a telefonról is követhesd és küldhesd a feladatokat. Csak akkor használd, ha valaki beírja a /configurar-celular parancsot (Codexben: $configurar-celular).
disable-model-invocation: true
---

# Az asszisztensed a telefonos alkalmazásban

1. A felhasználó telepítse a **Claude** alkalmazást (iPhone vagy Android), és lépjen be ugyanazzal a fiókkal, amelyet a számítógépen használ.
2. A számítógépen, nyitott mappa mellett írja be: `/remote-control`. Megjelenik egy QR-kód vagy egy link: ezt nyissa meg a telefonján.
3. Az alkalmazásban, a **Code** fülön ugyanezt a beszélgetést látja. Innen kérdezze meg: „Hogy állunk?”.
4. Küldje el egy számla fotóját: az `ordenador-de-facturas` alügynök rögzíti.

Hagyd bekapcsolva a számítógépedet: az asszisztensed onnan dolgozik. Hivatalos útmutató: https://code.claude.com/docs/en/remote-control

Ha a felhasználó inkább úgy csevegne, mint egy emberrel, ott van a `/configurar-telegram`.

Írd be a `- [x] /configurar-celular` sort a `contexto/mis-opciones.md` fájlba.
