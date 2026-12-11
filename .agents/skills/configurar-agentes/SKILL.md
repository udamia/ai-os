---
name: configurar-agentes
description: Munkába állít egy ügynököt az agentes/ mappából (megválaszolatlan árajánlatok, holnapi időpontok, vélemények, kifizetetlen számlák, határidők), a kiválasztott nappal és órával. Csak akkor használd, ha beírják a /configurar-agentes parancsot (Codexben: $configurar-agentes). Ha csak szóba kerülnek az ügynökök egy beszélgetésben, az nem indítja el.
disable-model-invocation: true
---

# Az ügynökeid

Az ügynök magától elvégez egy feladatot azon a napon, amelyiket a felhasználó választja, és előkészíti neki a munkát, hogy csak jóvá kelljen hagynia.

1. Olvasd el az `agentes/LEEME.md` fájlt, nézd meg a felhasználó szakmáját és a `contexto/sobre-mi.md` fájlt (mi esik neki nehezére a nap során). Mutasd meg neki azt a hármat, amelyik a legtöbbet segít, mindegyiket egy sorban: mit csinál, és mit készít elő neki. Alatta egy sorban sorold fel a többit név szerint.
2. Amelyiket választja, nyisd meg a fájlját, és töltsd ki a [szögletes zárójeleket] az adatlapja alapján.
3. Ha az ügynök az e-mailjét vagy a naptárát használja, először azt kösd be (`/configurar-correo`).
4. Most végezd el egyszer a feladatot az ő adataival, és mutasd meg neki az eredményt. Igazítsd hozzá, amit szeretne.
5. Ütemezd be úgy, ahogy a fájl leírja, az általa választott nappal és órával (a `tareas-programadas/LEEME.md` elmagyarázza, hol). A Claude alkalmazásban: **Code > Scheduled > New task**.
6. Mondd meg neki, mikor kapja meg az elsőt, és hol találja.

Írd be a `contexto/mis-opciones.md` fájlba: `- [x] /configurar-agentes`.
