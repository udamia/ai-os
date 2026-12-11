---
name: configurar-copia
description: Privát biztonsági mentést készít erről a mappáról a GitHubon, és megmutatja, hogyan hozhatod át egy másik számítógépre. Csak akkor használd, ha valaki beírja a /configurar-copia parancsot (Codexben: $configurar-copia).
disable-model-invocation: true
---

# A biztonsági mentésed

1. A felhasználó hozzon létre egy ingyenes fiókot a **github.com** oldalon, telepítse a **GitHub Desktop** programot (desktop.github.com), és lépjen be ezzel a fiókkal.
2. Futtasd ezt: `python herramientas/revisar_repo.py` (Macen `python3`). Ennek ezt kell kiírnia: **MINDEN RENDBEN**. Ha bármit jelez, javítsátok ki együtt.
3. A GitHub Desktopban: **File > Add local repository** > válaszd ki ezt a mappát. Ha azt írja, hogy ez még nem repository, kattintson a **create a repository** gombra, és hagyja jóvá. Ha a mappa már egy másik repositoryhoz kapcsolódik (mert gittel töltötte le), akkor a **Repository > Repository settings > Remote** alatt törölje az ott szereplőt.
4. **Publish repository**, és legyen bepipálva a **Keep this code private** négyzet.
5. Nézze meg a github.com oldalon, hogy ott van-e a mappája a kis **Private** címkével.

A kulcsok és a `clientes-privado/` mappa szándékosan csak az ő gépén maradnak. Ha az ügyfeleiről is szeretne mentést: hetente egyszer másolja át a `clientes-privado` mappát egy pendrive-ra vagy a saját felhőtárhelyére.

Ettől kezdve a `/ordenar` elmenti a napi munkát. Másik számítógépen: GitHub Desktop > **File > Clone repository**.

Írd be a `contexto/mis-opciones.md` fájlba ezt a sort: `- [x] /configurar-copia`.
