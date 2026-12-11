---
name: ordenar
description: Egy munkamenet lezárása. Csak az ebben a beszélgetésben keletkezett újdonságokat menti a helyükre (tanulságok, döntések, háttérinformáció, egy hosszabb munka állása). Előtte megkeresi, mi van már meg, hogy frissítsen, és ne duplázzon. Lefuttatja a tároló ellenőrzését, és egyetlen commit-tal elmenti a GitHubra. Akkor használd, ha azt mondják: „rendrakás”, „mentsd el a mait”, „zárd le a munkamenetet”, „semmi ne vesszen el”, „csinálj mentést”, és amikor egy hosszabb munka lezárul. Ha nincs semmi új, ezt megmondja, és nem nyúl semmihez.
---

# Rendrakás: ami új, nem marad a csetben

Záráskor minden, amiről döntöttetek, amit megtanultatok vagy amiben előreléptetek, a saját fájljába kerül, és el is lesz mentve. Ez a második agy három működése közül az első (rendrakás, tanulás, metszés).

## O1 · Mi volt új

Nézd át a beszélgetést, és csak azt írd össze, ami új adatot hozott:

| Mi volt | Hová kerül |
|---|---|
| A tulajdonos javítása, szabálya vagy kérése | `memoria/lecciones.md` (az `aprender` Skill-lel), vagy egy sor az `AGENTS.md`-be, ha végleges (az ő jóváhagyásával) |
| Egy adat a vállalkozásról (ár, nyitvatartás, szabály, új eszköz) | `contexto/ficha-del-negocio.md`, vagy a `contexto/` mappa illető oldala |
| Egy döntés | `decisiones/registro.md`, egy sor a végére: dátum · mi · miért |
| Egy félbemaradt hosszabb munka | a hozzá tartozó `trabajos/<trabajo>/estado.md` (szakaszok táblázata, érvényes döntések, napló) |
| Valami nyitott, ami később folytatódik | `clientes-privado/tareas.md` |
| Egy hiba, ami több próbálkozásba került | tanulságként (`aprender`) |

**Nem kerül be:** ami már benne van a fájlokban, és ami csak ehhez a beszélgetéshez kellett.

**Ha a lista üres, és a `git status` sem mutat változást:** „nincs új, amit menteni kellene”, és ennyi. Üres commit nincs.

## O2 · Előbb keress, aztán írj

Minden pontnál keress rá (Grep) a célfájlban a téma két-három szavára. A négy eset közül valamelyik lesz:

- **HOZZÁADÁS:** még nincs meg. Beírod.
- **FRISSÍTÉS:** már megvan. Azt a helyet javítod, úgy, hogy az indoklás megmaradjon („Frissítve 2026. 03. 15.: …”). Ugyanarról a témáról soha ne írj új bejegyzést minden javításnál.
- **CSERE:** az új érvényteleníti a régit. A régi megjelölést kap: „LECSERÉLVE <dátum>: mostantól …”. **Semmit nem törlünk.**
- **SEMMI:** pontosan így már le van írva.

Ha valami többet mozgatna, vonna össze vagy archiválna, mint ami ebben a munkamenetben történt, azt csak javasold, és várd meg a jóváhagyást.

## O3 · Írás

- Mindig pontos dátum (2026. 03. 15.), soha ne „ma” vagy „tegnap”.
- Ha számít, írd oda, ki mondta (a tulajdonos, a könyvelő, egy ügyfél név nélkül).
- Ügyféladat csak a `clientes-privado/` mappába kerülhet. Kulcs soha, sehova.
- Mielőtt egy fájlt szerkesztesz, olvasd el újra: lehet, hogy egy másik munkamenet már belenyúlt.

## O4 · Ellenőrzés és mentés

1. `python herramientas/revisar_repo.py` (Macen `python3`). **Ha kulcsot vagy rossz helyen lévő személyes adatot jelez, nincs commit:** előbb azt kell rendbe tenni.
2. Ha Skill-t módosítottál: `python herramientas/sincronizar_skills.py`, hogy a Codex-másolat is ugyanolyan legyen.
3. `git add` **útvonalanként**, csak arra, amihez hozzányúltál (soha ne `git add -A`: így nem csúszik be olyan fájl, aminek nem kéne).
4. **Egyetlen commit**, ezzel az üzenettel: „Rendrakás <dátum> <idő>: <mi lett elmentve>”.
5. `git push`. Ha azt írja, hogy az ágak szétváltak („diverged”, „non-fast-forward”): állj meg, és szólj. Soha ne legyen automatikus merge vagy kényszerített push. Ha nincs internet: a helyi commit már maga a mentés; ilyenkor azt mondod: „helyben elmentve, még fel kell tölteni”.

Ha a tulajdonos nem használ GitHubot, az O4 az 1. lépéssel véget ér: a fájlok már ott vannak a mappájában (és abban a biztonsági mentésben, amit beállított).

## O5 · Válasz

```
🗂️ Rendrakás kész <dátum> <idő>
Tanulságok: <n> új · <n> frissítve
Döntések: <n> (vagy „nincs”)
Háttérinformáció: <melyik fájl változott, vagy „nincs változás”>
Munkák: <melyik estado.md változott, vagy „nincs”>
Mentés: 🟢 feltöltve a GitHubra · 🟡 csak helyben: <ok> · ⚪ nincs GitHub
A metszéshez: <amit összevonásra vagy archiválásra látott, vagy „semmi”>
```

## Szabályok

- Commit csak kérésre történik: a „rendrakás” kérésnek számít. Ezen kívül senki nem commitol magától.
- Soha `git add -A`, soha automatikus merge, soha kényszerített push.
- Semmit nem törlünk: a régit megjelöljük, vagy átrakjuk az `archivo/` mappába.
- Az `ordenar` nem metsz: ha összevonnivalót vagy archiválnivalót lát, felírja a metszéshez (`memoria-y-skills`).
- Ha mindkettő kell, előbb az `aprender`, utána az `ordenar`.
