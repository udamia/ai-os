---
name: evaluar-landing
description: Úgy nézi át az értékesítési oldalt, ahogy valaki tenné, aki nem ő írta: egy fix listával, és RENDBEN vagy NINCS RENDBEN választ ad, a javításokkal együtt. Akkor használd, ha azt mondják: „nézd át a landinget”, „nézd át az oldalamat”, „mehet már ki?”, „nézd át a landinget a hirdetésekhez”, „futtasd le rajta az ellenőrt”. Minden új vagy módosított oldal közzététele előtt is, és mielőtt pénzt költenénk rá irányuló hirdetésre. Az revisor-de-landing alügynök vagy egy új beszélgetés futtatja, soha nem az, aki írta.
---

# Az értékesítési oldalak ellenőre

**Aki írta, az nem tudja megítélni, amit írt.** Ezt a Skillt más futtatja: a `revisor-de-landing` alügynök vagy egy másik beszélgetés. Csak három dolgot kap: a HTML-t (vagy a közzétett címet), a vállalkozásod adatlapját és ezt a listát. Azt a beszélgetést nem kapja meg, amelyben az oldal készült.

Az ellenőr **nem javít:** mér, megnéz, és visszaadja a jelentést. Aki írta, kijavítja, és utána az egész új változatot újra ellenőrizni kell.

## 1. lépés · A gépi ellenőrzések

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

Ha azt írja, hogy NINCS RENDBEN, az ítélet már biztosan NINCS RENDBEN. Sorold fel a pontjait, de a 2. lépéssel így is menj tovább, hogy mindent egyben adj vissza.

## 2. lépés · A kemény feltételek (ha egy is elbukik: NINCS RENDBEN)

| Kód | Mit néz |
|---|---|
| E1 | **Konkrét ígéret a címben:** megmondja, mit ér el a vevő, kinek szól, és (ha lehet) mennyi idő alatt. A „Komplex megoldások” nem megy át |
| E2 | **Semmi kitalált, ami ellenőrizhető:** vélemények, ügyfélszámok, évek, logók, díjak, „láthattad itt:”. Ha nincs valódi forrás, ki kell venni |
| E3 | **Csak az adatlapon szereplő árak,** és amit az oldal ígér, hogy benne van, az tényleg benne van a szolgáltatásban |
| E4 | **Egyetlen megszólítás** (te vagy Ön) az elejétől a végéig, a `<title>`-ben és a WhatsApp előre kitöltött szövegében is |
| E5 | **Nincs kitalált sürgetés vagy hiány:** visszaszámlálók, „már csak 3 maradt”, „csak ma” |
| E6 | **Egyetlen cselekvésre hívás,** ismételve, ami a WhatsAppra (vagy az időpontfoglalásra) visz, és működik |
| E7 | **A garanciát tényleg betartják,** és ugyanúgy van megfogalmazva, mint az adatlapon |
| E8 | **Nincs olyan ígéret, amit a törvény vagy a hirdetési felületek elutasítanak:** garantált eredmény egészségben, pénzben, testben; állítások az olvasó személyes helyzetéről („a tartozásod”, „a fájdalmad”); néven nevezett versenytárssal való összehasonlítás |
| E9 | **Nincsenek harmadik személyek adatai:** ügyfelek teljes neve engedély nélkül, emberek fotója engedély nélkül (GDPR) |
| E10 | **Telefonon is olvasható:** a címek nem törnek furcsán, a gombok kiférnek, a szöveg legalább 16 px-es (nézd meg 390 px szélességben, ha tudsz képet csinálni róla) |

## 3. lépés · A puha szempontok (jelezni kell őket, de nem állítják meg)

- B1 Az első képernyő 3 másodperc alatt érthető, görgetés nélkül.
- B2 A probléma a vevő szavaival van elmondva, nem a szakemberéivel.
- B3 A 3 lépés cselekvés, nem jelző.
- B4 Van társadalmi bizonyíték, vagy egy vállalás, ami becsületesen pótolja.
- B5 A gyakori kérdések a valódi ellenvetésekre felelnek (ár, idő, mi van, ha nem működik, hol).
- B6 Blokkonként egy gondolat van, és egyik blokk sem hosszabb 120 szónál.
- B7 Az oldal alján ott a név, a város és az elérhetőség.

## 4. lépés · Az ítélet

```
Landing · [név] · [dátum]
ÍTÉLET: RENDBEN / NINCS RENDBEN
Gépi: RENDBEN / NINCS RENDBEN (N pont)
Kemény: 10/10 (vagy melyik bukott el, a kódjával és egy sorral)
Puha: B1–B7 zöld (vagy melyik és miért)
Javítandó közzététel előtt:
1. E3: a B5-ben szereplő „18 000 Ft-tól” nincs az adatlapon
2. ...
Javaslatok (nem állítják meg):
1. B2: ...
```

Csak RENDBEN ítélettel mehet ki (vagy indulhat rá hirdetés). Ha ami elbukik, az a tulajdonos kimondott döntése („maradjon így az ár”), akkor az ő döntéseként fel kell írni a `decisiones/registro.md` fájlba, és mehet ki.

## Hirdetésekhez (ha azt kérik: „nézd át a hirdetésekhez”)

Ezeket is nézd meg: az E8-at nagyítóval (a hirdetési felületek elutasítják az egészséggel, pénzzel és személyes tulajdonságokkal kapcsolatos ígéreteket); hogy az oldal gyorsan betöltsön (egyik kép se legyen 300 KB-nál nagyobb); hogy amit a hirdetés mond, azt az oldal is mondja az első képernyőn; és hogy a WhatsApp-gombnak legyen előre kitöltött szövege, hogy tudd, a hirdetésből jöttek.
