---
name: configurar-recordatorios
description: Beállítja a fizetések, hívások és határidők emlékeztetőit, hogy megjelenjenek a reggeli összefoglalóban vagy a telefon naptárában. Csak akkor használd, ha beírják a /configurar-recordatorios parancsot (Codexben: $configurar-recordatorios).
disable-model-invocation: true
---

# Az emlékeztetőid

1. Kérdezz egyenként: „Milyen fizetnivalóid vannak minden hónapban, és melyik napon?”, „Kit kell felhívnod a napokban?”, „Minek jár le a határideje idén? (biztosítás, jogosítvány, szerződés, adók)”. Ha ezek már megvannak a mappában, mutasd meg őket, ne kérdezz rá.
2. Vidd fel mindegyiket (Macen `python3`):
   ```
   python herramientas/recordatorios.py agregar "Pagar el alquiler" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Llamar a Marta" 2026-03-12 --hora 15:00
   ```
   A példában az első a bérleti díj befizetése minden hónapban (`mes` = hónap), két nappal előtte szól, a második pedig egy hívás Mártának 15:00-kor. Te a felhasználó saját szavaival írd be a szöveget, például: „Bérleti díj befizetése”, „Felhívni Kovács Mártát”.
   Ezek a `clientes-privado/recordatorios.csv` fájlba kerülnek, ami csak a felhasználóé, és Excellel is megnyitható.
3. Mutasd meg neki a listát (`python herramientas/recordatorios.py todos`), és futtasd a `python herramientas/aviso_manana.py` parancsot: így pontosan úgy látja, ahogy majd minden reggel megkapja.
4. Hogyan jutnak el hozzá:
   - **Minden reggel, az összefoglalóval:** a `tareas-programadas/aviso-de-la-manana.md` ezt automatikussá teszi. A `/configurar-telegram` beállításával a telefonjára is megérkezik.
   - **Pontos időpontban:** ha a Google Naptár össze van kapcsolva (`/configurar-correo`), az ő jóváhagyásával hozd létre az eseményt riasztással. A telefon akkor is szól, ha a számítógép ki van kapcsolva.

Onnantól elég, ha csak szól: „emlékeztess 10-én a bérleti díjra”, „már befizettem”.
