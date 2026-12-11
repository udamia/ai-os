---
name: revisar-mi-cerebro
description: Átnézi, hogy a második agy jól fel van-e építve és naprakész-e: teljes és friss háttér, egymásnak nem ellentmondó szabályok, jól megírt és a Codexhez is átmásolt Skillek és alügynökök, létező útvonalak, sehol egy elkóborolt kulcs vagy ügyféladat, és mi az, amit használsz, és mi az, amit nem. Dátummal ellátott jelentést hagy a trabajos/revisiones/ mappában, területenkénti pontszámmal és a 3 leghasznosabb javítással. Akkor használd, amikor a felhasználó azt mondja: „nézd át az agyamat”, „ellenőrizd a mappát”, „minden jól össze van rakva?”, továbbá havonta egyszer és költözés előtt.
---

# Az agyam átnézése

Szerkezeti átnézés: jól össze van rakva? (Hogy a vállalkozásban mit érdemes javítani, az a `mejorar-una-tarea` dolga.) Csak olvas. Jelentést hagy és javaslatot tesz. Csak akkor módosít bármit, ha a felhasználó rábólint.

## 1. lépés · A gépies rész

```
python herramientas/revisar_repo.py
```

(Macen `python3`.) Ez ellenőrzi: megvannak-e a kötelező fájlok, minden Skillnek van-e fejléce, és a neve egyezik-e a mappáéval, a Codexhez készült másolat pontosan ugyanaz-e, jól meg vannak-e írva az alügynökök, benne van-e a `.gitignore`-ban, amit nem szabad feltölteni, nincs-e sehol kulcs, és nincs-e személyes adat a `contexto/` és a `clientes-privado/` mappán kívül. Amit ez jelez, az kerül a jelentés elejére.

## 2. lépés · A négy terület (mindegyik 0-tól 5 pontig)

### A · Háttér (ismer engem?)
- A `contexto/` mappában az adatlapon, a sobre-mi, a voz és a prioridades fájlban nem maradt [szögletes zárójeles] rész.
- Az adatlapon vannak árak, nyitvatartás, szabályok és legalább 5 gyakori kérdés.
- A `prioridades.md` 60 napnál frissebb (nézd meg a fájl dátumát vagy az utolsó sort).
- A `voz.md` fájlban van legalább egy bemásolt, valódi üzenet.

### B · Szabályok (tudja, hogyan dolgozzon?)
- Az `AGENTS.md` és a `CLAUDE.md` összhangban van (a CLAUDE behívja az AGENTS-et, és a kettő nem mond ellent egymásnak).
- Megvannak a kemény szabályok (semmi nem megy ki jóváhagyás nélkül, a kulcsok a `.env` fájlban vannak, az ügyfelek a `clientes-privado/` mappában, a régi dolgok az `archivo/` mappába kerülnek).
- A `memoria/lecciones.md` élő tanulságokat tartalmaz, és nincs köztük kettő, ami ellentmond egymásnak.
- Az `AGENTS.md`-ben vagy egy Skillben említett útvonalak mind létező fájlra mutatnak (Greppel keresd meg a `` `ruta/` `` alakú hivatkozásokat, és ellenőrizd őket).

### C · Képességek (megvan hozzá mindene?)
- Skillek: mindegyiknél a `name` egyezik a mappa nevével, a `description` pedig megmondja, mikor kell használni. Ne legyen kettő, amit ugyanaz a mondat indít el (hasonlítsd össze a leírásokat).
- Az alügynököknek van `name`, `description` és csak a minimálisan szükséges eszközeik.
- A `herramientas/` szkriptjei: mindegyik elindul hiba nélkül `--help` kapcsolóval vagy argumentum nélkül (legalább ennyit: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`).
- Összekapcsolások (Connectorok): amiket a felhasználó a `sobre-mi.md`-ben megadott, tényleg be vannak-e kötve (ha nem lehet ellenőrizni, kérdezz rá).

### D · Használat (használja valaki?)
- A `trabajos/` mappában vannak fájlok az elmúlt 14 napból.
- A `decisiones/registro.md`-ben vannak bejegyzések az elmúlt hónapból.
- A `tareas-programadas/` mappában aktívként szereplő ütemezett feladatok tényleg lefutnak? (Nézd meg a legutóbbi kimenetet a `trabajos/` mappában.)
- Azok a Skillek, amelyeket 60 napja senki nem használt: archiválni érdemes őket, nem törölni.

## 3. lépés · A jelentés

`trabajos/revisiones/AAAA-MM-DD.md` (ÉÉÉÉ-HH-NN):

```
# Átnézés · <dátum>
Gépies rész: MINDEN RENDBEN / <n> értesítés
A Háttér: n/5 · B Szabályok: n/5 · C Képességek: n/5 · D Használat: n/5 · Összesen: n/20

## Ami nem stimmelt, bizonyítékkal
- <terület> · <mi> · <hol> · <hogyan derült ki>

## A 3 leghasznosabb javítás (sorrendben)
1. <mit> → <ki> → <miből látszik, hogy megvan>
2. ...
3. ...

## Az előző átnézéshez képest (ha volt)
<mi javult, mi romlott, mit sikerült rendbe tenni>
```

Minden hibához kell bizonyíték: útvonal, sor vagy parancs. Bizonyíték nélkül az nem hiba, hanem gyanú, és így is kell nevezni.

## 4. lépés · Mi legyen az egyes dolgokkal

- A gépies hibákat (egy Skill, aminek nincs Codex-másolata, vagy egy név, ami nem egyezik a mappáéval) jóváhagyással rögtön ki lehet javítani, mert ártalmatlanok.
- Ha két szabály ellentmond egymásnak: megmutatod, és a tulajdonos dönt. Magadtól nem választasz.
- Ha egy útvonal nem jó: kijavítod a helyes névre, vagy kiveszed a hivatkozást.
- Ha a háttér elavult: javasold az `entrevistame` futtatását, konkrét témával.
- Ha hiányzik egy képesség: javasold a `mejorar-una-tarea` futtatását.
- Magasabb pontszámot csak a következő átnézéskor lehet kérni: a használat a használattal gyűlik.

## Szabályok

- Csak olvasás. Egyedül a jelentést írja meg (meg a jóváhagyott gépies javításokat).
- Soha nem nyitja meg a `.env` fájlt vagy a `clientes-privado/` mappát, hogy megmutassa a tartalmukat. Csak azt ellenőrzi, hogy léteznek, és kimaradnak a gitből.
- Havonta egyszer elég. Mielőtt az agyat másik számítógépre költözteted, kötelező.
