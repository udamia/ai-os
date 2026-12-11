---
name: actualizar-mi-cerebro
description: Letölti ennek a mappának a legújabb változatát úgy, hogy a felhasználó adataihoz nem nyúl. Akkor használd, ha azt mondják: „frissítsd az agyamat”, „töltsd le a mappa legújabb változatát”, vagy beírják: /actualizar-mi-cerebro.
---

# Második agyam frissítése

1. Futtasd ezt: `python herramientas/actualizar.py` (Macen `python3`). Ez még nem módosít semmit, csak megmutatja, mi érkezne.
2. Mondd el neki három sorban: mi kerül bele újonnan, mi frissül, és hogy az ő adatai érintetlenek maradnak (háttéranyagok, ügyfelek, döntések, emlékek, munkák, WhatsApp-válaszok és kulcsok).
3. Ha rábólint, futtasd ezt: `python herramientas/actualizar.py --hacer`. Mindenről, amit lecserél, mentést készít.
4. Futtasd ezt: `python herramientas/revisar_repo.py`. Azt kell kiírnia: **MINDEN RENDBEN**.
5. Kérd meg, hogy zárja be a Claude-ot, és nyissa meg újra ebben a mappában.

Ha vannak fájlok, amelyeket a felhasználó a saját igényeire szabott, azok az ő változatában maradnak. A mappa új változata itt található: `archivo/copias-de-la-carpeta/<fecha>/para-mirar/`. Nézd meg mindkettőt, és ha van benne valami, ami hasznos lehet neki, javasold, hogy kerüljön be az övébe is, de csak ha beleegyezik. Az `AGENTS.md` mindig az új változatból jön.

Ha mindent vissza szeretne állítani a korábbi állapotra: `python herramientas/actualizar.py --volver`.
