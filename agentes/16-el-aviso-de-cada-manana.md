# Ügynök 16 · A reggeli összefoglaló

Bármilyen szakembernek vagy vállalkozásnak · **Forma:** Ébresztő · **Alkalmazás és minimális csomag:** Claude Code (a Claude alkalmazás, Code fül) a mappádon; Gmail és Calendar nem kötelező

## A kártya

| | |
|---|---|
| Mit néz | A beérkező fizetéseidet és határidőidet, az ügyfelek utánkövetését és a feladataidat (a `clientes-privado/` mappában); ha van összekapcsolás, a megválaszolatlan e-maileket és a mai naptárat is. |
| Soha | nem küld el semmit, nem töröl, és nem változtat a naptáron. |
| Hová teszi az eredményt | `trabajos/manana-<fecha>.md`, a piszkozatokat a `trabajos/borradores/` mappába, és egy rövid értesítést Telegramon, ha beállítottad. |
| Mikor kéri a jóváhagyásodat | Mielőtt bármelyik piszkozatot elküldené. |

## Az utasítás (már kész: ez a `manana` Skill)

```
Hétfőtől péntekig reggel 7:30-kor csináld ezt: használd a manana Skillt. Futtasd a python herramientas/aviso_manana.py parancsot (Macen python3), tedd hozzá a megválaszolatlan e-maileket és a mai naptárat, ha van összekapcsolásom, mentsd el az összefoglalót a trabajos/ mappába, és tedd a trabajos/borradores/ mappába a 3 legsürgősebb piszkozatot. Ne küldj el semmit, ne törölj semmit, és ne változtass a naptáron. Ha be van állítva az értesítő bot, a végén futtasd a python herramientas/aviso_manana.py --telegram parancsot.
```

## Hol ütemezed be

A Claude alkalmazásban, a **Code** fülön, a mappáddal megnyitva: **Scheduled > New task > Set up manually**, a speciális beállításoknál pedig válaszd a **csak ezen a számítógépen** lehetőséget (szüksége van a mappádra). A lépésenkénti leírást és a többi lehetőséget (Claude nélkül, felhőben) a `tareas-programadas/aviso-de-la-manana.md` fájlban találod.

**Előbb próbáld ki kézzel:** írd be: „Hogy állunk?”. Ha az eredmény három napig hasznos, csak akkor ütemezd be.

Ezt kapod: reggel 7:30-kor 10 sorban azt, amivel ma először foglalkoznod kell, a piszkozatokkal együtt.
