@AGENTS.md

## Csak Claude Code-hoz

- A Skillek a `.claude/skills/` mappában vannak, az alügynökök a `.claude/agents/` mappában. Ugyanezek a Skillek Codexhez is át vannak másolva a `.agents/skills/` mappába: ha valamelyiket módosítod, futtasd le a `python herramientas/sincronizar_skills.py` parancsot, hogy a kettő egyforma maradjon.
- Ha a `contexto/ficha-del-negocio.md` fájlban még vannak [szögletes zárójelek], kezdd a `/empezar` paranccsal.
- Az első hetekben Manual vagy Plan módban dolgozz: kérdezz meg, mielőtt bármit szerkesztesz vagy parancsot futtatsz.
- Commit előtt futtasd le Pythonnal a `herramientas/revisar_repo.py` fájlt (Macen `python3`), és mutasd meg az eredményt. Ha nincs fent a Python, szólj, és vezess végig a telepítésén a python.org oldalról.
- Ha valaminek adott időpontban kell lefutnia: előbb próbáld ki kézzel, utána legyen belőle ütemezett feladat (`tareas-programadas/LEEME.md`). Soha ne hagyd magától futni, amíg el nem olvastam az első futás eredményét.
