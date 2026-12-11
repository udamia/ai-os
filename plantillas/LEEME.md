# Sablonok: hogy a vállalkozásod magától menjen

Ezek üres lapok, olyan formában, amit az asszisztensed el tud olvasni. Lemásolod őket, egyszer kitöltöd, utána ő tartja őket karban, a jóváhagyásoddal.

| Sablon | Mire jó | Hova kerül az élő példány |
|---|---|---|
| `presupuesto.md` | Egy árajánlat, ami érthető, és amit szívesen elfogadnak | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Ki mire vár, és mikor kell írni neki | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Ki mennyivel tartozik, mi a határidő, mit fizettek már ki | `clientes-privado/cobros.csv` |
| `tareas.md` | A teendőid, dátummal | `clientes-privado/tareas.md` |
| `caja.csv` | Minden valódi bevétel és kiadás, hogy lásd, mennyit hozott a nap és a hónap (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Minden panasz vagy visszatérítés a saját kódjával, hogy egyik se maradjon nyitva észrevétlenül (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Kért számlák, jóváíró számlák és bizonylat nélküli kiadások, hetente egyszer elintézve | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Amit havonta elküldesz a könyvelőnek | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Véleményt kérni, és válaszolni a beérkezőkre | így, ahogy van, használható |
| `contenido-semanal.md` | Mit teszel közzé hétről hétre, egy helyen | `trabajos/contenido/` |
| `acta-de-reunion.md` | Miről volt szó, és ki mit csinál | `trabajos/actas/` |
| `plan-de-la-semana.md` | A hétfő 10 perc alatt | `trabajos/semana-<fecha>.md` |

**Azok, amelyekben ügyféladatok vannak** (utánkövetés, beérkező fizetések, számlák, és a teendők, ha ügyfelek nevei szerepelnek bennük), a `clientes-privado/` mappában vannak, ami nem kerül fel a GitHubra. A többi mehet a `trabajos/` mappába.

**Így tölti ki őket az asszisztens:** „Vedd fel az utánkövetésbe [ügyfél neve]: ma elküldtem neki az árajánlatot, csütörtökön írok neki.” „Jelöld kifizetettnek [ügyfél neve] fizetését.” „Készítsd el a heti tervet.” Ő átírja a fájlt, és megmutatja, melyik sor változott.

**A CSV-fájlokat** megnyithatod Excellel, Google Táblázatokkal vagy Numbersszel. Mindig CSV-ként mentsd el őket (vesszővel tagolva), és az első sort hagyd pontosan úgy, ahogy van.
